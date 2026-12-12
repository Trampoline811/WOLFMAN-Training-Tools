## 玩家使用手册

出自竞技玩家之手，为竞技玩家而造。

![拳皇15实际对局画面，叠加同步运行的帧数表](images/4454ba293f4837d3f75c808ddd0fd92b4eda6dda556578654f09502c04f839eb.jpg)

拳皇15（KOF XV）实时对局画面，叠加同步运行的帧数表（Frame Meter）。内部测试版实录。

V1.0.1-dev8

拳皇15 2.52

仅限离线

Windows x64 / Steam | 英文原版手册 | 2026 年 12 月

中文版手册由玩家 王瘾少年 / Tram 校对

内部测试版 • 非官方工具 • 请勿传播测试包

## WOLFMAN / TRAINING TOOLS

## 01 / 从这里开始

## 格斗训练手册

一份覆盖安装、日常实验室演练与进阶训练分析的实用参考。

选择你的路线

03 安装与首次启动

04 快捷键与 F2 菜单导航

05 帧数表：读懂一次交锋

06 完整颜色图例

07 帧数优势

08 间隙检测与帧数陷阱

09 倒地与移动

10 判定框查看器：控制

11 全部 14 种碰撞框类型

12 安全跳分析器

13 压起身分析器

14 即时存档 / 读取状态

15 木桩录制回放

16 连段库与个人套路

17 自定义界面

18 诊断与故障排除

19 卸载、限制与致谢

## 必读事项

所有测量结果都是观测样本（observed samples），不是经认证的模拟逐帧数据。本测试版仅用于离线训练模式（Training Mode）。请把实验结果当作待验证的证据，而不是对局练习的替代品。

## 02 / 快速上手

# 安装内部测试版

使用原始完整玩家版 ZIP 压缩包；不需要源代码或开发工具。

## 系统要求

Steam 版拳皇15 v2.52、Windows 64 位系统，以及 Microsoft Visual C++ 2015–2022 x64 运行库。UE4SS 3.0.1 已随包附带。安装程序会拒绝不受支持的游戏版本。

01 关闭拳皇15——彻底退出游戏。保留原始 ZIP 和你已有的 mod 备份。

02 解压完整的 ZIP——使用「全部解压缩」；保持游戏文件、安装程序、许可证和 SHA256SUMS.txt 在同一目录。

03 运行 Install.bat——双击安装程序。它会校验包哈希、检查游戏版本，并自动定位 Steam。

04 按提示选择游戏目录——Steam > 库 > 拳皇15 > 管理 > 浏览本地文件。提供游戏根目录，或其 KOFXV\Binaries\Win64 目录。

05 确认 UE4SS 提示——如果已存在不兼容的加载器，安装程序会先询问再替换。被替换的现有文件会先备份。

06 启动并激活——进入离线训练模式，选择角色并等待对局开始。按 F1 启动帧数表；按 F2 打开菜单。

安装程序的预期提示信息

WOLFMAN Training Tools V1.0.1-dev8 installed and verified.（已安装并校验通过。）如果校验失败，停下并重新解压完整安装包。不要绕过版本检查。

## 保留你的原始文件

替换备份位置：Win64\WOLFMAN_Backups\<日期>。在你成功卸载或还原原始文件之前，请保留此文件夹。

缺少运行库？可下载 Microsoft Visual C++ x64 运行库。

## 03 / 操作控制

## 控制中心

F1 启动实时帧数表。F2 显示所有训练工具。

![实际的 F2 菜单界面](images/40424ec918a49c9348c9fd0c0aab2c73ff8eba8e747e9e1f1141518f86c3f983.jpg)

实际的 F2 界面：左侧导航分为分析、训练、连段库和支持四区。

| 操作                            | 按键    |
| ------------------------------- | ------- |
| 启动 / 显示 / 隐藏帧数表        | F1      |
| 打开 / 关闭菜单                 | F2      |
| 重置帧数表                      | F3      |
| 启动诊断追踪 / 导出 CSV         | F4 / F5 |
| 快速存档 / 快速读档（默认）     | F6 / F7 |
| 上一个 / 下一个存档槽位（默认） | F8 / F9 |

游戏窗口必须被鼠标点击选中、处于激活状态（即桌面应用最上层），且离线检测必须处于通过状态。可以用鼠标滚轮滚动菜单，拖动菜单标题栏移动位置，拖动右下角调整大小。双击滑块可恢复默认值。

## 04 / 帧数分析

## 读懂每一帧

两行同步的进度条，展示一次交锋中双方玩家的实时行动进度。

![真实挥空示例的帧数表读数](images/b2a3f0466aa06be44cc31520a0888291ba3ace83823677b36322fbf3d2e64419.jpg)

真实挥空（whiff）示例：吉斯（Geese），启动帧 7F / 总帧数 34F；未显示接触帧差。

![原版帧数表细节](images/7af5238ba4b6a0f9b3f021eacbdd14f102c575a59f79b51f8c3bd5b04366c387.jpg)

原版帧数表细节。数字标签表示连续的同色区段。

| 读数                  | 解读方式                                                                   |
| --------------------- | -------------------------------------------------------------------------- |
| 启动帧（Startup）     | 按键后到攻击判定生效前的时间。工具报出的启动帧包含第一个持续帧（判定帧）。 |
| 持续帧（Active）      | 攻击判定存在、能够命中的时间段。                                           |
| 恢复帧（Recovery）    | 攻击方恢复行动之前的时间。                                                 |
| 总帧数（Total）       | 工具报出的招式总时长。                                                     |
| 帧数优势（Advantage） | 双方观测到的恢复行动时间之差。                                             |

### 实验室演练

按 F3 重置，站在攻击范围之外，出一个普通技（Normal），然后查看各帧格和总计数据。开启帧数悬提示（Frame tooltips）后，把鼠标悬停在单个样本上即可查看。自动冻结（Auto Freeze）可以在不暂停游戏的情况下定格交锋。

## 颜色说明

色块精确对应 dev8 版帧数表实现中的颜色。色值（Hex）提取自原版 PDF 矢量数据。

### 核心战斗状态

| 色块                                                                                                                         | 状态     | 色值        | 说明                                          |
| ---------------------------------------------------------------------------------------------------------------------------- | -------- | ----------- | --------------------------------------------- |
| <span style="display:inline-block;width:14px;height:14px;background:#03B393;border-radius:3px;vertical-align:middle"></span> | 启动帧   | `#03B393` | 攻击前摇准备阶段。                            |
| <span style="display:inline-block;width:14px;height:14px;background:#CF2D6E;border-radius:3px;vertical-align:middle"></span> | 持续帧   | `#CF2D6E` | 攻击可以命中。                                |
| <span style="display:inline-block;width:14px;height:14px;background:#0772BC;border-radius:3px;vertical-align:middle"></span> | 恢复帧   | `#0772BC` | 攻击方恢复自由行动。                          |
| <span style="display:inline-block;width:14px;height:14px;background:#4FF8F8;border-radius:3px;vertical-align:middle"></span> | 卡帧候选 | `#4FF8F8` | 观测到的停止标记；可能是命中停顿（hitstop）。 |
| <span style="display:inline-block;width:14px;height:14px;background:#FBFB3F;border-radius:3px;vertical-align:middle"></span> | 命中硬直 | `#FBFB3F` | 防守方处于被命中反应中。                      |
| <span style="display:inline-block;width:14px;height:14px;background:#EFAA2F;border-radius:3px;vertical-align:middle"></span> | 防御硬直 | `#EFAA2F` | 防守方被锁定在防御反应中。                    |
| <span style="display:inline-block;width:14px;height:14px;background:#3B4B5B;border-radius:3px;vertical-align:middle"></span> | 自由间隙 | `#3B4B5B` | 攻击之间观测到的自由帧。                      |
| <span style="display:inline-block;width:14px;height:14px;background:#13314B;border-radius:3px;vertical-align:middle"></span> | 中立状态 | `#13314B` | 没有可分类的动作或反应。                      |

### 移动、投技与其他状态

| 色块                                                                                                                         | 状态       | 色值        | 说明                   |
| ---------------------------------------------------------------------------------------------------------------------------- | ---------- | ----------- | ---------------------- |
| <span style="display:inline-block;width:14px;height:14px;background:#64C3F4;border-radius:3px;vertical-align:middle"></span> | 起跳前摇   | `#64C3F4` | 起跳准备。             |
| <span style="display:inline-block;width:14px;height:14px;background:#7C54DB;border-radius:3px;vertical-align:middle"></span> | 滞空       | `#7C54DB` | 空中移动。             |
| <span style="display:inline-block;width:14px;height:14px;background:#BD824B;border-radius:3px;vertical-align:middle"></span> | 落地       | `#BD824B` | 落地阶段。             |
| <span style="display:inline-block;width:14px;height:14px;background:#7C9A7C;border-radius:3px;vertical-align:middle"></span> | 防御就绪   | `#7C9A7C` | 观测到的防御就绪状态。 |
| <span style="display:inline-block;width:14px;height:14px;background:#904BAF;border-radius:3px;vertical-align:middle"></span> | 投技序列   | `#904BAF` | 投技动作。             |
| <span style="display:inline-block;width:14px;height:14px;background:#B87CD1;border-radius:3px;vertical-align:middle"></span> | 被捕捉     | `#B87CD1` | 防守方被捕捉的状态。   |
| <span style="display:inline-block;width:14px;height:14px;background:#7C5E36;border-radius:3px;vertical-align:middle"></span> | 倒地       | `#7C5E36` | 倒地与起身过程。       |
| <span style="display:inline-block;width:14px;height:14px;background:#1D9ABD;border-radius:3px;vertical-align:middle"></span> | 受身       | `#1D9ABD` | 恢复 / 受身状态。      |
| <span style="display:inline-block;width:14px;height:14px;background:#696E82;border-radius:3px;vertical-align:middle"></span> | 未分类攻击 | `#696E82` | 未被分类的攻击阶段。   |
| <span style="display:inline-block;width:14px;height:14px;background:#646464;border-radius:3px;vertical-align:middle"></span> | 未知       | `#646464` | 分类信息不足。         |

## 圆点标记

暂时为实验性功能，数据还未经测试，仅供参考。

白色 = 打击技能无敌，如升龙等有无敌的招式前摇中常见。

紫色 = 投技保护，拳皇15中双方在某些固定状态下会触发10帧的投技保护，最常见有防御硬直结束和跳跃落地，其他情况后续补充。

二者需要在 Advanced（高级）菜单中开启，并用真实攻击验证。

## 帧数优势

看清接触之后谁先恢复行动权。

![负帧示例图](images/ca9319b80ebd8da9265671558528cca26b90e5ed14159313b28b2475ba70548d.jpg)

负帧：P1 -15F；P2 +15F。

![正帧示例图](images/30e58081c4a4669f1d079d3bb2a19c339924801ba49fb32acf0c5ac4578944f7.jpg)

正帧：P1 +2F；P2 -2F。

![实际的 -15F 帧数表读数](images/b0fe97e73908eb9b79217d60e59bc943baf157bd040b16b0c78e5c00fdea42a8.jpg)

实际的 -15F 帧数表读数。

![实际的 +2F 帧数表读数](images/4191e9bca839f782fe8ef5ea6315b512cbd0bc68c442fc570991311704ef4c8a.jpg)

实际的 +2F 帧数表读数。

### 负帧 / -F

防守方可以先行动。一个招式能否被确反（Punish），取决于对手是否有合适的招式能及时够到——要结合距离和当时的局面判断。

### 正帧 / +F

攻击方可以先行动。例如 +2F 表示观测到两帧的先手优势；下一招能不能接上，仍然取决于启动帧和距离。

### 平帧与挥空

0F 表示在本次测量的交锋中双方同时恢复行动。纯挥空不会有接触帧差；冲刺也不等于 0 帧。

### 在训练模式中试一试

把木桩（Dummy）设为全防御（Guard All）。对比一个负帧招式和一个正帧招式。把工具读数与拳皇15 原生 FRAME HUD 相互印证。帧数表用红色表示负帧、蓝色表示正帧；可选的 HUD 叠加显示用橙色表示负帧、蓝色表示正帧。

## 05 / 压制

# 间隙检测与帧数陷阱

利用被防招式之间的空隙来评估压制。

![被防压制连段中的间隙高亮](images/ddb771571a65fb5b19df35f45d649c5a7c236442de5bf1aec03b1b5cf6eb0d1e.jpg)

演示 V3 截图：被防压制连段中高亮标出的观测间隙。

## 间隙的含义

间隙（Gap）指观测到的、防守方脱离防御硬直（Blockstun）到下一击命中之间的时间窗。0F 间隙意味着没有观测到空隙；在本次记录测试中，测试版未显示 0F 指示器。

示意图 / 非游戏实际数据

![示意时间轴：防御反应、自由间隙与行动机会](images/1797059958823.png)

橙色 = 防御反应；灰蓝色段 = 可行动的机会窗口。此示例只说明间隙的概念，不构成对帧数陷阱（Frame Trap）成立的保证。

01 测试被防连段——开启全防御，以一致的间距执行同样两下攻击。

02 测试应对——录制一个快速的防御抢招，并在空隙处回放。帧数陷阱会用下一击抓住这次抢招尝试。

03 确认结果——尝试其他启动速度、无敌逆转技（Reversal）、翻滚闪避和间距。间隙本身不足以证明帧数陷阱成立。

### 测试版限制

间隙为实验功能。本指南不承诺专门的帧数陷阱判读或可见的 0F 标记；请在游戏中确认实际的打康（Counter Hit）结果。

# 倒地与跳跃

构建可复现的起身局面，并比较移动时机。

![倒地后的倒地优势读数](images/05e4311f60cb0dcdd21106c3b1beddee245672507f2fa868e6b01b9fa8a21cc8.jpg)

演示 V3 截图：倒地（Knockdown）后的倒地优势读数。

**倒地优势（Knockdown Advantage）**：把攻击方恢复行动的时间，与对手观测到的起身就绪时间相比较。用扫腿（Sweep）或其他倒地招式，等对手起身，然后读取 KD Advantage。在受身、版边变化和不同倒地方式之后要重新验证。

![移动分析器显示 Pre / Air / Land / Total](images/ee170782e43e1e4ab85d4c641cdbcca449f9684492068bdfa893fa9fe778a6e5.jpg)

演示 V3 截图：移动分析器显示 Pre（前摇）/ Air（滞空）/ Land（落地）/ Total（总计）。

F2 > Advanced > Jump Data：开启显示，并按需选择玩家。分别测试小跳（Hop）、中跳（Hyper Hop）、大跳（Jump）和超级跳（Super Jump）。Pre 是起跳前摇，Air 是滞空时间，Land 是落地恢复，Total 是观测到的总时长。

### 实际应用

比较各跳的时长，然后利用倒地优势设计安全跳（Safe Jump）或偷帧（Meaty）时机。在相同起身条件下重复验证；数字仍是观测值。

## 06 / 可视化

# 判定框查看器

看到动画背后的碰撞几何。

![实际的判定框查看器设置界面](images/fad82889c44137e975a61d5e3597d6d8693e75add91cd2b564143b6bb8254f78.jpg)

实际的判定框查看器（Hitbox Viewer）设置：独立开关与色块。其余分组请向下滚动。

![红色攻击判定框演示](images/44377f21b27e803f53ae201874c0de14c5ae749a55408ba5305f91f4148d2931.jpg)

演示 V3 截图：红色攻击判定框标示出持续帧攻击区域。

01 **选择玩家**——F2 > Hitbox Viewer。开启玩家 1 和 / 或玩家 2。两个都开启可以研究攻防交互。

02 **选择框类型**——先开攻击判定框（Attack box）、受击判定框（Hurtbox）和推挤框（Pushbox）；需要专项测试时再开投技判定框（Throw box）或飞行道具（Projectile）。

03 **调整并保存**——设置不透明度和描边粗细以获得清晰显示。点击 Save hitbox preferences 保存。用 Reset hitbox defaults 恢复预设。

## 全部碰撞框类型

四组共 14 个开关。每种类型都可以单独设置显示颜色。

| 框类型                         | 用途                                   |
| ------------------------------ | -------------------------------------- |
| 攻击判定框（Attack box）       | 攻击能够命中的区域。                   |
| 投技判定框（Throw box）        | 投技交互区域。                         |
| 飞行道具（Projectile）         | 飞行道具交互区域。                     |
| 倒地追击（Ground follow-up）   | 受支持的倒地追击判定区域。             |
| 防御判定框（Guard box）        | 与防御相关的碰撞区域。                 |
| 无敌（Invulnerability）        | 与无敌相关的几何范围；不保证真正免疫。 |
| 弹反（Parry）                  | 弹反相关区域。                         |
| 对投弹反（Throw parry）        | 对投弹反相关区域。                     |
| 防御触发（Guard trigger）      | 防御触发交互区域。                     |
| 推挤框（Pushbox）              | 身体碰撞 / 间距控制区域。              |
| 受击判定框（Hurtbox）          | 攻击可以接触到的受击区域。             |
| 被投判定框（Throw hurtbox）    | 与被投相关的区域。                     |
| 道具反射（Projectile reflect） | 反射交互区域。                         |
| 道具消除（Projectile negate）  | 消除交互区域。                         |

### 推荐的实验室视图

开启双方玩家；先只显示攻击判定框、受击判定框和推挤框。在最大距离上测试一个招式。需要研究相应交互时，再添加道具或投技判定框。

受击判定框、推挤框等其余框类型在安装包文档中有说明。提供的影像中没有这些类型的清晰独立对局截图，此处列表描述它们的用途，而不是虚构视觉证明。

## 07 / 分析器

# 安全跳分析器

测试你的跳入攻击能否及时落地，防住对手的起身逆转技。

![测试逆转技后的 SAFE JUMP 结论](images/0dce61cc6a881c3f46f50e680c7f09b9c862411375a03b90a0645b5edf0c6c60.jpg)

测试逆转技之后的 SAFE JUMP（安全跳）结论。

![UNSAFE JUMP 结论示例](images/eea94aec2cb5af8265664fbdf21a73ad9315e094f27fddcb953bc888174da5cd.jpg)

UNSAFE JUMP（不安全跳）：逆转技抓住了跳入方。

01 启用分析器——F2 > Safe Jump，或 F2 > Advanced > Safe Jump Analyzer。保持帧数表可见，并选择相关玩家。

02 设置倒地——选择一个可复现的倒地招式和跳入攻击。录制木桩或配置木桩在起身时执行逆转技。

03 执行并防御——使出跳入攻击，落地后尝试防住逆转技。读取帧数表上方的结论面板。

04 重复对局测试——改变逆转技速度、角色、位置和起身行为。把成功的套路记录到安全跳库或个人套路中。

SAFE JUMP - XF

绿色结论表示测试中防住了逆转技，并在可获取时给出观测到的逆转技启动帧。它不担保对所有逆转技都安全。

UNSAFE JUMP

红色结论表示观测到逆转技击中了跳入方。调整起跳时机后重测。没有显示结论不代表安全。

分析器只识别受支持的跳跃 / 攻击状态；未完成、未接触或结果不明确的尝试可能不产生最终显示结果。

07 / 分析器

## 压起身分析器

把出招时机对准对手观测到的首个起身可行动瞬间。

![PERFECT MEATY 绿色结论](images/9537eaaaf52918250e0fd1b090e8b6364d3011f4ab7322b1971f2affaac31ef9.jpg)

PERFECT MEATY（完美压起身）：原版叠加层中的绿色结果。

![EARLY -7F 红色结论](images/befccc7d48378a3ad2a7609c071875ce76e9b0abbbf6d16ee77da5e9227823f0.jpg)

EARLY -7F（早了 7 帧）：记录尝试中的红色结果。

01 启用 Meaty——F2 > Meaty 或 Advanced > Meaty Analyzer。选择相关玩家；想要干净的读数可以关掉安全跳功能。

02 创建一致的倒地——每次尝试都使用同样的倒地招式、距离和起身行为。

03 把握后续攻击时机——在对手起身期间出招。读取结果并调整下一次尝试的延迟。

04 保存套路——记录角色、指令、位置、结果，以及该时机成立的具体条件。

| 结论                        | 解读                                   |
| --------------------------- | -------------------------------------- |
| PERFECT MEATY（完美压起身） | 接触时机与观测到的起身时机吻合。       |
| EARLY - XF（早 X 帧）       | 攻击相对起身结束得太早。延后后续攻击。 |
| LATE - XF（晚 X 帧）        | 接触相对起身发生得太晚。更早出招。     |

### 没有结论？

挥空、未完成的连段或未识别状态可能不产生可见结论。从一次新的倒地重新开始。结论基于观测样本，而不是经认证的模拟逐帧数据。

## 08 / 训练

# 即时存档 / 读取状态

无需每次手动复位，即可重建受支持的训练局面。

![即时存档片段](images/aac58e34bc4e3296bb5b08cc90ac57c2d6abaf819c0bea4fe715d7e163d47ba2.jpg)

演示 V3 中的即时存档（Save State）片段。

![读取状态片段](images/0b6fc3bc569f52b60a2bea9ace1fb85d939ce0d4abdc8df607b3f43ac1f630ab.jpg)

演示 V3 中的读取状态（Load State）片段。

## 快速工作流

01 选择槽位——F2 > Save State。八个槽位任选其一。F8 和 F9 默认循环切换槽位。

02 保存当前状态——按 F6 或 Quick Save。留意保存确认提示。用槽位名称标记这个套路。

03 练习连段——尝试连段、确反、防御应对或起身套路。

04 恢复局面——按 F7 或 Quick Load。重复之前先核对恢复出的位置和相关状态。

| 控制     | 操作                                                                   |
| -------- | ---------------------------------------------------------------------- |
| 槽位控制 | 保存 / 覆盖、读取、删除、重命名（最长 31 字符）。                      |
| 全部清除 | 删除所有内存中的快照。                                                 |
| 快捷键   | 启用或重绑 Quick Save、Quick Load、上一个 / 下一个槽位；保存偏好设置。 |

### 仅限当前会话

八个快照仅保存在内存中，不写入磁盘。更换角色、场景或对局，或离开训练模式，都会使它们失效。音频与视觉效果不保证跟随回退。

## 木桩播放重置

从受支持的已保存录制位置继续回放，而不只是恢复角色站位。

![木桩播放重置演示](images/e42bf66acad5454621e826af1719152be8974286d66024886c7b544453106a8d.jpg)

演示 V3 截图：木桩录制回放重置的演示。

01 录制木桩——用拳皇15 的训练录制（Training Recording）功能录制一段固定输入序列。

02 开始回放——播放录制，让木桩开始执行序列。

03 回放中存档——在序列中容易辨认的位置使用快速存档。

04 让它继续——让录制继续执行，越过存档点。

05 读取并对比——快速读档。检查回放是否从存档点继续，而不是从头重放。

### dev8 版行为

木桩播放重置功能默认开启，可以在 Save State > Dummy Playback 中关闭。存档与读档时的录制身份必须一致。不要在存档和读档之间编辑或替换录制内容。

在提供的演示录像中，该功能与存档 / 读档合并展示。Save State 设置卡没有单独截图可用；上述工作流依据安装包 README 与更新日志编写。

## 09 / 连段库

## 建立你自己的训练笔记

沉淀可复现的实验室知识，并回顾过去的交锋。

演示 V3 截图：带指令记法和可视化指令图标的连段库。

| 页面                                 | 用途                                                                                             |
| ------------------------------------ | ------------------------------------------------------------------------------------------------ |
| Safe Jump / Meaty（安全跳 / 压起身） | 按角色筛选内置套路；创建、编辑或删除自己的条目；复制或粘贴记法。                                 |
| Combo Library（连段库）              | 浏览内置社区连段，或在训练笔记（Notebook）中记录自己的连段。                                     |
| Community Library（社区连段库）      | 按安全跳、压起身或连段筛选。查看条件、结果、状态和来源；Use in notebook 会把条目复制进训练笔记。 |
| Personal Setups（个人套路）          | 记录类别、角色、对手、记法、位置、帧数优势、结果和备注。保存 / 更新 / 编辑 / 删除。              |
| Exchange History（交锋记录）         | 回顾本会话最近 12 条归档交锋；最新为 0。按 F3 重置当前记录。                                     |

### 训练笔记条目示例

类别：安全跳 • 角色：你的角色 • 对手：待测对局相性（Matchup） • 位置：版边 • 指令：经测试的确切输入序列 • 结果：防住了起身逆转技 • 备注：测试过的逆转技、时机、间距。绝不要把未测试的套路标成已验证。

## 10 / 界面自定义

## 调成你顺手的样式

黑金主题界面可以调整，不需要改动 mod 文件。

![实际的帧数表外观滑块](images/dd24e8839a0ed77fbad17db8806b712d63f7ddd8ad7c7dd13364959cdd1d7dd5.jpg)

演示 V3 截图：实际的帧数表外观滑块。

| 区域         | 选项                                                                                                                   |
| ------------ | ---------------------------------------------------------------------------------------------------------------------- |
| 帧数表       | 显示帧数表、自动冻结、帧数悬提示；文字大小、条形高度、帧数表宽度、垂直位置、背景不透明度；重置外观。                   |
| HUD 帧数优势 | 开关两个 HUD 数值；调整 P1/P2 的 X、Y 与文字大小；适配 16:9 游戏画面；重置 HUD 外观。                                  |
| 结论面板     | 调整安全跳 / 压起身文字大小与水平 / 垂直位置。                                                                         |
| 判定框查看器 | 按玩家控制可见性、按类型设置颜色、不透明度（默认 0.20）、描边粗细（默认 1.0）。                                        |
| 设置         | English / Français / Darija (Latin)（英语 / 法语 / 达里贾语）；自动或手动菜单缩放；重置菜单位置和大小；保存全部偏好。 |

### 保存偏好设置

使用 Save preferences / Save all preferences。菜单位置、大小、缩放和语言也会在菜单关闭时自动保存。双击滑块可恢复默认。

## 11 / 支持

## 故障排除与取证

从安全、可逆的检查开始。不要绕过离线检测（offline gate）。

| 症状               | 检查要点                                                                                                      |
| ------------------ | ------------------------------------------------------------------------------------------------------------- |
| F1 / F2 无响应     | 进入离线训练并开始对局。让拳皇15 获得焦点。先按 F1 再按 F2。必要时用窗口化或无边框模式。                      |
| 安装程序拒绝       | 检查是否完整解压、SHA-256、拳皇15 v2.52 Steam 版本以及 Visual C++ x64 运行库。关闭游戏。                      |
| 叠加层消失         | 焦点丢失或训练检测关闭时，叠加层会自动隐藏。避免线上匹配；重启离线训练。                                      |
| 结果错误 / 无结论  | 按 F3 重置，复现单个动作，与原生 HUD 对比，并报告确切的角色、招式和条件。                                     |
| 即时存档失败       | 在同一场对局中使用兼容槽位；避免场景切换。检查是否因内存上限或录制变更导致状态失效。                          |
| OBS 里看不到叠加层 | 在专用游戏画面上使用 Display Capture（显示采集）并隐藏光标；实测中 Game Capture（游戏采集）没有显示该叠加层。 |
| 退出时崩溃         | 曾报告过一例未复现的退出崩溃。保存日志、游戏 / 版本信息和复现步骤。                                           |

## 收集一份有效的反馈报告

按 F4 启动追踪（最多 600 个样本），按 F5 导出 native_adv_trace.csv 和 native_adv_context.txt。Settings > Evidence Collector（证据收集器）可以导出或关闭自动收集。Save State > Diagnostics 可以写诊断报告；日常练习时不要跑压力测试。

### 数据文件夹

Win64\Mods\WOLFMANTrainingTools\Data\

包含设置、训练笔记、training_state.txt 和 Diagnostics（诊断）。重装前备份训练笔记。磁盘占用变大时清理旧的诊断报告。

如果任何工具出现在离线训练模式之外，立即退出并上报这种意外的检测行为。

## 12 / 发布说明

## 卸载、限制与致谢

让测试版保持安全、兼容与署名清晰。

### 卸载或还原

关闭拳皇15，从原始玩家包运行 Uninstall.bat。它会移除 WOLFMAN mod，并在当初由安装程序安装 / 替换过加载器时还原先前的加载器。用户设置和个人套路保留在 Win64\WOLFMAN_UserData_<日期> 中。请保留安装程序的备份。

### 内部测试版限制

仅支持拳皇15 2.52 Steam 版；需要 UE4SS 3.0.1。仅限离线训练模式，绝不用于排位赛、休闲赛、线上训练或匹配。观测样本和实验性指标可能不准确。即时存档快照仅限当前会话；画面 / 音频回退未经验证。保留快照上限默认 32 个，可能需要重启才能生效。内置的 UE4SS 热重载已禁用；请保持禁用。不支持手柄操作菜单。干净安装已在作者电脑上成功，最终跨机验证仍在进行。

### 致谢与许可证

WOLFMAN Training Tools © 2026 WOLFMAN（Mohamed Oubah），MIT 许可证。基于 KOF XV Hitbox Viewer © 2024 473671866（MIT）。使用 UE4SS、Dear ImGui、PolyHook 2.0、Font Awesome Free、IconFontCppHeaders 与阿里巴巴普惠体（Alibaba PuHuiTi）。详见发布包中的 LICENSE.txt、THIRD_PARTY_NOTICES.txt 与 licenses 目录。

THE KING OF FIGHTERS 及相关名称 / 素材归 SNK CORPORATION 所有。本非官方工具与 SNK 无隶属、认可或赞助关系。

### 支持项目

支持是自愿的；计划中的社区发布版免费。ko-fi.com/wolfmantrainingtools。内部测试版仅供私下测试。请勿传播。

## 文档依据

玩家包 README.md、docs/FEATURE_INVENTORY.md、docs/CHANGELOG.md、docs/RELEASE_INFO.md、安装脚本与第三方声明；dev8 备份 FrameMeter 源码；提供的对局录像与演示 V3 截图。旧的清单细节已与 dev8 变更对齐。本指南未进行独立的 Windows 运行时测试。
