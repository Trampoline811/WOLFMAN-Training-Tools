"""诊断 v5：解码关键 lea 目标；完整枚举初始化/菜单函数内的范围来源。"""
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from wolfman_pe import PE
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

ORIG = Path(r"E:/KOF15/WALFMAN-MOD/WOLFMAN_Training_Tools_V1.0.1/game/Mods/WOLFMANTrainingTools/dlls/main.dll")
IB = 0x180000000
PHT_SIZE = 0x194564
FA_SIZE = 0x669EC

pe = PE(ORIG)
d = pe.data
md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = True
text = next(s for s in pe.sections if s["name"] == ".text")
X86_REG_RIP, X86_OP_IMM, X86_OP_MEM = 41, 2, 3

GETTERS = {0xC6880: "ChineseFull", 0xC6950: "Cyrillic", 0xC6960: "Default",
           0xC6970: "Greek", 0xC6980: "Japanese(lazy)", 0xC69F0: "Korean",
           0xC6A00: "Hebrew?", 0xC6A10: "Vietnamese"}


def rva(off):
    return pe.off2va(off) - IB


def sec_of_rva(r):
    for s in pe.sections:
        if s["va"] <= r < s["va"] + max(s["vsize"], s["rsize"]):
            return s["name"]
    return "?"


def dump_ranges(va_rva):
    try:
        off = pe.va2off(IB + va_rva)
    except ValueError:
        return None
    pairs = []
    while off + 4 <= len(d):
        a, b = struct.unpack_from("<HH", d, off)
        off += 4
        if a == 0:
            break
        pairs.append((a, b))
        if len(pairs) > 4096:
            return None
    return pairs or None


def decode_lea(off, tag):
    # lea reg, [rip+disp32]: 48/4C 8D modrm(mod=0,rm=101)
    if d[off] in (0x48, 0x4C) and d[off + 1] == 0x8D and d[off + 2] & 0xC7 == 0x05:
        (disp,) = struct.unpack_from("<i", d, off + 3)
        t = (pe.off2va(off) + 7 + disp) - IB
        arr = dump_ranges(t)
        print(f"  [{tag}] @{rva(off):#x} lea -> {t:#x}（{sec_of_rva(t)}）"
              f" 数组: {arr[:8] if arr else '(非数组/超限)'}")
        return t
    print(f"  [{tag}] @{rva(off):#x} 不是 lea rip 形式: {d[off:off+8].hex()}")
    return None


print("=== 关键 lea 解码 ===")
decode_lea(pe.va2off(IB + 0x230FB), "0x230FB")
decode_lea(pe.va2off(IB + 0x4A5D3), "0x4A5D3")
decode_lea(pe.va2off(IB + 0x4A678), "0x4A678")
decode_lea(pe.va2off(IB + 0x23c83), "0x23c83")
decode_lea(pe.va2off(IB + 0x23df0), "0x23df0")
decode_lea(pe.va2off(IB + 0x23e13), "0x23e13")


def find_func_bounds(site_rva):
    """向前找 int3 边界，向后找下一个 int3 边界，返回 (start_off, end_off)。"""
    off = pe.va2off(IB + site_rva)
    start = off
    while start > text["roff"]:
        if d[start - 1] == 0xCC and d[start - 2] == 0xCC:
            break
        start -= 1
    end = off
    limit = text["roff"] + text["rsize"]
    while end < limit:
        if d[end] == 0xCC and end + 1 < limit and d[end + 1] == 0xCC:
            break
        end += 1
    return start, end


def enumerate_func(name, site_rva):
    s, e = find_func_bounds(site_rva)
    print(f"\n=== {name} 函数边界 rva {rva(s):#x} – {rva(e):#x}（含 site @{site_rva:#x}）===")
    for ins in md.disasm(d[s:e], pe.off2va(s)):
        ops = ins.operands
        if ins.mnemonic == "lea" and len(ops) == 2 and ops[1].type == X86_OP_MEM and ops[1].mem.base == X86_REG_RIP:
            t = ins.address + ins.size + ops[1].mem.disp - IB
            if sec_of_rva(t) in (".rdata", ".data"):
                arr = dump_ranges(t)
                extra = f" 数组: {arr[:6]}" if arr else ""
                print(f"  {ins.address - IB:#x}: lea {ins.reg_name(ops[0].reg)}, [{t:#x}]{extra}")
        if ins.mnemonic == "call" and ops and ops[0].type == X86_OP_IMM:
            t = ins.address + ins.size + ops[0].imm - IB
            if t in GETTERS or t == 0xC2EB0:
                print(f"  {ins.address - IB:#x}: call {t:#x}  {GETTERS.get(t, 'AddFont!')}")


enumerate_func("初始化(init)", 0x23d4a)
enumerate_func("菜单(menu)", 0x4b1dd)
