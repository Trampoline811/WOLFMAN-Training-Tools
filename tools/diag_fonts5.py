"""诊断 v6：菜单函数运行时 ImFontConfig 的 GlyphRanges 赋值来源；.rdata 模板结构解读。"""
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from wolfman_pe import PE
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

ORIG = Path(r"E:/KOF15/WALFMAN-MOD/WOLFMAN_Training_Tools_V1.0.1/game/Mods/WOLFMANTrainingTools/dlls/main.dll")
IB = 0x180000000

pe = PE(ORIG)
d = pe.data
md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = True
X86_REG_RIP, X86_OP_MEM, X86_OP_IMM, X86_OP_REG = 41, 3, 2, 1


def rva(off):
    return pe.off2va(off) - IB


def dump_words(va_rva, n=16):
    off = pe.va2off(IB + va_rva)
    vals = struct.unpack_from(f"<{n}H", d, off)
    return " ".join(f"{v:04x}" for v in vals)


def dump_cfg(name, base):
    off = pe.va2off(IB + base)
    fd = struct.unpack_from("<Q", d, off)[0]
    fds = struct.unpack_from("<I", d, off + 8)[0]
    fno = struct.unpack_from("<I", d, off + 0x10)[0]
    szpx = struct.unpack_from("<f", d, off + 0x14)[0]
    osh, osv = struct.unpack_from("<ii", d, off + 0x18)
    gr = struct.unpack_from("<Q", d, off + 0x38)[0]
    gr_note = ""
    if gr:
        tgt = gr - IB
        toff = pe.va2off(gr)
        pairs = []
        while toff + 4 <= len(d) and len(pairs) < 12:
            a, b = struct.unpack_from("<HH", d, toff)
            toff += 4
            if a == 0:
                break
            pairs.append((a, b))
        gr_note = f" -> {tgt:#x} {pairs}"
    print(f"  [{name}] @{base:#x}: FontData={fd - IB if fd else 0:#x} n={fds:#x} FontNo={fno} "
          f"SizePx={szpx:g} OS={osh}/{osv} GlyphRanges={gr - IB if gr else 0:#x}{gr_note}")


print("=== .rdata 模板结构解读 ===")
for t in (0x181c00, 0x1820c0, 0x1820e0, 0x1820f0):
    dump_cfg(f"模板{t:#x}", t)
print(f"  0x182110 原始字: {dump_words(0x182110, 8)}")
print(f"  0x1820d8 原始字: {dump_words(0x1820d8, 8)}")
print(f"  0x182008 原始字: {dump_words(0x182008, 12)}")
print(f"  0x1825c0 原始字: {dump_words(0x1825c0, 12)}")


def find_func_bounds(site_rva):
    off = pe.va2off(IB + site_rva)
    text = next(s for s in pe.sections if s["name"] == ".text")
    start = off
    while start > text["roff"] and not (d[start - 1] == 0xCC and d[start - 2] == 0xCC):
        start -= 1
    end = off
    limit = text["roff"] + text["rsize"]
    while end < limit and not (d[end] == 0xCC and end + 1 < limit and d[end + 1] == 0xCC):
        end += 1
    return start, end


s, e = find_func_bounds(0x4B1DD)
print(f"\n=== 菜单函数 rva {rva(s):#x}–{rva(e):#x}：对 [reg+0x30]/[reg+0x38] 的 qword 写 ===")
regs = {}
for ins in md.disasm(d[s:e], pe.off2va(s)):
    ops = ins.operands
    # 记录 reg 的来源（lea 立即目标 / mov imm）
    if ins.mnemonic == "lea" and len(ops) == 2 and ops[1].type == X86_OP_MEM and ops[1].mem.base == X86_REG_RIP:
        t = ins.address + ins.size + ops[1].mem.disp - IB
        regs[ins.reg_name(ops[0].reg)] = f"lea→{t:#x}"
    if ins.mnemonic == "mov" and len(ops) == 2 and ops[0].type == X86_OP_REG and ops[1].type == X86_OP_IMM:
        regs[ins.reg_name(ops[0].reg)] = f"imm {ops[1].imm:#x}"
    # 写 [reg+disp] qword
    if ins.mnemonic == "mov" and len(ops) == 2 and ops[0].type == X86_OP_MEM \
            and ops[0].size == 8 and ops[0].mem.base != 0 and ops[0].mem.index == 0 \
            and ops[0].mem.disp in (0x30, 0x34, 0x38):
        src = ""
        if ops[1].type == X86_OP_REG:
            rn = ins.reg_name(ops[1].reg)
            src = f" <- {rn} ({regs.get(rn, '?')})"
        elif ops[1].type == X86_OP_IMM:
            src = f" <- imm {ops[1].imm:#x}"
        elif ops[1].type == X86_OP_MEM and ops[1].mem.base == X86_REG_RIP:
            t = ins.address + ins.size + ops[1].mem.disp - IB
            src = f" <- [{t:#x}]"
        b = ins.reg_name(ops[0].mem.base)
        print(f"  {ins.address - IB:#x}: {ins.mnemonic} [{b}{ops[0].mem.disp:+#x}], ..{src}")
    # memcpy 风格调用前后不管，但打印对 xmm 的大块写 [reg+0x30/0x38]
    if ins.mnemonic == "movups" and ops and ops[0].type == X86_OP_MEM and ops[0].size == 16 \
            and ops[0].mem.base != 0 and ops[0].mem.index == 0 and ops[0].mem.disp in (0x30, 0x38):
        print(f"  {ins.address - IB:#x}: movups [{ins.reg_name(ops[0].mem.base)}{ops[0].mem.disp:+#x}], ..(16B 块写)")
