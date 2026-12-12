"""生成汉化决策草单 decisions_draft.tsv（人工核对后填 zh 列）。

挑选规则（由逐 run 人工核对得出）：
- run 13 导航卡：每卡 10 槽 [icon, 标题三元组×2, 描述三元组]，补 3 个 lang0 槽
- run 23 / 24-41：四槽记录 [标签, 达, 英, 法]，补 pos1
- run 43 / 76 / 93 / 67-72：三槽组 [达,英,法]，补 slot0（67-72 语序已经反汇编确认）
- run 106 下拉框：slot0 → 「中文」
- 其余 run 一律跳过（许可证/URL/热键/枚举/ImGui 内部/调试串）
"""
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from wolfman_pe import PE, DEFAULT_DLL
from extract_strings import scan_slots, read_utf8, runs_of, classify

OUT = Path(__file__).parent / "out"

# 语序已确认 / 按内容验证为 [DA, EN, FR] 的三槽 run
TRI_RUNS = {43: "证据收集场景", 67: "分区 METER", 68: "分区 VISUALIZER",
            69: "分区 TRAINING", 70: "分区 ANALYZERS", 71: "分区 LIBRARIES",
            72: "分区 HELP", 76: "系统消息", 93: "判定框图例(前42槽为14组三元组)"}
QUAD_RUNS = {23: "About 功能块", **{r: "Guide 图例" for r in range(24, 42)}}
DROPDOWN_RUN = 106
NAV_RUN = 13

def main():
    pe = PE(DEFAULT_DLL)
    slots = sorted(scan_slots(pe))
    runs = runs_of(slots)

    rows = []
    for rid, run in enumerate(runs):
        if rid == DROPDOWN_RUN:
            rows.append((run[0][0], rid, "dropdown", read_utf8(pe, run[0][1]),
                         read_utf8(pe, run[1][1]), read_utf8(pe, run[2][1])))
        elif rid == NAV_RUN:
            if len(run) != 131:
                print(f"!! 导航卡 run 长度异常：{len(run)}")
            for card in range(len(run) // 10):
                base = card * 10
                icon = read_utf8(pe, run[base][1])
                for off in (1, 4, 7):  # 标题×2 + 描述 的 lang0 槽
                    so = run[base + off][0]
                    en = read_utf8(pe, run[base + off + 1][1])
                    da = read_utf8(pe, run[base + off][1])
                    rows.append((so, rid, f"nav{card}{'title1' if off==1 else 'title2' if off==4 else 'desc'}"
                                 f"[{icon}]", da, en, read_utf8(pe, run[base + off + 2][1])))
        elif rid in TRI_RUNS:
            limit = 42 if rid == 93 else len(run)
            n = min(len(run), limit)
            if n % 3:
                print(f"!! run {rid} 长度 {n} 非 3 倍数")
            for k in range(0, n - 2, 3):
                s0, s1, s2 = run[k], run[k + 1], run[k + 2]
                rows.append((s0[0], rid, "tri", read_utf8(pe, s0[1]),
                             read_utf8(pe, s1[1]), read_utf8(pe, s2[1])))
        elif rid in QUAD_RUNS:
            if len(run) % 4:
                print(f"!! run {rid} 长度 {len(run)} 非 4 倍数")
            for k in range(0, len(run) - 3, 4):
                ch = run[k:k + 4]
                rows.append((ch[1][0], rid, "quad", read_utf8(pe, ch[1][1]),
                             read_utf8(pe, ch[2][1]), read_utf8(pe, ch[3][1])))

    seen = set()
    dup = 0
    with open(OUT / "decisions_draft.tsv", "w", encoding="utf-8", newline="") as f:
        f.write("slot\trun\tkind\tdarija_now\tenglish\tfrench\tzh\n")
        for so, rid, kind, da, en, fr in rows:
            if so in seen:
                dup += 1
            seen.add(so)
            f.write(f"{so:#x}\t{rid}\t{kind}\t{da}\t{en}\t{fr}\t\n")
    print(f"待汉化槽位：{len(rows)}（重复槽 {dup}）；已写 decisions_draft.tsv")
    kinds = {}
    for _, _, k, _, _, _ in rows:
        key = k.split('[')[0].rstrip('0123456789')
        kinds[key] = kinds.get(key, 0) + 1
    print("分类统计：", kinds)

if __name__ == "__main__":
    main()
