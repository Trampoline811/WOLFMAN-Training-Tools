<div align="center">

<img src="docs/upstream/images/banner.png" alt="WOLFMAN Training Tools 中文版" width="100%">

# WOLFMAN TRAINING TOOLS — 非官方中文版

**《拳皇15》高级离线训练 Mod · v1.0.1-cn.1**

[English](README_EN.md) | 中文

</div>

> [!IMPORTANT]
> **本仓库是非官方中文版**，基于原作者 [mfoubah-cmyk](https://github.com/mfoubah-cmyk/WOLFMAN-Training-Tools) 的 [WOLFMAN Training Tools V1.0.1](https://github.com/mfoubah-cmyk/WOLFMAN-Training-Tools/releases/tag/v1.0.1) 制作，依据其 **MIT 许可**分发。原项目与本项目均与 SNK 无关。**尚未取得原作者的事先确认**，如原作者提出要求，本项目将配合调整或下架。欢迎通过 [ko-fi](https://ko-fi.com/wolfmantrainingtools) 支持原作者。

## 汉化内容

| 项目 | 说明 |
|------|------|
| Mod 界面文案 | F2 菜单全部页面（导航、页面内容、按钮、滑块、提示条、页脚栏）与系统消息 650 余组词条译为中文（原有英/法语在语言切换后仍可用） |
| F1 实时帧数框 | 状态名（启动 / 持续 / 恢复 / 受击硬直 等）、汇总行（启动 X / 总计 Y / 优势 Z）、玩家标签、安全跳与压起身徽章全部中文 |
| 默认语言 | 首次启动即为中文（原版默认是达里雅语槽位，已由中文顶替） |
| 用户手册 | 24 页中文 PDF 随发行包附带，也可单独下载 |
| 语言切换 | F2 → 设置 → 语言，可在 中文 / English / Français 之间切换 |

**未汉化的部分**：角色名筛选列表、第三方许可正文与署名、内部诊断日志 / CSV 列名保持英文；连接段记法（236P）、按键名（F1–F9）等按社区惯例保留原样。术语译法见 [docs/zh-CN/terminology.md](docs/zh-CN/terminology.md)。

**技术说明**：原版 Mod 的全部文案与字体编译在 `main.dll` 内部，本版通过二进制补丁方式完成汉化——中文串写入新增的 `.wolfzh` 节、指针槽重定向、ImGui 字形范围扩展至 CJK、默认语言改为中文，安装器校验文件同步更新。补丁工具与审计日志见 `tools/`（仓库内）。

## 安装与卸载

1. 下载发行包 `WOLFMAN_Training_Tools_V1.0.1-cn.1.zip` 并**整体解压**。
2. 运行 `Install.bat`（需要 Steam 版《拳皇15》v2.52）。安装器会校验包完整性、自动定位游戏目录并备份原文件。
3. 启动游戏进入**离线训练模式**，按 F2 打开菜单。
4. 卸载：运行 `Uninstall.bat`（保留个人数据）。

## 快捷键速览

| 按键 | 功能 |
|------|------|
| F1 | 显示 / 隐藏帧数表 |
| F2 | 打开 / 关闭菜单 |
| F3 | 重置帧数表与交锋记录 |
| F4 / F5 | 启动诊断追踪 / 导出 CSV |
| F6 / F7 | 快速存档 / 快速读档 |
| F8 / F9 | 上一个 / 下一个存档槽位 |

完整说明见中文手册（发行包内 `WOLFMAN_Training_Tools_User_Guide_V1.0.1_zh-CN.pdf`，或 [docs/zh-CN/](docs/zh-CN/) 在线版）。

## 上游与许可

- 上游项目：[mfoubah-cmyk/WOLFMAN-Training-Tools](https://github.com/mfoubah-cmyk/WOLFMAN-Training-Tools)（MIT License，Copyright (c) 2026 WOLFMAN / Mohamed Oubah）
- 本仓库的修改同样以 **MIT** 发布；第三方组件许可见 [THIRD_PARTY_NOTICES.txt](THIRD_PARTY_NOTICES.txt) 与 [NOTICE.md](NOTICE.md)。
- 本 Mod 仅限**离线训练模式**使用，不修改联机行为；对游戏账号或存档的风险由使用者自行承担。

## 仓库结构

| 路径 | 内容 |
|------|------|
| `game/`、`installer/`、`Install.bat`、`Uninstall.bat` | 上游安装包内的文本文件与安装脚本，保持相对布局，供安装器校验与追溯 |
| `docs/zh-CN/` | 中文手册源文件与翻译底稿（术语表、菜单对照） |
| `docs/upstream/` | 上游 README 的横幅与截图；英文 PDF 仅本地留存，不入库 |
| `tools/` | 二进制补丁、独立复核与打包脚本 |
| `release/` | 本机打包输出（已忽略，不入库） |

## 版本与校验

- 当前版本：`v1.0.1-cn.1`（对应上游 V1.0.1）
- 发行附件的 SHA-256 见 Release 页面的 `SHA256.txt`；包内完整性由 `Install.bat` 自动校验。
