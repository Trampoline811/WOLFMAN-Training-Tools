"""差集：全部指针槽 - 已翻译 122 槽 = 剩余候选点位（供人工翻译审阅）。"""
import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from wolfman_pe import PE, DEFAULT_DLL
from extract_strings import scan_slots, read_utf8, runs_of, classify

TOOLS = Path(__file__).parent
pe = PE(DEFAULT_DLL)
slots = sorted(scan_slots(pe))
runs = runs_of(slots)

slot_pos = {}
for rid, run in enumerate(runs):
    for pos, (off, toff) in enumerate(run):
        slot_pos[off] = (rid, pos, len(run))

patched = set()
with open(TOOLS / "decisions.tsv", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f, delimiter="\t"):
        patched.add(int(row["slot"], 16))

# 免译：按键名 / 纯格式串 / 许可与 URL / 内部标识 / 角色名表
KEYS = {"Home", "End", "Insert", "Delete", "Space", "Tab", "W", "A", "S", "D",
        "Page Up", "Page Down", "Backspace", "Escape", "Up", "Down", "Left", "Right"}
KEYS |= {f"F{i}" for i in range(1, 13)} | {f"Numpad {i}" for i in range(10)}
FORMAT_RE = re.compile(r"^(%[-+0-9.#]*(d|u|s|f|g|e|X|x)[a-zA-Z:|/ ]*|%[a-zA-Z]|[\s\-–—+.·|/])+$")
EXCLUDE_SUB = ("Copyright", "Permission is hereby", "THE SOFTWARE", "License", "license",
               "fontawesome", "Fonticons", "alibabagroup", "http", ".com/", ".com", ".jp",
               ".md", ".csv", ".txt", ".h\"", "native_adv", "training_state", "WOLFMAN_Backups",
               "ImGui", "PolyHook", "UE4SS", "48 8B", "48 89", "??", "struct PS", "SV_POSITION",
               "operator new", "payload", "element ctor", "sub-object", "sized operator",
               "slot -> manager", "ss_", "Bilibili UID", "4889", "Oubah", "Cornut", "Narknon",
               "Juliette", "473671866", "hatenablog", "atwiki", "note.com", "reddit", "ame-arare")
# 角色名表：含 'All characters' 的 run，除结构项外全部排除
char_excl = set()
for rid, run in enumerate(runs):
    texts = [read_utf8(pe, t) for _, t in run]
    if "All characters" in texts:
        for (off, toff), t in zip(run, texts):
            if t not in ("All characters", "Safe Jump", "Meaty", "Combo"):
                char_excl.add(off)
        break

rows = []
for off, toff in slots:
    if off in patched or off in char_excl:
        continue
    text = read_utf8(pe, toff)
    stripped = text.replace("\uf0c7", "").replace("\uf0e2", "").replace("\uf2ea", "")
    core = stripped.strip()
    if len(core) < 2:
        continue
    if core in KEYS:
        continue
    if FORMAT_RE.match(core):
        continue
    if any(k in text for k in EXCLUDE_SUB):
        continue
    if all(0xE000 <= ord(c) <= 0xF8FF or ord(c) < 0x20 for c in core):
        continue
    rid, pos, rlen = slot_pos.get(off, (-1, -1, 0))
    kind = ""
    if rid >= 0:
        run = runs[rid]
        n = len(run)
        # 组结构提示：3 的倍数 → 三元组；5 槽一组 → 四元组；否则散点
        if n % 5 == 0 and n >= 20:
            kind = f"quad-ish(pos {pos % 5}/5, run {rid} len {n})"
        elif n % 3 == 0:
            kind = f"tri-ish(pos {pos % 3}/3, run {rid} len {n})"
        else:
            kind = f"run{rid} len{n} pos{pos}"
    rows.append((off, toff, kind, classify(core), text))

out = TOOLS / "out" / "candidates_rest.tsv"
with open(out, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["slot_off", "str_off", "struct", "lang", "text"])
    for off, toff, kind, lang, text in rows:
        w.writerow([f"{off:#x}", f"{toff:#x}", kind, lang, text.replace("\t", "\\t").replace("\n", "\\n")])
print(f"候选 {len(rows)} 条 → {out}")
for rid, run in enumerate(runs):
    for off, toff in run:
        if off not in patched and off not in char_excl and any(r[0] == off for r in rows):
            pass
# 打印供快速浏览（带上下文窗口）
for i, (off, toff, kind, lang, text) in enumerate(rows):
    print(f"{i:3d} {off:#x} {kind:<28s} {lang:<3s} {text[:90]!r}")
