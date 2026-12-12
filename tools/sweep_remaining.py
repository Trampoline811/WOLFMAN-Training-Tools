# -*- coding: utf-8 -*-
"""清扫 strings_dump 中仍未翻译的英文候选（排除已译与有意保留项）。"""
import csv
import re
import sys

sys.path.insert(0, ".")
from lea_translations import LEA_TRANSLATIONS

done_srcs = {src for src, _ in LEA_TRANSLATIONS}
dec_en = set()
with open("decisions.tsv", encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        for c in ("darija_now", "english", "french"):
            if r[c].strip():
                dec_en.add(r[c].strip())

CHARS = {"Andy", "Angel", "Antonov", "Ash", "Athena", "B. Jenet", "Benimaru", "Billy",
         "Blue Mary", "Chizuru", "Chris", "Clark", "Darli Dagger", "Dolores",
         "King of Dinosaurs", "Duo Lon", "Elisabeth", "Geese", "Goenitz", "Haohmaru",
         "Heidern", "Hinako", "Iori", "Isla", "Joe", "Gato", "K'", "Kim", "King", "Krohnen",
         "Kula", "Kukri", "Kyo", "Leona", "Luong", "Mai", "Mature", "Maxima", "Meitenkun",
         "Najd", "Nakoruru", "Orochi Chris", "Orochi Shermie", "Orochi Yashiro", "Ralf",
         "Ramon", "Robert", "Rock", "Omega Rugal", "Ryo", "Yamazaki", "Shingo", "Shermie",
         "Shun'ei", "Sylvie", "Terry", "Vanessa", "Vice", "Whip", "Yashiro", "Yuri"}
KEYS_KEEP = {"Space", "Insert", "Delete", "Home", "End", "Page Up", "Page Down", "Tab",
             "W", "A", "S", "D", "OK", "B", "P", "_", "G", "1", "0",
             "F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9", "F10", "F11", "F12"}
EXCLUDE_SUB = ("Copyright", "Permission is hereby", "License", "licence", "fontawesome",
               "Fonticons", "alibaba", "http", ".com", ".jp/", "note.com", "reddit", "atwiki",
               "hatenablog", "ame-arare", "LICENSE.txt", "THIRD_PARTY", "Oubah", "Cornut",
               "Narknon", "Juliette", "473671866", "Bilibili", "ss_", "WOLFMAN_", ".ini",
               ".txt", ".csv", "##", "native_adv", "training_state", "show_notif",
               "confirmation_sound", "sound_volume", "notification_size", "visual_palette",
               "overlay_settings", "48 8B", "48 89", "??", "4889", "struct PS", "SV_POSITION",
               "%Y", "%H", "payload", "element ctor", "sub-object", "operator", "sized",
               "vtbl", "manager", "snapshot object", "slot ->", "epoch", "ReceiveTick",
               "ProcessEvent", "memcpy", "UTF-8", "signature", "Signature", "RVA", "qwords")

rows = []
with open("out/strings_dump.txt", encoding="utf-8") as f:
    for line in f:
        parts = line.rstrip("\n").split("\t")
        if len(parts) < 4:
            continue
        toff, lang, text = parts[0], parts[2], parts[3].strip("'")
        core = text.strip()
        if len(core) < 2:
            continue
        if any(ord(c) < 0x20 for c in text) or "非UTF8" in text:
            continue
        letters = sum(1 for c in core if c.isalpha())
        if letters < 3 or letters < len(core) * 0.45:
            continue
        if text in done_srcs or core in done_srcs or core in dec_en:
            continue
        if re.fullmatch(r"[\s\d%.\-+#udfgsxeXG|:;,]*", core):
            continue
        if any(k in text for k in EXCLUDE_SUB):
            continue
        if core in KEYS_KEEP or core in CHARS:
            continue
        if all(0xE000 <= ord(c) <= 0xF8FF or ord(c) < 0x20 for c in core):
            continue
        if "{" in text and "}" in text:
            continue
        rows.append((toff, lang, text))

print(f"剩余候选 {len(rows)} 条：")
for toff, lang, text in rows:
    print(f"{toff} {lang:<3s} {text[:84]!r}")
