"""补丁后 main.dll 独立复核（不依赖补丁脚本的中间状态）。

校验项：
1. PE 头完整性：7 节、.wolfzh 就位、SizeOfImage、校验和
2. 122 个决策槽：指向 → 中文串逐字一致
3. 三元组语义抽查：补丁后按 lang0/1/2 读取应为 中/英/法
4. 字形范围补丁：旧数组引用清零、getter 与 lea 全部指向自建数组、数组内容正确
5. 默认语言 11 处字节态
"""
import struct
import sys
import csv
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from wolfman_pe import PE
from patch_dll import build_ranges
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

BUILD = Path(__file__).parent.parent / "release" / "build"
PATCHED = BUILD / "game" / "Mods" / "WOLFMANTrainingTools" / "dlls" / "main.dll"

md = Cs(CS_ARCH_X86, CS_MODE_64)


def main():
    pe = PE(PATCHED)
    d = pe.data
    ok = True

    # 1. 头
    names = [s["name"] for s in pe.sections]
    print(f"节表：{names}")
    assert names[-1] == ".wolfzh", "新节缺失"
    wolfzh = pe.sections[-1]
    e_lfanew = struct.unpack_from("<I", d, 0x3C)[0]
    opt = e_lfanew + 4 + 20
    soi = struct.unpack_from("<I", d, opt + 56)[0]
    expect_soi = wolfzh["va"] + wolfzh["vsize"]
    print(f"SizeOfImage {soi:#x}（新节末端 {expect_soi:#x}）")
    assert soi == expect_soi, "SizeOfImage 不一致"
    acc = 0
    tmp = bytearray(d)
    struct.pack_into("<I", tmp, pe.checksum_off, 0)
    raw = bytes(tmp)
    i = 0
    while i + 1 < len(raw):
        acc += struct.unpack_from("<H", raw, i)[0]
        acc = (acc & 0xFFFF) + (acc >> 16)
        i += 2
    if len(raw) % 2:
        acc += raw[-1]
        acc = (acc & 0xFFFF) + (acc >> 16)
    acc = (acc & 0xFFFF) + (acc >> 16)
    print(f"PE 校验和：文件 {pe.checksum:#x} / 重算 {acc:#x}")
    assert pe.checksum == acc, "校验和不一致"

    def read_va_str(va):
        toff = pe.va2off(va)
        return d[toff:d.find(b"\0", toff)].decode("utf-8", "replace")

    # 2. 决策槽
    n = 0
    with open(Path(__file__).parent / "decisions.tsv", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if not row["zh"].strip():
                continue
            s = int(row["slot"], 16)
            q = struct.unpack_from("<Q", d, s)[0]
            got = read_va_str(q)
            if got != row["zh"].strip():
                print(f"!! slot {s:#x}: {got!r} != {row['zh']!r}")
                ok = False
            n += 1
    print(f"决策槽校验：{n} 个全部通过" if ok else "决策槽校验：存在失败")

    # 3. 三元组语义抽查（导航卡 0/6/12、分区标题、下拉框）
    checks = [
        (0x1808a8, 0x1808b0, 0x1808b8, "帧数表", "Frame Meter", "Frame Meter"),
        (0x180a88, 0x180a90, 0x180a98, "社区连段库", "Community Library", "Communaute"),
        (0x180c68, 0x180c70, 0x180c78, "即时存档", "Save State", "Save State"),
        (0x1818a0, 0x1818a8, 0x1818b0, "帧数表", "METER", "METER"),
        (0x1818d0, 0x1818d8, 0x1818e0, "可视化", "VISUALIZER", "VISUALISEUR"),
        (0x3dc3a0, 0x3dc3a8, 0x3dc3b0, "中文", "English", "Francais"),
    ]
    for s0, s1, s2, e0, e1, e2 in checks:
        g0 = read_va_str(struct.unpack_from("<Q", d, s0)[0])
        g1 = read_va_str(struct.unpack_from("<Q", d, s1)[0])
        g2 = read_va_str(struct.unpack_from("<Q", d, s2)[0])
        good = (g0, g1, g2) == (e0, e1, e2)
        ok &= good
        print(f"  {'OK' if good else 'FAIL'} [{s0:#x}] lang0={g0!r} lang1={g1!r} lang2={g2!r}")

    # 4. 字形范围（从决策表动态构建期望值）
    zh_list = []
    with open(Path(__file__).parent / "decisions.tsv", encoding="utf-8", newline="") as f:
        import csv as _csv
        for row in _csv.DictReader(f, delimiter="\t"):
            if row["zh"].strip():
                zh_list.append(row["zh"].strip())
    import lea_translations
    orig_for_hud = PE(Path(r"E:/KOF15/WALFMAN-MOD/WOLFMAN_Training_Tools_V1.0.1/game/Mods/WOLFMANTrainingTools/dlls/main.dll"))
    zh_list += [z for _, z in lea_translations.LEA_TRANSLATIONS]
    expect, n_cps, n_pairs = build_ranges(zh_list)
    wolfzh_data = d[wolfzh["roff"]:wolfzh["roff"] + len(expect)]
    assert wolfzh_data == expect, "范围数组内容不符"
    assert wolfzh_data[:4] == b"\x20\x00\xff\x00", "Latin-1 基础区间缺失"
    print(f"菜单范围数组 @VA {pe.image_base + wolfzh['va']:#x}：内容正确"
          f"（Latin-1 + {n_cps} 字符 / {n_pairs} 对区间）")

    # HUD 40px 专用小范围：紧跟在菜单范围之后
    from patch_dll import collect_hud_zh
    hud_zh = collect_hud_zh(orig_for_hud.data, orig_for_hud, lea_translations.LEA_TRANSLATIONS)
    hud_expect, hud_cps, hud_pairs = build_ranges(hud_zh)
    hud_off = d.find(hud_expect, wolfzh["roff"] + len(expect))
    assert hud_off >= 0, "HUD 范围数组缺失"
    hud_va = pe.image_base + wolfzh["va"] + (hud_off - wolfzh["roff"])
    assert d[hud_off:hud_off + len(hud_expect)] == hud_expect
    print(f"HUD 范围数组 @VA {hud_va:#x}：{len(hud_zh)} 条短串 / {hud_cps} 字符 "
          f"（{hud_pairs} 对区间）正确")

    # getter 0xc6960 → 全量菜单范围；0xc6970 → HUD 小范围
    for getter_rva, want_va, name in (
        (0xC6960, pe.image_base + wolfzh["va"], "全量菜单范围"),
        (0xC6970, hud_va, "HUD 小范围"),
    ):
        getter_off = pe.va2off(pe.image_base + getter_rva)
        assert d[getter_off:getter_off + 2] == b"\x48\x8d"
        (disp,) = struct.unpack_from("<i", d, getter_off + 3)
        tgt = pe.image_base + getter_rva + 7 + disp
        assert tgt == want_va, f"getter {getter_rva:#x} 目标异常：{tgt:#x} != {want_va:#x}"
        print(f"getter {getter_rva:#x} → {tgt:#x}（{name}）正确")

    # 0xc6960 只保留 20px 字体调用（0x4b1b2）；0xc6970 由 40px 字体调用（0x4b254）
    text = next(s for s in pe.sections if s["name"] == ".text")
    calls_6960, calls_6970 = [], []
    for i in range(text["roff"], text["roff"] + text["rsize"] - 5):
        if d[i] != 0xE8:
            continue
        (rel,) = struct.unpack_from("<i", d, i + 1)
        tgt_rva = (pe.off2va(i) + 5 + rel) - pe.image_base
        if tgt_rva == 0xC6960:
            calls_6960.append(pe.off2va(i) - pe.image_base)
        elif tgt_rva == 0xC6970:
            calls_6970.append(pe.off2va(i) - pe.image_base)
    assert calls_6960 == [0x4B1B2], f"0xc6960 调用点异常：{[hex(x) for x in calls_6960]}"
    assert calls_6970 == [0x4B254], f"0xc6970 调用点异常：{[hex(x) for x in calls_6970]}"
    print("字体 getter 分工：20px→0xc6960（全量），40px HUD→0xc6970（小范围）")
    # 旧 {0x20,0xFF,0} 数组的 lea 引用应为 0
    rd = next(s for s in pe.sections if s["name"] == ".rdata")
    sig = b"\x20\x00\xff\x00\x00\x00"
    old_refs = 0
    pos = rd["roff"]
    old_arrays = []
    while True:
        idx = d.find(sig, pos, rd["roff"] + rd["rsize"])
        if idx < 0:
            break
        old_arrays.append(idx)
        pos = idx + 1
    for i in range(text["roff"], text["roff"] + text["rsize"] - 7):
        if d[i] not in (0x48, 0x4C) or d[i + 1] != 0x8D or d[i + 2] & 0xC7 != 0x05:
            continue
        (disp,) = struct.unpack_from("<i", d, i + 3)
        tgt = pe.off2va(i) + 7 + disp
        try:
            toff = pe.va2off(tgt)
        except ValueError:
            continue
        if toff in old_arrays:
            old_refs += 1
    print(f"旧范围数组残留 lea 引用：{old_refs} 处")
    assert old_refs == 0

    # 菜单构建器的 ASCII 数组 {0x20,0x7E,0}：残留引用应为 0，且三处已知
    # lea 现场（0x23c83/0x23df0/0x23e13）现在都应指向自建数组
    ascii_sig = b"\x20\x00\x7e\x00\x00\x00"
    ascii_arrays = []
    pos = rd["roff"]
    while True:
        idx = d.find(ascii_sig, pos, rd["roff"] + rd["rsize"])
        if idx < 0:
            break
        ascii_arrays.append(idx)
        pos = idx + 1
    new_sec_va_base = pe.image_base + wolfzh["va"]
    known_sites = (0x23C83, 0x23DF0, 0x23E13)
    n_hit = 0
    for i in range(text["roff"], text["roff"] + text["rsize"] - 7):
        if d[i] not in (0x48, 0x4C) or d[i + 1] != 0x8D or d[i + 2] & 0xC7 != 0x05:
            continue
        (disp,) = struct.unpack_from("<i", d, i + 3)
        site_rva = pe.off2va(i) - pe.image_base
        tgt = pe.off2va(i) + 7 + disp
        if tgt == new_sec_va_base:
            if site_rva in known_sites:
                n_hit += 1
            continue
        try:
            toff = pe.va2off(tgt)
        except ValueError:
            continue
        assert toff not in ascii_arrays, f"ASCII 数组残留引用 @{pe.off2va(i):#x}"
    print(f"菜单构建器 3 处 lea（0x23c83/0x23df0/0x23e13）指向自建数组：{n_hit} 处")
    assert n_hit == 3, "菜单构建器范围重定向不完整"

    # 4f. lea 字符串重定向独立校验：
    # a) .rdata 中的字面量出现位置，补丁后不得再被任何 lea 指向；
    # b) .data 等可写节中的同名文本是全局对象/缓冲区，其 lea 必须保持原目标；
    # c) 中文串存在于 .wolfzh 且指向它的 lea 数 == 原版中指向 .rdata 出现位置的 lea 数。
    import lea_translations
    wolfzh_va_base = pe.image_base + wolfzh["va"]

    orig = PE(Path(r"E:/KOF15/WALFMAN-MOD/WOLFMAN_Training_Tools_V1.0.1/game/Mods/WOLFMANTrainingTools/dlls/main.dll"))

    def orig_sec_of(va):
        rva = va - orig.image_base
        for s in orig.sections:
            if s["va"] <= rva < s["va"] + max(s["vsize"], s["rsize"]):
                return s["name"]
        return None

    def build_lea_index(blob):
        idx = {}
        for i in range(text["roff"], text["roff"] + text["rsize"] - 7):
            if blob[i] in (0x48, 0x4C) and blob[i + 1] == 0x8D and blob[i + 2] & 0xC7 == 0x05:
                disp = struct.unpack_from("<i", blob, i + 3)[0]
                tgt = pe.off2va(i) + 7 + disp
                idx[tgt] = idx.get(tgt, 0) + 1
        return idx

    idx_patched = build_lea_index(d)
    idx_orig = build_lea_index(orig.data)

    def occurrences(blob, src):
        needle = b"\0" + src.encode("utf-8") + b"\0"
        out, pos = [], 0
        while True:
            idx = blob.find(needle, pos)
            if idx < 0:
                return out
            out.append(idx + 1)
            pos = idx + 1

    expect_total = 0
    expect_by_zh = {}
    ok_rows = 0
    for src, zh in lea_translations.LEA_TRANSLATIONS:
        occ_o = [pe.off2va(t) for t in occurrences(orig.data, src)]
        occ_rdata = [va for va in occ_o if orig_sec_of(va) == ".rdata"]
        occ_writable = [va for va in occ_o if orig_sec_of(va) != ".rdata"]
        for va in occ_rdata:
            assert idx_patched.get(va, 0) == 0, f"原文仍被引用：{src!r} @ {va:#x}"
        for va in occ_writable:
            n0 = idx_orig.get(va, 0)
            if n0:
                assert idx_patched.get(va, 0) == n0, (
                    f"可写对象/缓冲区引用被改写：{src!r} @ RVA {va - orig.image_base:#x} "
                    f"原 {n0} 处，补丁后 {idx_patched.get(va, 0)} 处")
        exp = sum(idx_orig.get(va, 0) for va in occ_rdata)
        expect_total += exp
        expect_by_zh[zh] = expect_by_zh.get(zh, 0) + exp
        if exp:
            ok_rows += 1
    for zh, exp in expect_by_zh.items():
        if exp == 0:
            continue  # 零命中行不分配中文串（槽位已覆盖或死副本），跳过
        zneedle = b"\0" + zh.encode("utf-8") + b"\0"
        zoff = d.find(zneedle, max(wolfzh["roff"] - 1, 0))
        assert zoff >= 0, f"中文串缺失：{zh!r}"
        zva = pe.image_base + wolfzh["va"] + (zoff + 1 - wolfzh["roff"])
        got = idx_patched.get(zva, 0)
        assert got == exp, f"lea 重定向数不符：{zh!r} 期望 {exp} 实得 {got}"
    print(f"lea 字符串重定向复核：{ok_rows} 条有效命中，共 {expect_total} 处，"
          f".rdata 原文残留引用 0，可写对象引用保持，全部通过")
    assert expect_total > 300, "lea 重定向总数异常偏少"

    # 4g. 全局 std::string 对象与可写缓冲区保护抽查：
    # Unknown @0x3DEFE0、Safe Jump @0x3DEF60、LOCKED @0x3A5740 的 lea 必须保持原目标
    for site, obj_rva in ((0x15ED58, 0x3DEFE0), (0x15ED88, 0x3DEF60), (0x1E3A8, 0x3A5740)):
        off_site = pe.va2off(pe.image_base + site)
        (disp_site,) = struct.unpack_from("<i", d, off_site + 3)
        tgt = pe.image_base + site + 7 + disp_site
        assert tgt == pe.image_base + obj_rva, (
            f"全局对象 lea 被改写：RVA {site:#x} → RVA {tgt - pe.image_base:#x}"
            f"（应指向 {obj_rva:#x}）")
    print("对象引用保护：Unknown / Safe Jump / LOCKED 的 3 处 lea 均保持原目标")

    # 5. 默认语言字节态
    patched_sites = 0
    for pat in (b"\xb9\x00\x00\x00\x00\x83\xf9\x02", b"\xb8\x00\x00\x00\x00\x83\xf8\x02",
                b"\xba\x00\x00\x00\x00\x83\xfa\x02"):
        pos = text["roff"]
        while True:
            idx = d.find(pat, pos, text["roff"] + text["rsize"])
            if idx < 0:
                break
            patched_sites += 1
            pos = idx + 1
    print(f"默认语言补丁后字节态：{patched_sites} 处（应为 11）")
    assert patched_sites == 11

    print("\n复核结论：" + ("全部通过" if ok else "存在失败项"))
    assert ok


if __name__ == "__main__":
    main()
