"""诊断 v4：谁引用 {0x20,0x7E} 数组 0x182110；.data 是否有静态 ImFontConfig 模板。"""
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from wolfman_pe import PE

ORIG = Path(r"E:/KOF15/WALFMAN-MOD/WOLFMAN_Training_Tools_V1.0.1/game/Mods/WOLFMANTrainingTools/dlls/main.dll")
IB = 0x180000000
ASCII_ARRAY = 0x182110
PHT_SIZE = 0x194564
FA_SIZE = 0x669EC

pe = PE(ORIG)
d = pe.data
text = next(s for s in pe.sections if s["name"] == ".text")


def rva(off):
    return pe.off2va(off) - IB


def sec_of_rva(r):
    for s in pe.sections:
        if s["va"] <= r < s["va"] + max(s["vsize"], s["rsize"]):
            return s["name"]
    return "?"


def dump_cfg(off, tag):
    """把 off 视为 FontDataSize 字段位置，按 ImFontConfig 布局解读。"""
    fd = struct.unpack_from("<Q", d, off - 8)[0]
    fds = struct.unpack_from("<I", d, off)[0]
    sz_px = struct.unpack_from("<f", d, off + 0x14)[0]
    osh = d[off + 0x1A]
    osv = d[off + 0x1B]
    gr = struct.unpack_from("<Q", d, off + 0x30)[0]
    print(f"  [{tag}] @rva {rva(off):#x} ({sec_of_rva(rva(off))}): "
          f"FontData={fd - IB:#x}({fds:#x}) SizePixels={sz_px:g} OS={osh}/{osv} "
          f"GlyphRanges={gr - IB if gr else 0:#x}")
    return gr


print("=== 1) 全文件 qword == IB+0x182110（数据指针引用 ASCII 数组）===")
target = struct.pack("<Q", IB + ASCII_ARRAY)
pos = 0
while True:
    i = d.find(target, pos)
    if i < 0:
        break
    print(f"  文件偏移 {i:#x} → rva {rva(i):#x}（{sec_of_rva(rva(i))}）")
    pos = i + 1

print("\n=== 2) .text 全部 lea rip → 0x182110 ===")
refs = []
for i in range(text["roff"], text["roff"] + text["rsize"] - 7):
    if d[i] not in (0x48, 0x4C) or d[i + 1] != 0x8D or d[i + 2] & 0xC7 != 0x05:
        continue
    (disp,) = struct.unpack_from("<i", d, i + 3)
    if (pe.off2va(i) + 7 + disp) - IB == ASCII_ARRAY:
        refs.append(pe.off2va(i) - IB)
print(f"  {[f'{x:#x}' for x in refs]}")

print("\n=== 3) .data/.rdata 中 FontDataSize==PHT_SIZE 的静态 ImFontConfig 模板 ===")
pos = 0
cfgs = []
while True:
    i = d.find(struct.pack("<I", PHT_SIZE), pos)
    if i < 0:
        break
    if i % 8 == 0 and i >= 8:
        r = rva(i)
        if sec_of_rva(r) in (".data", ".rdata"):
            gr = dump_cfg(i, "PHT")
            cfgs.append((r, gr))
    pos = i + 1

print("\n=== 3b) FontDataSize==FA_SIZE 的模板 ===")
pos = 0
while True:
    i = d.find(struct.pack("<I", FA_SIZE), pos)
    if i < 0:
        break
    if i % 8 == 0 and i >= 8:
        r = rva(i)
        if sec_of_rva(r) in (".data", ".rdata"):
            dump_cfg(i, "FA")
    pos = i + 1

print("\n=== 4) .data 中 qword == IB+0x164bec（直接指向 Default 数组的指针）===")
target2 = struct.pack("<Q", IB + 0x164BEC)
pos = 0
while True:
    i = d.find(target2, pos)
    if i < 0:
        break
    print(f"  文件偏移 {i:#x} → rva {rva(i):#x}（{sec_of_rva(rva(i))}）")
    pos = i + 1
