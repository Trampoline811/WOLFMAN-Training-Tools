"""main.dll 二进制汉化补丁脚本（v2：追加节方案）。

改动点（全部经反汇编/内存核实）：
1. 追加新节 .wolfzh（8KB 只读数据）：存放全部中文串与自建字形范围数组
2. ~122 个 lang0 指针槽 → 新中文串
3. 文本字体字形范围：{0x20,0xFF,0} 数组的 lea 引用 → 重定向自建数组
4. ranges getter 调用 0xc6960 → 0xc6970；重写 0xc6970 的 lea 目标
5. 菜单字体构建器（0x23be0）的真实范围数组 {0x20,0x7E,0}（纯 ASCII，28 个菜单
   字体构建全部经 lea rbp 引用它；英法文串均为去重音 ASCII，故原作者只配 ASCII）
   ——3 处 lea（0x23c83/0x23df0/0x23e13）重定向自建数组。此项为中文能否渲染的关键。
6. lea 直接引用串重定向（lea_translations.py 底稿）：HUD 状态名、F2 页面内容、
   页脚栏、状态横幅等 ~340 条 → .wolfzh 中文串
7. 默认语言回退 mov ecx,1 → mov ecx,0（模式 B9 01 00 00 00 83 F9 02）
8. 新节头 + SizeOfImage + PE 校验和

用法：python tools/patch_dll.py [--dry-run] [--dll 原版路径] [--out 输出路径]
"""
import struct
import sys
import csv
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from wolfman_pe import PE, DEFAULT_DLL
from extract_strings import scan_slots, read_utf8

TOOLS = Path(__file__).parent
BUILD = TOOLS.parent / "release" / "build"

RANGES_ARRAY = struct.pack("<13H", 0x20, 0xFF, 0x2000, 0x206F, 0x3000, 0x30FF,
                           0x31F0, 0x31FF, 0xFF00, 0xFFEF, 0x4E00, 0x9FFF, 0)

RVA_GETTER_OLD = 0xC6960
RVA_GETTER_FREE = 0xC6970
RVA_ADDFONT = 0xC2EB0
OLD_RANGES_SIG = b"\x20\x00\xff\x00\x00\x00"   # {0x20,0xFF,0} 范围数组特征
SECTION_NAME = b".wolfzh\0\0"
SECTION_SIZE = 0x8000

# 40px 叠加层字体（F1 帧数表徽章/大字）只使用 HUD 区域的短串；
# 给它单独的、较小的字形范围，避免与 28 个菜单字体争抢同一个 ImGui 图集。
HUD_LEA_RANGES = ((0x8300, 0x8500), (0xE000, 0x12200))
HUD_EXTRA_SOURCES = {
    "TRAINING GATE LOCKED", "LIVE - EXPERIMENTAL", "OFFLINE TRAINING",
    "READY (offline Training)", "WAITING FOR LIVE FRAME METER",
    "PLAYER DATA UNAVAILABLE", "INVALID COMBAT DATA", "SUSPENDED - %s",
    "RETRYING", "SAFE JUMP", "UNSAFE JUMP", "PERFECT MEATY",
    # F1 判定器/安全跳结论（部分经数据表而非 lea 引用）
    "Pending", "WakeContact (untested)", "Blocked (reversal blocked)",
    "Hit (unsafe)", "NoContact", "Inconclusive", "Perfect", "Late", "Early",
    "Whiff (no contact)", "NOT INITIALIZED",
}

PHT_SIZE = 0x194564


def build_ranges(zh_texts):
    """从译文动态构建 ImGui 字形范围数组：Latin-1 + 全部非 ASCII 字符的精确区间对。

    ImGui 1.89 图集：宽 2048、打包高度上限 32768 行，放不下的字形静默跳过（表现为
    渲染成 '?'）。全 CJK 区块 0x4E00-0x9FFF（两万码点 × 28 次菜单字体构建）必然超限，
    必须只收录译文实际用到的字符（约 800 字 + 若干标点）。
    """
    cps = set()
    for t in zh_texts:
        for ch in t:
            if ord(ch) > 0xFF:
                cps.add(ord(ch))
    assert all(c <= 0xFFFF for c in cps), "存在超出 BMP 的字符"
    codes = sorted(cps)
    pairs = []
    for c in codes:
        if pairs and c == pairs[-1][1] + 1:
            pairs[-1][1] = c
        else:
            pairs.append([c, c])
    out = [0x20, 0xFF]
    for a, b in pairs:
        out += [a, b]
    out.append(0)   # ImGui 以首个元素为 0 的"对"终止，单个 0 字结尾即可
    return struct.pack(f"<{len(out)}H", *out), len(codes), len(pairs)


def find_call_sites(data, pe, target_rva, pat_len=5):
    """扫描 .text 中 call rel32 指向 target_rva 的位置（文件偏移）。"""
    text = next(s for s in pe.sections if s["name"] == ".text")
    out = []
    for i in range(text["roff"], text["roff"] + text["rsize"] - pat_len):
        if data[i] != 0xE8:
            continue
        (rel,) = struct.unpack_from("<i", data, i + 1)
        if (pe.off2va(i) + 5 + rel) - pe.image_base == target_rva:
            out.append(i)
    return out


def find_font_blobs(data, pe):
    """定位 AddFontFromMemoryTTF 调用现场：回溯字节模式找 blob 地址与大小。"""
    sites = find_call_sites(data, pe, RVA_ADDFONT)
    blobs = []
    for i in sites:
        blob_va = size = None
        lo = max(0, i - 0x80)
        scan = data[lo:i]
        # lea rdx,[rip+disp32]：48 8D 15 —— 取最靠近 call 的一个
        j = scan.rfind(b"\x48\x8d\x15")
        if j >= 0:
            (disp,) = struct.unpack_from("<i", scan, j + 3)
            ins_off = lo + j
            blob_va = pe.off2va(ins_off) + 7 + disp
        # mov r8d, imm32：41 B8 —— 取最靠近 call 的一个
        j = scan.rfind(b"\x41\xb8")
        if j >= 0:
            (size,) = struct.unpack_from("<I", scan, j + 2)
        if blob_va is None or size is None:
            raise RuntimeError(f"AddFont 调用 @VA {pe.off2va(i):#x} 未能定位 blob/大小")
        blobs.append((pe.off2va(i), blob_va, size))
    return blobs


def find_ranges_array_leas(data, pe):
    """找 .rdata 中所有 {0x20,0xFF,0} 形态的范围数组及其 .text lea 引用。"""
    rd = next(s for s in pe.sections if s["name"] == ".rdata")
    arrays = []
    pos = rd["roff"]
    end = rd["roff"] + rd["rsize"]
    while True:
        idx = data.find(OLD_RANGES_SIG, pos, end)
        if idx < 0:
            break
        arrays.append(idx)
        pos = idx + 1
    refs = []
    text = next(s for s in pe.sections if s["name"] == ".text")
    for i in range(text["roff"], text["roff"] + text["rsize"] - 7):
        if data[i] not in (0x48, 0x4C) or data[i + 1] != 0x8D:
            continue
        if data[i + 2] & 0xC7 != 0x05:
            continue
        (disp,) = struct.unpack_from("<i", data, i + 3)
        tgt_va = pe.off2va(i) + 7 + disp
        try:
            toff = pe.va2off(tgt_va)
        except ValueError:
            continue
        if toff in arrays:
            refs.append((i, toff))
    return arrays, refs


def find_lea_refs_to(data, pe, target_offs):
    """找 .text 中 lea rip→ 指定文件偏移集合的全部引用（文件偏移, 目标文件偏移）。"""
    text = next(s for s in pe.sections if s["name"] == ".text")
    refs = []
    for i in range(text["roff"], text["roff"] + text["rsize"] - 7):
        if data[i] not in (0x48, 0x4C) or data[i + 1] != 0x8D:
            continue
        if data[i + 2] & 0xC7 != 0x05:
            continue
        (disp,) = struct.unpack_from("<i", data, i + 3)
        tgt_va = pe.off2va(i) + 7 + disp
        try:
            toff = pe.va2off(tgt_va)
        except ValueError:
            continue
        if toff in target_offs:
            refs.append((i, toff))
    return refs


def collect_hud_zh(data, pe, translations):
    """收集 F1 叠加层 40px 字体实际绘制的短串译文。

    判定依据：该原文存在落在 HUD 状态名/帧数框代码区（0x8300-0x8500、
    0xE000-0x12200）的 lea 现场；另加训练门/状态横幅等固定文案。
    """
    text = next(s for s in pe.sections if s["name"] == ".text")
    refs = {}
    for i in range(text["roff"], text["roff"] + text["rsize"] - 7):
        if data[i] not in (0x48, 0x4C) or data[i + 1] != 0x8D or data[i + 2] & 0xC7 != 0x05:
            continue
        (disp,) = struct.unpack_from("<i", data, i + 3)
        tgt = pe.off2va(i) + 7 + disp
        refs.setdefault(tgt, []).append(pe.off2va(i) - pe.image_base)
    out, seen = [], set()
    for src, zh in translations:
        needle = b"\0" + src.encode("utf-8") + b"\0"
        hit = src in HUD_EXTRA_SOURCES
        pos = 0
        while not hit:
            idx = data.find(needle, pos)
            if idx < 0:
                break
            for site in refs.get(pe.off2va(idx + 1), []):
                if any(lo <= site < hi for lo, hi in HUD_LEA_RANGES):
                    hit = True
                    break
            pos = idx + 1
        if hit and zh not in seen:
            seen.add(zh)
            out.append(zh)
    return out


def main():
    dry = "--dry-run" in sys.argv
    dll = DEFAULT_DLL
    if "--dll" in sys.argv:
        dll = Path(sys.argv[sys.argv.index("--dll") + 1])
    out_path = BUILD / "game" / "Mods" / "WOLFMANTrainingTools" / "dlls" / "main.dll"
    if "--out" in sys.argv:
        out_path = Path(sys.argv[sys.argv.index("--out") + 1])

    pe = PE(dll)
    data = bytearray(pe.data)
    changes = []
    print(f"原 DLL：{dll}（{len(pe.data)} 字节，ImageBase {pe.image_base:#x}）")

    # ---------- 0. 字体现场核实 ----------
    blobs = find_font_blobs(data, pe)
    print("字体加载现场：")
    for call_va, blob_va, size in blobs:
        kind = "PuHuiTi 文本字体" if size == PHT_SIZE else "FontAwesome 图标字体"
        # 核实 sfnt 魔数
        boff = pe.va2off(blob_va)
        magic = bytes(data[boff:boff + 4])
        print(f"  call@{call_va:#x}  blob@{blob_va:#x}  size {size:#x}  {kind}  sfnt={magic!r}")
        assert magic in (b"OTTO", b"\x00\x01\x00\x00", b"true"), "blob 魔数异常"
    pht_calls = [c for c, b, sz in blobs if sz == PHT_SIZE]
    fa_calls = [c for c, b, sz in blobs if sz != PHT_SIZE]
    assert len(pht_calls) == 3 and len(fa_calls) == 1, f"字体现场数量异常：{len(pht_calls)}/{len(fa_calls)}"

    # ---------- 1. 决策表 ----------
    decisions = []
    with open(TOOLS / "decisions.tsv", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["zh"].strip():
                decisions.append((int(row["slot"], 16), row["zh"].strip()))
    from lea_translations import LEA_TRANSLATIONS
    RANGES_ARRAY, n_cps, n_pairs = build_ranges(
        [z for _, z in decisions] + [z for _, z in LEA_TRANSLATIONS])
    hud_zh = collect_hud_zh(data, pe, LEA_TRANSLATIONS)
    HUD_RANGES_ARRAY, hud_cps, hud_pairs = build_ranges(hud_zh)
    assert len(hud_zh) >= 40, f"HUD 文案过少：{len(hud_zh)}"
    print(f"决策表：{len(decisions)} 个槽位；菜单字形范围：Latin-1 + {n_cps} 个字符"
          f"（{n_pairs} 对区间，{len(RANGES_ARRAY)} 字节）；"
          f"HUD 40px 范围：{len(hud_zh)} 条短串、{hud_cps} 个字符（{hud_pairs} 对，"
          f"{len(HUD_RANGES_ARRAY)} 字节）")

    slots = sorted(scan_slots(pe))
    slot_targets = dict(slots)
    for s, _ in decisions:
        assert s in slot_targets, f"槽位 {s:#x} 不在扫描结果中"

    # ---------- 2. 追加节 .wolfzh ----------
    e_lfanew = struct.unpack_from("<I", data, 0x3C)[0]
    coff = e_lfanew + 4
    num_sec_off = coff + 2
    opt_size = struct.unpack_from("<H", data, coff + 16)[0]
    opt = coff + 20
    num_sec = struct.unpack_from("<H", data, num_sec_off)[0]
    sect_align = struct.unpack_from("<I", data, opt + 32)[0]
    file_align = struct.unpack_from("<I", data, opt + 36)[0]
    size_of_image = struct.unpack_from("<I", data, opt + 56)[0]
    st = opt + opt_size
    last = num_sec - 1
    last_roff = struct.unpack_from("<I", data, st + last * 40 + 20)[0]
    last_rsize = struct.unpack_from("<I", data, st + last * 40 + 16)[0]
    file_end = last_roff + last_rsize

    new_sec_rva = size_of_image
    new_sec_roff = file_end
    # 节头空间校验（节表后、.text raw 前需有 40 字节余量且为 0）
    hdr_end = st + num_sec * 40
    assert hdr_end + 40 <= next(s["roff"] for s in pe.sections if s["name"] == ".text"), "节头空间不足"
    assert data[hdr_end:hdr_end + 40] == b"\0" * 40, "节头位置非空"

    assert new_sec_rva % sect_align == 0 and new_sec_roff % file_align == 0, "对齐失败"
    new_rva = new_sec_rva + SECTION_SIZE
    struct.pack_into("<I", data, opt + 56, new_rva)  # SizeOfImage
    hdr = struct.pack("<8sIIIIIIHHI", SECTION_NAME, SECTION_SIZE, new_sec_rva,
                      SECTION_SIZE, new_sec_roff, 0, 0, 0, 0,
                      0x40000040)  # CNT_INITIALIZED_DATA | MEM_READ
    data[hdr_end:hdr_end + 40] = hdr
    struct.pack_into("<H", data, num_sec_off, num_sec + 1)
    data.extend(b"\0" * SECTION_SIZE)
    print(f"新节 .wolfzh：RVA {new_sec_rva:#x}  raw {new_sec_roff:#x}  大小 {SECTION_SIZE:#x}"
          f"  SizeOfImage {size_of_image:#x}→{new_rva:#x}")

    zh_base_off = new_sec_roff

    def alloc(size, align=16):
        nonlocal zh_base_off
        cur = (zh_base_off + align - 1) & ~(align - 1)
        end = cur + size
        assert end <= new_sec_roff + SECTION_SIZE, "新节空间不足"
        zh_base_off = end
        return cur

    # 范围数组：先用全量菜单范围，再放一份 HUD 40px 专用的小范围
    ranges_off = alloc(len(RANGES_ARRAY) + 1, align=4)
    data[ranges_off:ranges_off + len(RANGES_ARRAY)] = RANGES_ARRAY
    hud_ranges_off = alloc(len(HUD_RANGES_ARRAY) + 1, align=4)
    data[hud_ranges_off:hud_ranges_off + len(HUD_RANGES_ARRAY)] = HUD_RANGES_ARRAY
    new_sec_va = pe.image_base + new_sec_rva
    ranges_va = new_sec_va + (ranges_off - new_sec_roff)
    hud_ranges_va = new_sec_va + (hud_ranges_off - new_sec_roff)

    # 中文串
    zh_ptr = {}
    for _, zh in decisions:
        if zh in zh_ptr:
            continue
        blob = zh.encode("utf-8") + b"\0"
        off = alloc(len(blob))
        data[off:off + len(blob)] = blob
        zh_ptr[zh] = new_sec_va + (off - new_sec_roff)
    print(f"字形范围数组 @{ranges_va:#x}；中文串 {len(zh_ptr)} 个（去重后），"
          f"占用 {zh_base_off - new_sec_roff:#x}/{SECTION_SIZE:#x} 字节")

    # ---------- 3. 指针槽改写 ----------
    for s, zh in decisions:
        old_q = struct.unpack_from("<Q", data, s)[0]
        new_q = zh_ptr[zh]
        struct.pack_into("<Q", data, s, new_q)
        changes.append(("ptr", s, old_q, new_q, zh))

    # ---------- 4. 字形范围重定向 ----------
    # 4a. 所有引用 {0x20,0xFF,0} 数组的 lea → 自建数组
    arrays, refs = find_ranges_array_leas(data, pe)
    print(f"旧 {bytes.fromhex('2000ff000000')[:6]!r} 形态范围数组：{len(arrays)} 处 "
          f"{[hex(a) for a in arrays]}；lea 引用 {len(refs)} 处")
    for i, toff in refs:
        (disp,) = struct.unpack_from("<i", data, i + 3)
        new_disp = ranges_va - (pe.off2va(i) + 7)
        struct.pack_into("<i", data, i + 3, new_disp)
        changes.append(("lea-disp", i + 3, disp, new_disp, f"ranges 数组 @{toff:#x} 重定向"))

    # 4b. 只为 40px 叠加层字体（call @0x4b254）换用 HUD 小范围 getter；
    # 20px 字体（call @0x4b1b2）继续用 0xc6960，下面把它的返回目标改成全量数组。
    calls_old = find_call_sites(data, pe, RVA_GETTER_OLD)
    call_rvas = sorted(pe.off2va(i) - pe.image_base for i in calls_old)
    assert call_rvas == [0x4B1B2, 0x4B254], f"0xc6960 调用点异常：{[hex(x) for x in call_rvas]}"
    for i in calls_old:
        if pe.off2va(i) - pe.image_base != 0x4B254:
            continue
        old_rel = struct.unpack_from("<i", data, i + 1)[0]
        new_rel = (pe.image_base + RVA_GETTER_FREE) - (pe.off2va(i) + 5)
        struct.pack_into("<i", data, i + 1, new_rel)
        changes.append(("call", i, old_rel, new_rel, "40px HUD 字体 ranges getter 0xc6960→0xc6970"))

    # 4c. 0xc6970 → HUD 小范围；0xc6960 → 全量菜单范围
    getter_off = pe.va2off(pe.image_base + RVA_GETTER_FREE)
    assert data[getter_off:getter_off + 2] == b"\x48\x8d", "getter 结构与预期不符"
    (old_disp,) = struct.unpack_from("<i", data, getter_off + 3)
    new_disp = hud_ranges_va - (pe.image_base + RVA_GETTER_FREE + 7)
    struct.pack_into("<i", data, getter_off + 3, new_disp)
    changes.append(("lea-disp", getter_off + 3, old_disp, new_disp, "getter 0xc6970 返回 HUD 专用范围"))

    getter_old_off = pe.va2off(pe.image_base + RVA_GETTER_OLD)
    assert data[getter_old_off:getter_old_off + 2] == b"\x48\x8d", "旧 getter 结构与预期不符"
    (old_disp,) = struct.unpack_from("<i", data, getter_old_off + 3)
    new_disp = ranges_va - (pe.image_base + RVA_GETTER_OLD + 7)
    struct.pack_into("<i", data, getter_old_off + 3, new_disp)
    changes.append(("lea-disp", getter_old_off + 3, old_disp, new_disp, "getter 0xc6960 返回全量菜单范围"))

    # 4d. FontAwesome 范围数组未被误改的核实：FA 现场 arg6 目标应含 PUA 区间
    # （其 arg6 lea 的目标数组含 0xE000-0xF8FF，与 0x20FF 签名不同，理论上不会命中 4a）
    # 抽查：重扫 4a 之后的 lea 引用目标是否仍指向旧数组（应为 0）
    _, refs_after = find_ranges_array_leas(data, pe)
    assert len(refs_after) == 0, "仍有旧范围数组引用未重定向"

    # 4e. 菜单字体构建器（0x23be0）实际使用的范围数组：{0x20,0x7E,0} 纯 ASCII。
    # 28 个菜单字体构建的 glyph_ranges 全部来自该数组的 lea（lea rbp,[rip+..]），
    # 原作者因英法文串均为去重音 ASCII 而只配了 ASCII。这是前两轮"问号"的真正根因。
    ascii_sig = b"\x20\x00\x7e\x00\x00\x00"   # {0x20,0x7E,0}
    rd = next(s for s in pe.sections if s["name"] == ".rdata")
    ascii_arrays = []
    pos = rd["roff"]
    while True:
        idx = data.find(ascii_sig, pos, rd["roff"] + rd["rsize"])
        if idx < 0:
            break
        ascii_arrays.append(idx)
        pos = idx + 1
    ascii_refs = find_lea_refs_to(data, pe, set(ascii_arrays))
    print(f"ASCII 范围数组 {{0x20,0x7E,0}}：{len(ascii_arrays)} 处 "
          f"{[hex(pe.off2va(a) - pe.image_base) for a in ascii_arrays]}；"
          f"lea 引用 {len(ascii_refs)} 处")
    assert len(ascii_refs) == 3, f"菜单构建器 lea 引用数异常：{len(ascii_refs)}（应为 3）"
    for i, toff in ascii_refs:
        (disp,) = struct.unpack_from("<i", data, i + 3)
        new_disp = ranges_va - (pe.off2va(i) + 7)
        struct.pack_into("<i", data, i + 3, new_disp)
        changes.append(("lea-disp", i + 3, disp, new_disp,
                        f"菜单构建器 ASCII 范围 @{pe.off2va(toff):#x} → 自建数组"))
    ascii_refs_after = find_lea_refs_to(data, pe, set(ascii_arrays))
    assert len(ascii_refs_after) == 0, "仍有 ASCII 范围数组引用未重定向"

    # ---------- 4f. lea 引用字符串重定向（F2/HUD 全面汉化） ----------
    # 底稿 lea_translations.py：[（被替换原文, 中文)]。按 \\0原文\\0 精确检索全部
    # 出现位置；仅重定向 lea 引用的出现位置（槽位引用走 decisions.tsv，避免改动
    # 三元组的英/法分支）；一并覆盖代码直接 lea 的单语串（HUD 状态名、页脚等）。
    from lea_translations import LEA_TRANSLATIONS
    text_sec = next(s for s in pe.sections if s["name"] == ".text")

    def original_section_of(va):
        """返回 VA 在原版节表中的节名（忽略新加的 .wolfzh）。"""
        rva = va - pe.image_base
        for s in pe.sections:
            if s["name"] == ".wolfzh":
                continue
            if s["va"] <= rva < s["va"] + max(s["vsize"], s["rsize"]):
                return s["name"]
        return None

    # 预扫描全部 rip-lea，建 目标VA → [指令文件偏移] 索引
    lea_index = {}
    for i in range(text_sec["roff"], text_sec["roff"] + text_sec["rsize"] - 7):
        if data[i] not in (0x48, 0x4C) or data[i + 1] != 0x8D or data[i + 2] & 0xC7 != 0x05:
            continue
        (disp,) = struct.unpack_from("<i", data, i + 3)
        tgt = pe.off2va(i) + 7 + disp
        lea_index.setdefault(tgt, []).append(i)

    n_lea_rows = n_lea_rewrites = 0
    lea_warn = []
    skip_non_rdata = []
    for src, zh in LEA_TRANSLATIONS:
        needle = b"\0" + src.encode("utf-8") + b"\0"
        occurrences = []
        pos = 0
        while True:
            idx = data.find(needle, pos)
            if idx < 0:
                break
            occurrences.append(idx + 1)
            pos = idx + 1
        if not occurrences:
            raise RuntimeError(f"lea 底稿原文未找到：{src!r}")
        row_rewrites = 0
        row_skipped = 0
        for toff in occurrences:
            va = pe.off2va(toff)
            leas = lea_index.get(va, [])
            if not leas:
                continue
            sec = original_section_of(va)
            if sec != ".rdata":
                # .data 等可写节中的同名文本是全局 std::string 对象的内联缓冲
                # 或可写缓冲区，指向它的 lea 承载对象语义（赋值、析构、格式化
                # 写入）。改指只读译文字面量会让 tidy/格式化写入把字面量当对象，
                # 造成访问违例（第五轮 F1 闪退即 Unknown/Safe Jump 的析构 lea）。
                skip_non_rdata.append((src, va, sec, len(leas)))
                row_skipped += len(leas)
                continue
            if zh in zh_ptr:
                new_va = zh_ptr[zh]
            else:
                blob = zh.encode("utf-8") + b"\0"
                aoff = alloc(len(blob))
                data[aoff:aoff + len(blob)] = blob
                new_va = new_sec_va + (aoff - new_sec_roff)
                zh_ptr[zh] = new_va
            for i in leas:
                (disp,) = struct.unpack_from("<i", data, i + 3)
                new_disp = new_va - (pe.off2va(i) + 7)
                struct.pack_into("<i", data, i + 3, new_disp)
                changes.append(("lea-str", i + 3, disp, new_disp, f"{src[:40]!r} → 中文"))
                row_rewrites += 1
        if row_rewrites:
            n_lea_rows += 1
            n_lea_rewrites += row_rewrites
        elif not row_skipped:
            lea_warn.append(src)
    print(f"lea 字符串重定向：{len(LEA_TRANSLATIONS)} 条底稿，{n_lea_rows} 条命中"
          f"（重定向 {n_lea_rewrites} 处 lea），{len(lea_warn)} 条零命中：")
    for s in lea_warn:
        print(f"  !! 零 lea 引用（未替换）：{s!r}")
    print(f"非 .rdata 出现位置跳过 {len(skip_non_rdata)} 处（可写对象/缓冲区，保持原引用）：")
    for src, va, sec, n in skip_non_rdata:
        print(f"  -- {src!r} @ {sec} RVA {va - pe.image_base:#x}（{n} 处 lea 未改）")

    # ---------- 5. 默认语言回退 ----------
    # 语言索引选择模式：mov e32reg,1; cmp e32reg,2; … mov e32reg2,8; cmov…
    # 三种寄存器变体全扫，逐处反汇编验证"紧随 cmp,2 的 16 字节内出现 imm8=8 的 mov 与 cmov"。
    from capstone import Cs, CS_ARCH_X86, CS_MODE_64
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    text = next(s for s in pe.sections if s["name"] == ".text")
    variants = [
        (b"\xb9\x01\x00\x00\x00\x83\xf9\x02", b"\xb9\x00\x00\x00\x00\x83\xf9\x02", "ecx"),
        (b"\xb8\x01\x00\x00\x00\x83\xf8\x02", b"\xb8\x00\x00\x00\x00\x83\xf8\x02", "eax"),
        (b"\xba\x01\x00\x00\x00\x83\xfa\x02", b"\xba\x00\x00\x00\x00\x83\xfa\x02", "edx"),
    ]
    n_patched = n_skipped = 0
    TEST_PATS = (b"\x48\x85", b"\x4d\x85", b"\x4c\x85", b"\x85\xc0",
                 b"\x85\xd2", b"\x85\xc9", b"\x85\xff", b"\x85\xdb")
    for pat, rep, regname in variants:
        pos = text["roff"]
        while True:
            idx = data.find(pat, pos, text["roff"] + text["rsize"])
            if idx < 0:
                break
            # 判别特征：cmp 之后 0x14 字节内有 cmov，且前 0x40 字节内
            # 有全局设置指针判空（test reg,reg）——排除其他 0/1/2 枚举默认值
            window = bytes(data[idx:idx + 8 + 0x14])
            ins_list = list(md.disasm(window, pe.off2va(idx)))
            has_cmov = any(ins.mnemonic.startswith("cmov") for ins in ins_list[2:])
            has_test = any(p in data[idx - 0x40:idx] for p in TEST_PATS)
            if has_cmov and has_test:
                data[idx:idx + len(pat)] = rep
                changes.append(("default-lang", idx, 1, 0, f"mov {regname},1 → 0（默认语言）"))
                n_patched += 1
            else:
                print(f"!! 默认语言候选未通过验证，跳过 @file {idx:#x}: {window.hex(' ')}")
                n_skipped += 1
            pos = idx + len(pat)
    print(f"默认语言回退补丁：{n_patched} 处（跳过 {n_skipped} 处）")

    # ---------- 6. 校验 ----------
    errs = 0
    for s, zh in decisions:
        q = struct.unpack_from("<Q", data, s)[0]
        assert pe.image_base + new_sec_rva <= q < pe.image_base + new_sec_rva + SECTION_SIZE
        toff = new_sec_roff + (q - new_sec_va)
        got = data[toff:data.find(b"\0", toff)].decode("utf-8", "replace")
        if got != zh:
            print(f"!! 校验失败 slot {s:#x}: {got!r} != {zh!r}")
            errs += 1
    assert errs == 0, f"{errs} 个槽位校验失败"

    # ---------- 7. 校验和 ----------
    struct.pack_into("<I", data, pe.checksum_off, 0)
    total = len(data)
    acc = 0
    i = 0
    while i + 1 < total:
        acc += struct.unpack_from("<H", data, i)[0]
        acc = (acc & 0xFFFF) + (acc >> 16)
        i += 2
    if total % 2:
        acc += data[-1]
        acc = (acc & 0xFFFF) + (acc >> 16)
    acc = (acc & 0xFFFF) + (acc >> 16)
    struct.pack_into("<I", data, pe.checksum_off, acc)

    print(f"\n改动总数：{len(changes)}；文件大小 {len(pe.data):#x} → {len(data):#x}")
    if dry:
        print("[dry-run] 不落盘")
        return
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(data)
    print(f"已写出：{out_path}")
    BUILD.mkdir(parents=True, exist_ok=True)
    with open(BUILD / "patch_audit.txt", "w", encoding="utf-8") as f:
        f.write(f"source: {dll}\ncategory\toffset\told\tnew\tnote\n")
        for kind, off, old, new, note in changes:
            f.write(f"{kind}\t{off:#x}\t{old:#x}\t{new:#x}\t{note}\n")
    print(f"审计日志：{BUILD / 'patch_audit.txt'}")


if __name__ == "__main__":
    main()
