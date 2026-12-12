"""WOLFMAN main.dll PE 解析公共模块。

提供文件偏移 / RVA / VA 三者换算、C 字符串读取、节表信息。
所有补丁脚本共享本模块，保证偏移口径一致。
"""
import struct
from pathlib import Path

DEFAULT_DLL = Path(r"E:\KOF15\WALFMAN-MOD\WOLFMAN_Training_Tools_V1.0.1\game\Mods\WOLFMANTrainingTools\dlls\main.dll")


class PE:
    def __init__(self, path=DEFAULT_DLL):
        self.path = Path(path)
        self.data = self.path.read_bytes()
        d = self.data
        e_lfanew = struct.unpack_from("<I", d, 0x3C)[0]
        assert d[e_lfanew:e_lfanew + 4] == b"PE\0\0", "PE 签名不符"
        coff = e_lfanew + 4
        self.num_sections = struct.unpack_from("<H", d, coff + 2)[0]
        opt_size = struct.unpack_from("<H", d, coff + 16)[0]
        opt = coff + 20
        magic = struct.unpack_from("<H", d, opt)[0]
        assert magic == 0x20B, "仅支持 PE32+"
        self.image_base = struct.unpack_from("<Q", d, opt + 24)[0]
        self.checksum_off = opt + 64
        self.checksum = struct.unpack_from("<I", d, self.checksum_off)[0]
        self.sections = []
        st = opt + opt_size
        for i in range(self.num_sections):
            o = st + i * 40
            name = d[o:o + 8].rstrip(b"\0").decode("ascii", "replace")
            vsize, va, rsize, roff = struct.unpack_from("<IIII", d, o + 8)
            self.sections.append({"name": name, "vsize": vsize, "va": va,
                                  "rsize": rsize, "roff": roff})

    def section_by_off(self, off):
        for s in self.sections:
            if s["roff"] <= off < s["roff"] + s["rsize"]:
                return s
        return None

    def off2rva(self, off):
        s = self.section_by_off(off)
        if s is None:
            raise ValueError(f"offset {off:#x} 不在任何节的原始数据内")
        return s["va"] + (off - s["roff"])

    def rva2off(self, rva):
        for s in self.sections:
            if s["va"] <= rva < s["va"] + max(s["vsize"], s["rsize"]):
                return s["roff"] + (rva - s["va"])
        raise ValueError(f"rva {rva:#x} 不在任何节内")

    def off2va(self, off):
        return self.image_base + self.off2rva(off)

    def va2off(self, va):
        return self.rva2off(va - self.image_base)

    def cstr(self, off, max_len=2048):
        d = self.data
        end = d.find(b"\0", off, off + max_len)
        if end < 0:
            end = off + max_len
        return d[off:end]

    def fix_checksum(self):
        """重算 PE 校验和并写回（仅内存映像，调用方负责落盘）。"""
        d = bytearray(self.data)
        struct.pack_into("<I", d, self.checksum_off, 0)
        total = len(d)
        acc = 0
        i = 0
        while i + 1 < total:
            acc += struct.unpack_from("<H", d, i)[0]
            acc = (acc & 0xFFFF) + (acc >> 16)
            i += 2
        if total % 2:
            acc += d[-1]
            acc = (acc & 0xFFFF) + (acc >> 16)
        acc = (acc & 0xFFFF) + (acc >> 16)
        struct.pack_into("<I", d, self.checksum_off, acc)
        self.data = bytes(d)
