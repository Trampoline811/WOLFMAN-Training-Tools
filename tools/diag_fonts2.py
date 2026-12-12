"""诊断 v3：宽窗口扫描 4 个 AddFont 调用点附近的范围来源；定位 0xc2688/0xc7bd9 所属函数。"""
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from wolfman_pe import PE
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

ORIG = Path(r"E:/KOF15/WALFMAN-MOD/WOLFMAN_Training_Tools_V1.0.1/game/Mods/WOLFMANTrainingTools/dlls/main.dll")
ADDFONT = 0xC2EB0
PHT_SIZE = 0x194564
FA_SIZE = 0x669EC
IB = 0x180000000

pe = PE(ORIG)
d = pe.data
md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = True
text = next(s for s in pe.sections if s["name"] == ".text")
X86_REG_RIP, X86_OP_REG, X86_OP_IMM, X86_OP_MEM = 41, 1, 2, 3

GETTERS = {0xC6880: "ChineseFull", 0xC6950: "Cyrillic", 0xC6960: "Default",
           0xC6970: "Greek", 0xC6980: "Japanese(lazy)", 0xC69F0: "Korean",
           0xC6A00: "Hebrew?", 0xC6A10: "Vietnamese"}

ARRAYS = [0x164bec, 0x164bf8, 0x164c08, 0x164c20, 0x167740, 0x167758, 0x167768,
          0x3a5000, 0x3a5018, 0x3e42f0, 0x3e4304, 0x165fd0, 0x16773e]


def rva(off):
    return pe.off2va(off) - IB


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


def disasm_chain(site_off, max_back):
    site_va = pe.off2va(site_off)
    best = []
    for back in range(max_back, 0x08, -1):
        start = site_off - back
        try:
            insns = list(md.disasm(d[start:site_off], pe.off2va(start)))
        except Exception:
            continue
        if insns and insns[-1].address + insns[-1].size == site_va and len(insns) > len(best):
            best = insns
    return best


sites = []
for i in range(text["roff"], text["roff"] + text["rsize"] - 5):
    if d[i] != 0xE8:
        continue
    (rel,) = struct.unpack_from("<i", d, i + 1)
    if (pe.off2va(i) + 5 + rel) - IB == ADDFONT:
        sites.append(i)

for site in sites:
    r = rva(site)
    print(f"\n########## AddFont site @{r:#x} ##########")
    chain = disasm_chain(site, 0xA00)
    print(f"指令链长度: {len(chain)}")
    for ins in chain:
        ops = ins.operands
        note = ""
        if ins.mnemonic == "call" and ops and ops[0].type == X86_OP_IMM:
            t = ins.address + ins.size + ops[0].imm - IB
            if t in GETTERS:
                note = f"   >>> getter {GETTERS[t]}"
            elif t == ADDFONT:
                note = "   >>> AddFont 本体"
        if ins.mnemonic == "lea" and len(ops) == 2 and ops[1].type == X86_OP_MEM and ops[1].mem.base == X86_REG_RIP:
            t = ins.address + ins.size + ops[1].mem.disp - IB
            if t in ARRAYS:
                note = f"   >>> 范围数组/缓冲@{t:#x} {GETTERS.get(t, '')}"
            else:
                arr = dump_ranges(t)
                if arr and len(arr) <= 24 and arr[0][0] <= 0x40:
                    note = f"   >>> 疑似数组@{t:#x}: {arr[:6]}"
        if ins.mnemonic == "mov" and len(ops) == 2 and ops[0].type == X86_OP_REG and ops[1].type == X86_OP_IMM:
            if ops[1].imm in (PHT_SIZE, FA_SIZE):
                note = f"   >>> 字体 blob 尺寸"
        # 栈上 qword 写（找 5 号参数槽）
        if ins.mnemonic == "mov" and len(ops) == 2 and ops[0].type == 3 and ops[0].mem.base == 25 and ops[0].size == 8 \
                and ops[0].mem.index == 0 and ops[1].type == X86_OP_REG:
            rn = ins.reg_name(ops[1].reg)
            note += f"   [rsp{ops[0].mem.disp:+#x}] <- {rn}"
        if ins.mnemonic in ("sub", "add") and len(ops) == 2 and ops[0].type == 3 and ops[0].mem.base == 25:
            note += "   <<< rsp 调整"
        if note:
            print(f"  {ins.address - IB:#x}: {ins.mnemonic} {ins.op_str}{note}")

# 0xc2688 / 0xc7bd9 上下文（它们 lea 默认数组）
print("\n\n########## 默认数组 {0x20,0xFF} 的另两个 lea 引用上下文 ##########")
for ref in (0xC2688, 0xC7BD9):
    off = pe.va2off(IB + ref)
    print(f"\n--- ref @{ref:#x} 向后 8 条 ---")
    back = off - 0x60
    insns = list(md.disasm(d[back:off + 0x40], IB + rva(back)))
    sel = [x for x in insns if x.address - IB <= ref][-8:]
    for ins in sel:
        print(f"  {ins.address - IB:#x}: {ins.mnemonic} {ins.op_str}")
    print(f"  @{ref:#x} 之后 4 条:")
    for ins in [x for x in insns if x.address - IB > ref][:4]:
        print(f"  {ins.address - IB:#x}: {ins.mnemonic} {ins.op_str}")
