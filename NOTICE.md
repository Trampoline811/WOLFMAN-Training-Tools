# NOTICE

## 项目性质

本仓库是 **WOLFMAN Training Tools** 的非官方中文版（Unofficial Chinese Edition），基于上游
[mfoubah-cmyk/WOLFMAN-Training-Tools](https://github.com/mfoubah-cmyk/WOLFMAN-Training-Tools)
的 V1.0.1 发行版制作。上游项目以 [MIT License](LICENSE.txt) 授权发布，本仓库依据该许可修改并再分发。

**本仓库尚未取得原作者的事先书面确认。** 如原作者提出任何要求（署名调整、下架、停止分发等），本仓库将配合执行。建议通过 [ko-fi](https://ko-fi.com/wolfmantrainingtools) 或 X [@FGC_WOLFMAN](https://x.com/FGC_WOLFMAN) 支持原作者。

## 修改清单（相对上游 V1.0.1）

| 文件 | 修改 |
|------|------|
| `game/Mods/WOLFMANTrainingTools/dlls/main.dll` | 二进制补丁：约 120 组界面文案的达里雅槽位改为中文串（新增 `.wolfzh` 节）；ImGui 字形范围扩展至 CJK；语言下拉首项改为「中文」；11 处默认语言回退由 1（English）改为 0（中文槽位）。英文、法语槽位与逻辑未改动 |
| `SHA256SUMS.txt` | main.dll 哈希更新；新增中文 PDF 条目 |
| `WOLFMAN_Training_Tools_User_Guide_V1.0.1_zh-CN.pdf` | 新增：中文用户手册（发行包内附带） |
| `README.md` / `README_EN.md` / `NOTICE.md` | 新增或改写为中文版说明 |
| `docs/zh-CN/` | 新增：术语表、菜单对照、中文手册 Markdown 与截图 |
| `tools/` | 新增：补丁与打包脚本（Python，仅仓库内，不含于发行包） |

上游其余文件（安装脚本、UE4SS 组件、第三方许可文本等）保持原样。

## 商标与归属

- 《THE KING OF FIGHTERS XV》及相关商标归 SNK CORPORATION 所有。本 Mod 与 SNK 无关，亦未获得 SNK 的认可或赞助。
- WOLFMAN Training Tools 由 WOLFMAN（Mohamed Oubah）开发，版权归原项目所有。
- 第三方组件（UE4SS、Dear ImGui、Font Awesome、Alibaba PuHuiTi 等）的许可见 [THIRD_PARTY_NOTICES.txt](THIRD_PARTY_NOTICES.txt)。

## 使用范围与免责

- 本 Mod 仅用于《拳皇15》**离线训练模式**，不修改联机行为。
- 本软件按"现状"提供，不附带任何担保；对游戏账号、存档或系统造成的任何影响由使用者自行承担。
- 请从本仓库的 Release 页面或上游官方 Release 获取安装包，不要使用来路不明的转载。
