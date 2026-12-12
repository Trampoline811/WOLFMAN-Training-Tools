"""扫描 main.dll 三语指针槽（v3：位置分块 + 表级语序检测）。

核心模型（由侦察与内存核实得出）：
- UI 点位 = 连续槽位组，组内含达/英/法三个槽；语序随表而异（多数 [DA,EN,FR]，个别 [EN,FR,DA]）。
- 未翻译点位：达槽与英槽同指英文串（共享指针），仍需顶替。
- 另有两类结构：[key,DA,EN,FR] 四槽记录（key 为内部 ID，不译）；纯单语数组（热键名等，不译）。
- 0x3DC3A0 下拉框是特殊表：三个选项名各占一槽。
产出：
  worksheet.tsv      每个待汉化达槽一行（含英文/法文参照、语序、复核标记）
  review_runs.txt    人工复核清单（不可分块/纯英文 run）
  slot_inventory.txt 全量槽位邻位清单
  strings_dump.txt / misc_lea_strings.txt
"""
import struct
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from wolfman_pe import PE, DEFAULT_DLL

OUT = Path(__file__).parent / "out"
STR_LO, STR_HI = 0x16D000, 0x18C000
DROPDOWN_RUN_OFF = 0x3DC3A0

DARIJA_WORDS = re.compile(
    r"\b(dyal|dyalha|dyalo|bin|b7al|7ala|7it|9add|9bel|mzyan|mzn|wla|3la|3adiya|3nd|"
    r"khas|kans|wach|bghit|kayn|fih|fha|hadchi|had|chi|jdid|khedas|twa9of|staghri9|"
    r"khedma|glta|s7i7|nes|khtar|jmoa|o |mn |foq|mora|Testi|Jouj|nhoud|derba)\b", re.I)
DARIJA_DIGIT = re.compile(r"[a-z]{2,}\d|\d[a-z]{2,}", re.I)
FRENCH_MARKS = re.compile(
    r"[éèêëàâçôîïûù]|'|\b(le|la|les|de|des|du|une|un|est|dans|pour|avec|sur|entre|"
    r"attaque|zone|libre|observee?s?|arret|affiche?s?|active?s?|inactif|couleur|"
    r"taille|position|opacite|reinitialiser|enregistrer|charger|supprimer|bibliotheque|"
    r"communaute|analyseurs?|verifie|garder|apres|mise|reveil|adverse|votres?)\b", re.I)


def classify(text):
    t = text.strip()
    if not t:
        return "empty"
    dj = bool(DARIJA_WORDS.search(t)) or bool(DARIJA_DIGIT.search(t))
    fr = bool(FRENCH_MARKS.search(t))
    if dj:
        return "da"
    if fr:
        return "fr"
    return "en"


def looks_like_string(pe, off):
    if off <= STR_LO or off >= STR_HI:
        return False
    if pe.data[off - 1] != 0:
        return False
    try:
        pe.cstr(off, 800).decode("utf-8")
    except UnicodeDecodeError:
        return False
    return True


def looks_like_string_anywhere(pe, off):
    """放宽区域限制：仅要求串起点 + 可解码（用于 .data 段指针）。"""
    if off < 0x1000 or off >= len(pe.data):
        return False
    if pe.data[off - 1] != 0:
        return False
    try:
        pe.cstr(off, 800).decode("utf-8")
    except UnicodeDecodeError:
        return False
    sec = pe.section_by_off(off)
    return sec is not None and sec["name"] in (".rdata", ".data")


def scan_slots(pe):
    slots = []
    for s in pe.sections:
        if s["name"] not in (".rdata", ".data"):
            continue
        strict = s["name"] == ".rdata"
        for off in range(s["roff"], s["roff"] + s["rsize"] - 8, 8):
            (q,) = struct.unpack_from("<Q", pe.data, off)
            if q < pe.image_base:
                continue
            try:
                toff = pe.va2off(q)
            except ValueError:
                continue
            ok = looks_like_string(pe, toff) if strict else looks_like_string_anywhere(pe, toff)
            if ok:
                slots.append((off, toff))
    return slots


def read_utf8(pe, off):
    return pe.cstr(off, 800).decode("utf-8", "replace")


def runs_of(slots):
    runs, cur = [], [slots[0]]
    for a, b in zip(slots, slots[1:]):
        if b[0] - a[0] == 8:
            cur.append(b)
        else:
            runs.append(cur)
            cur = [b]
    runs.append(cur)
    return runs


def chunk_score(pe, run, size):
    if len(run) % size:
        return None
    chunks = [run[i:i + size] for i in range(0, len(run), size)]
    localized = 0
    for ch in chunks:
        kinds = [classify(read_utf8(pe, t)) for _, t in ch]
        if size == 4:
            localized += sum(1 for k in kinds[1:] if k in ("da", "fr"))
        else:
            localized += sum(1 for k in kinds if k in ("da", "fr"))
    return localized, chunks


def analyze_run(pe, rid, run):
    """返回 (kind, chunks, order, review_reason)。order 是达槽在组内的位置（0 基，三语槽内）。"""
    n = len(run)
    if n < 3:
        return None, None, None, f"run 长度 {n}<3"
    c3 = chunk_score(pe, run, 3)
    c4 = chunk_score(pe, run, 4)
    if c3 is None and c4 is None:
        return None, None, None, f"run 长度 {n} 非 3/4 倍数"
    kind, chunks = "tri", c3[1] if c3 else None
    if c4 and (c3 is None or c4[0] > c3[0]):
        kind, chunks = "quad", c4[1]

    # 语序检测：统计已翻译组中 da/fr 出现的位置
    da_pos, fr_pos = Counter(), Counter()
    for ch in chunks:
        langs = ch[1:] if kind == "quad" else ch
        kinds = [classify(read_utf8(pe, t)) for _, t in langs]
        for i, k in enumerate(kinds):
            if k == "da":
                da_pos[i] += 1
            elif k == "fr":
                fr_pos[i] += 1
    if not da_pos:
        return kind, chunks, None, "run 内无已翻译组（纯英文）"
    order = da_pos.most_common(1)[0][0]
    fr_agree = fr_pos.most_common(1)[0][0] if fr_pos else None
    note = ""
    if fr_agree is not None and fr_agree == order:
        note = "（法槽与达槽同位？需人工复核）"
    return kind, chunks, order, note


def main():
    dll = DEFAULT_DLL
    if "--dll" in sys.argv:
        dll = Path(sys.argv[sys.argv.index("--dll") + 1])
    pe = PE(dll)
    OUT.mkdir(exist_ok=True)

    slots = scan_slots(pe)
    slots.sort()
    by_sec = Counter(pe.section_by_off(o)["name"] for o, _ in slots)
    print(f"指针槽总数：{len(slots)}  分布：{dict(by_sec)}")
    runs = runs_of(slots)
    print(f"连续 run 数：{len(runs)}")

    rows, reviews = [], []
    all_chunks = []
    for rid, run in enumerate(runs):
        if run[0][0] == DROPDOWN_RUN_OFF:
            rows.append({"run": rid, "chunk": 0, "order": "dropdown", "da_slot": run[0][0],
                         "da": read_utf8(pe, run[0][1]),
                         "en": read_utf8(pe, run[1][1]), "fr": read_utf8(pe, run[2][1]),
                         "note": "语言下拉选项表（特例）"})
            continue
        kind, chunks, order, note = analyze_run(pe, rid, run)
        if chunks is None:
            reviews.append((rid, [list(run)], note))
            all_chunks.append((rid, "raw", 0, run, note))
            continue
        if order is None:
            reviews.append((rid, [list(c) for c in chunks], note))
            for ci, ch in enumerate(chunks):
                all_chunks.append((rid, kind, ci, ch, note))
            continue
        for ci, ch in enumerate(chunks):
            langs = ch[1:] if kind == "quad" else ch
            da_slot, da_toff = langs[order]
            others = [l for i, l in enumerate(langs) if i != order]
            en = next((read_utf8(pe, t) for _, t in others if classify(read_utf8(pe, t)) == "en"), "")
            fr = next((read_utf8(pe, t) for _, t in others if classify(read_utf8(pe, t)) == "fr"), "")
            da = read_utf8(pe, da_toff)
            warn = note
            if classify(da) == "da":
                pass
            else:
                warn = (warn + "；达槽内容非达里雅（未翻译点位，英文同址）").strip("；")
            rows.append({"run": rid, "chunk": ci, "order": f"{order}{'/quad' if kind=='quad' else ''}",
                         "da_slot": da_slot, "da": da, "en": en, "fr": fr, "note": warn})
            all_chunks.append((rid, kind, ci, ch, "auto"))

    with open(OUT / "all_chunks.tsv", "w", encoding="utf-8", newline="") as f:
        f.write("run\tkind\tchunk\tstatus\ttexts\n")
        for rid, kind, ci, ch, status in all_chunks:
            texts = " || ".join(read_utf8(pe, t)[:70].replace("\t", " ") for _, t in ch)
            f.write(f"{rid}\t{kind}\t{ci}\t{status}\t{texts}\n")

    print(f"待汉化点位：{len(rows)}；人工复核 run：{len(reviews)}")

    with open(OUT / "worksheet.tsv", "w", encoding="utf-8", newline="") as f:
        f.write("da_slot\trun\tchunk\torder\tdarija\tenglish\tfrench\tnote\tzh\n")
        for r in rows:
            f.write(f"{r['da_slot']:#x}\t{r['run']}\t{r['chunk']}\t{r['order']}\t"
                    f"{r['da']}\t{r['en']}\t{r['fr']}\t{r['note']}\t\n")

    with open(OUT / "review_runs.txt", "w", encoding="utf-8") as f:
        for rid, chunks, reason in reviews:
            f.write(f"=== run {rid}：{reason} ===\n")
            for ch in chunks:
                for off, toff in ch:
                    f.write(f"  slot@{off:#x} -> {toff:#x} {read_utf8(pe, toff)!r}\n")

    slot_offs = [o for o, _ in slots]
    with open(OUT / "slot_inventory.txt", "w", encoding="utf-8") as f:
        for idx, (off, toff) in enumerate(slots):
            ctx = []
            for j in range(max(0, idx - 3), min(len(slots), idx + 4)):
                o2, t2 = slots[j]
                mark = "*" if j == idx else " "
                gap = o2 - slots[j - 1][0] if j else 0
                ctx.append(f"{mark}{o2:#x}+{gap}{read_utf8(pe, t2)[:44]!r}")
            f.write(f"[{idx}] slot@{off:#x} sec={pe.section_by_off(off)['name']}\n"
                    + "\n".join(ctx) + "\n\n")

    off = STR_LO
    with open(OUT / "strings_dump.txt", "w", encoding="utf-8") as f:
        while off < STR_HI:
            if pe.data[off] == 0:
                off += 1
                continue
            raw = pe.cstr(off, 4096)
            try:
                txt = raw.decode("utf-8")
            except UnicodeDecodeError:
                txt, raw = "<非UTF8>", b"?"
            f.write(f"{off:#08x}\t{pe.off2va(off):#x}\t{classify(txt)}\t{txt!r}\n")
            off += len(raw) + 1

    d = pe.data
    text = next(s for s in pe.sections if s["name"] == ".text")
    leas = []
    for i in range(text["roff"], text["roff"] + text["rsize"] - 7):
        if d[i] not in (0x48, 0x4C) or d[i + 1] != 0x8D:
            continue
        if d[i + 2] & 0xC7 != 0x05:
            continue
        (disp,) = struct.unpack_from("<i", d, i + 3)
        tgt_va = pe.off2va(i) + 7 + disp
        try:
            toff = pe.va2off(tgt_va)
        except ValueError:
            continue
        if STR_LO <= toff < STR_HI and pe.data[toff - 1] == 0:
            leas.append((i, toff))
    with open(OUT / "misc_lea_strings.txt", "w", encoding="utf-8") as f:
        for lo, toff in leas:
            f.write(f"lea@{lo:#08x}\tstr@{toff:#08x}\t{read_utf8(pe, toff)!r}\n")
    print(f"rip-lea 命中：{len(leas)} 处")
    print(f"产出目录：{OUT}")


if __name__ == "__main__":
    main()
