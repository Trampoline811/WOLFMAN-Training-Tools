"""构建中文版发行包。

以原版 zip 为基座：
1. 替换 game/Mods/WOLFMANTrainingTools/dlls/main.dll 为补丁版
2. 重写 SHA256SUMS.txt（main.dll 新哈希 + 新增 PDF 条目）
3. 注入中文 PDF 手册（包根目录）
产出：release/WOLFMAN_Training_Tools_V1.0.1-cn.1.zip、release/SHA256.txt、独立 PDF 副本
"""
import hashlib
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).parent.parent
SRC_ZIP = Path(r"E:\KOF15\WALFMAN-MOD\WOLFMAN_Training_Tools_V1.0.1.zip")
PATCHED_DLL = ROOT / "release" / "build" / "game" / "Mods" / "WOLFMANTrainingTools" / "dlls" / "main.dll"
ZH_PDF = ROOT / "docs" / "zh-CN" / "WOLFMAN_Training_Tools_User_Guide_V1.0.1_zh.pdf"
RELEASE = ROOT / "release"
TOP = "WOLFMAN_Training_Tools_V1.0.1"
OUT_ZIP = RELEASE / "WOLFMAN_Training_Tools_V1.0.1-cn.1.zip"
PDF_NAME = "WOLFMAN_Training_Tools_User_Guide_V1.0.1_zh-CN.pdf"


def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest().upper()


def main():
    RELEASE.mkdir(exist_ok=True)
    zin = zipfile.ZipFile(SRC_ZIP)
    dll_bytes = PATCHED_DLL.read_bytes()
    pdf_bytes = ZH_PDF.read_bytes()
    print(f"补丁 DLL：{len(dll_bytes)} 字节  sha256={sha256(dll_bytes)[:16]}…")
    print(f"中文 PDF：{len(pdf_bytes)} 字节")

    # 重建 SHA256SUMS.txt
    orig_sums = zin.read(f"{TOP}/SHA256SUMS.txt").decode("utf-8")
    lines = []
    for line in orig_sums.splitlines():
        if line.startswith("#") or not line.strip():
            lines.append(line)
            continue
        h, rel = line.split("  ", 1)
        rel = rel.strip()
        if rel == "game/Mods/WOLFMANTrainingTools/dlls/main.dll":
            lines.append(f"{sha256(dll_bytes)}  {rel}")
        else:
            lines.append(line)
    lines.append(f"{sha256(pdf_bytes)}  {PDF_NAME}")
    header = lines[0]
    lines[0] = header.replace("Official Release", "Unofficial Chinese Release (cn.1)")
    new_sums = "\n".join(lines) + "\n"

    # 写新 zip
    with zipfile.ZipFile(OUT_ZIP, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            if item.filename == f"{TOP}/game/Mods/WOLFMANTrainingTools/dlls/main.dll":
                zout.writestr(item.filename, dll_bytes)
            elif item.filename == f"{TOP}/SHA256SUMS.txt":
                zout.writestr(item.filename, new_sums.encode("utf-8"))
            else:
                zout.writestr(item.filename, zin.read(item.filename))
        zout.writestr(f"{TOP}/{PDF_NAME}", pdf_bytes)
    zin.close()

    zip_bytes = OUT_ZIP.read_bytes()
    print(f"发行包：{OUT_ZIP}  {len(zip_bytes)} 字节")
    print(f"  zip sha256 = {sha256(zip_bytes)}")

    # SHA256.txt（对外校验文件：发行包 + 独立 PDF + 包内清单指针）
    standalone = RELEASE / "WOLFMAN_Training_Tools_User_Guide_V1.0.1_zh-CN.pdf"
    shutil.copyfile(ZH_PDF, standalone)
    print(f"独立 PDF：{standalone}")
    (RELEASE / "SHA256.txt").write_text(
        "# WOLFMAN Training Tools v1.0.1-cn.1 (Unofficial Chinese Release)\n"
        f"{sha256(zip_bytes)}  WOLFMAN_Training_Tools_V1.0.1-cn.1.zip\n"
        f"{sha256(standalone.read_bytes())}  WOLFMAN_Training_Tools_User_Guide_V1.0.1_zh-CN.pdf\n"
        "\n包内完整性由压缩包内 SHA256SUMS.txt 校验（Install.bat 会自动执行）。\n",
        encoding="utf-8")
    print(f"校验文件：{RELEASE / 'SHA256.txt'}")

    # 自检：重新打开发行包验证 main.dll 与 PDF
    zc = zipfile.ZipFile(OUT_ZIP)
    assert sha256(zc.read(f"{TOP}/game/Mods/WOLFMANTrainingTools/dlls/main.dll")) == sha256(dll_bytes)
    assert zc.read(f"{TOP}/{PDF_NAME}") == pdf_bytes
    sums_in_pkg = zc.read(f"{TOP}/SHA256SUMS.txt").decode("utf-8")
    assert sha256(dll_bytes) in sums_in_pkg and sha256(pdf_bytes) in sums_in_pkg
    zc.close()
    print("自检通过：发行包内 DLL/PDF/清单一致")


if __name__ == "__main__":
    main()
