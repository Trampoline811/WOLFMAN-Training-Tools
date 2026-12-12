# 《拳皇15》WOLFMAN 训练工具手册——中英文翻译对照表

> 来源说明：术语译法以用户参考表（translate.md）为准；「补充」行为本次通读正文后新增。
> 使用规则：术语在译文首次出现时标注英文原词（如「帧数表（Frame Meter）」），之后只用中文。
> 数字指令（236P、5A、2MK、j.HP）、按键名（F1–F9）、文件名、代码路径保留英文原样。

## 一、基础帧数与硬直（Frames & Stun）

| 英文 | 中文 | 备注 |
|------|------|------|
| Frame | 帧 | 格斗游戏最小时间单位（60 帧 = 1 秒） |
| Startup | 启动帧 | 拳皇15 采用广义口径（含第一个持续帧）；用户表详细注释 |
| Active | 持续帧 / 判定帧 | 攻击判定存在的时间段 |
| Recovery | 恢复帧 | 招式判定结束后的后摇时间 |
| Total | 总帧数 | 启动+持续+恢复 |
| Hitstun | 命中硬直 | 被命中后无法行动的时间 |
| Blockstun | 防御硬直 | 防住后无法行动的时间 |
| Hitstop / Freeze | 命中停顿 / 卡帧 | 击中瞬间的定格 |
| Frame Advantage | 帧数优势 / 帧差 | 双方恢复行动权的先后差值 |
| Plus / Minus (+F / -F) | 正帧 / 负帧 | 优势 / 劣势 |
| 0F (Zero Result) | 平帧 | 双方同时恢复行动 |
| Startup speed | 启动速度 | 补充 |
| Stun | 眩晕值 | 补充；DAMAGE/STUN 读数中的气绝槽 |

## 二、判定与碰撞（Hitboxes & Collisions）

| 英文 | 中文 | 备注 |
|------|------|------|
| Hitbox / Attack box | 攻击判定框 | 两词同义，译文统一「攻击判定框」 |
| Hurtbox | 受击判定框 | |
| Pushbox | 推挤框 / 碰撞框 | |
| Throw box | 投技判定框 | |
| Throw hurtbox | 被投判定框 | 补充 |
| Guard box | 防御判定框 | 补充 |
| Projectile | 飞行道具 | |
| Invulnerability / Invincibility | 无敌 | |
| Strike Invincibility | 打击无敌 | |
| Throw Invincibility | 投技无敌 | |
| Collision box | 碰撞框 | 补充；泛称 |
| Ground follow-up | 倒地追击 | 补充 |
| Parry | 弹反 | 补充 |
| Throw parry | 对投弹反 | 补充 |
| Guard trigger | 防御触发 | 补充 |
| Projectile reflect | 道具反射 | 补充 |
| Projectile negate | 道具消除 | 补充 |
| Throw-avoidance | 对投规避 | 补充；DOTS 实验功能说明 |

## 三、攻防与高级技巧（Offense, Defense & Tech）

| 英文 | 中文 | 备注 |
|------|------|------|
| Meaty | 压起身 / 偷帧 | 时机语境译「偷帧时机」 |
| Meaty Analyzer | 压起身分析器 | 用户表 |
| Safe Jump | 安全跳 | |
| Safe Jump Analyzer | 安全跳分析器 | |
| Gap | 间隙 / 破绽 | |
| Gap Detection | 间隙检测 | |
| Free gap | 自由间隙 | 补充；帧数表色块状态 |
| Frame Trap | 帧数陷阱 | |
| Punish | 确反 / 惩罚 | |
| Whiff | 挥空 | |
| Whiff Punish | 挥空惩罚 / 打空确反 | |
| Counter Hit | 反击命中 / 打康 | |
| Reversal | 逆转技 / 起身凹 | |
| Wake-up reversal | 起身逆转技 | 补充 |
| Oki / Okizeme | 压起身 / 起攻 | |
| Wake-up | 起身 | |
| Knockdown | 倒地 | |
| Knockdown Advantage (KD Advantage) | 倒地优势 | 补充 |
| Cross-up | 跨侧 / 逆向 | |
| Fuzzy Guard | 模糊防御 | |
| Option Select (OS) | 复合选项 / 复合输入 | 短缩语 OS 保留 |
| Shimmy | 前后步骗投 | |
| Hit Confirm | 命中确认 | |
| Cancel | 取消 | |
| Link | 目押 / 连段衔接 | |
| Tech / Ukemi | 受身 / 倒地受身 | |
| Quick Rise | 快速起身 | |
| Guard All | 全防御 | 补充；木桩设置项 |
| Normal | 普通技 | 补充；「出一个普通技」 |
| Sweep | 扫腿 | 补充 |
| Roll | 翻滚闪避 | 补充；拳皇15 紧急回避 |
| Hop | 小跳 | 补充；KOF 跳类四档 |
| Hyper Hop | 中跳 | 补充 |
| Jump | 大跳 | 补充 |
| Super Jump | 超级跳 | 补充 |
| Spacing | 间距控制 | 补充 |
| Neutral | 中立状态 | 语境决策：色块状态名译「中立状态」；"returning to neutral" 译「恢复自由行动」；不硬套「立回」 |
| Pre-jump | 起跳前摇 | 补充 |
| Airborne | 滞空 | 补充 |
| Landing | 落地 | 补充 |
| Guard ready | 防御就绪 | 补充 |
| Throw sequence | 投技序列 | 补充 |
| Captured | 被捕捉 | 补充 |
| Unclassified attack | 未分类攻击 | 补充 |
| Unknown | 未知 | 补充 |
| Matchup | 对局相性 | 补充 |
| Combo | 连段 | 补充 |

## 四、工具界面与系统专属（UI & Tool）

| 英文 | 中文 | 备注 |
|------|------|------|
| Frame Meter | 帧数表 | 用户表 |
| Overlay | 叠加层 / 悬浮 UI | |
| Save State / Load State | 即时存档 / 读取状态 | |
| Slot | 存档槽位 | |
| Diagnostic Trace | 诊断追踪 | |
| Arm diagnostics trace | 启动诊断追踪 | 补充；F4 布防、F5 导出 |
| Evidence Collector | 证据收集器 | 补充 |
| Dummy | 木桩 | 用户偏好：全文统一译「木桩」，不译「假人」 |
| Dummy Recording Playback | 木桩录制回放 | 补充 |
| Dummy Playback restore | 木桩播放重置 | 用户表；正文语义是"从存档点恢复回放" |
| HUD | HUD（屏幕叠加显示） | 保留 |
| Verdict | 结论 / 判读 | 补充；注意与「判定框」区分 |
| Verdict panel | 结论面板 | |
| Notebook | 训练笔记 | 补充 |
| Personal Setups | 个人套路 | 补充 |
| Combo Library | 连段库 | 补充 |
| Community Library | 社区连段库 | 补充 |
| Exchange | 交锋 | 补充；一次攻防交互 |
| Exchange History | 交锋记录 | |
| Auto Freeze | 自动冻结 | 补充 |
| Frame tooltips | 帧数悬提示 | 补充 |
| Hotkeys | 快捷键 | 补充 |
| Save preferences | 保存偏好设置 | 补充 |
| offline gate | 离线检测 | 补充；工具仅限离线训练模式的校验机制 |
| Private Beta | 内部测试版 | 补充 |
| Showcase | 演示 | 补充；「演示 V3 截图」 |
| Lab / Lab drill | 实验室演练 | 补充；格斗圈「进实验室」 |
| Freeze candidate | 卡帧候选 | 补充；帧数表色块状态 |
| observed samples | 观测样本 | 补充；全篇核心概念，与「经认证的模拟逐帧数据」相对 |

## 五、游戏内系统与固定译名

| 英文 | 中文 | 备注 |
|------|------|------|
| KOF XV / The King of Fighters XV | 拳皇15 | 首次括注，后文纯中文 |
| Shatter Strike | 粉碎打击 | 用户表 |
| Max Mode | 极限模式 | 用户表 |
| Geese | 吉斯 | 角色，官方中文 |
| Training Mode | 训练模式 | |
| Ranked / Casual / Online Training | 排位赛 / 休闲赛 / 线上训练 | |
| Corner / Midscreen | 版边 / 版中 | 补充 |
| bar | 条气 | 补充；0.5 bar→0.5 条气 |
| SNK CORPORATION | SNK CORPORATION | 公司名保留 |

## 六、保留英文原样的内容

数字指令与按键：236P、623K、5A、2MK、j.HP、F1–F9、CD 键。
技术名词：Install.bat、Uninstall.bat、ZIP、SHA256SUMS.txt、UE4SS、Dear ImGui、PolyHook 2.0、Font Awesome Free、IconFontCppHeaders、Alibaba PuHuiTi（阿里巴巴普惠体）、MIT、ko-fi.com、OBS、Game Capture / Display Capture、CSV、TXT、MD、README。
文件与路径：Win64\WOLFMAN_Backups\<date>、Win64\Mods\WOLFMANTrainingTools\Data\、native_adv_trace.csv、native_adv_context.txt、training_state.txt、docs/FEATURE_INVENTORY.md 等。
语言名：English / Français / Darija (Latin)（法语、达里贾语）。

## 七、UI 汉化译名补充（v1.0.1-cn.1）

Mod 界面文案的二进制汉化以本表与 menu-reference.md 为译名基准；全部界面译文的机器可读底稿在仓库 `tools/decisions.tsv`（槽位地址、英文原文、中文译文），修改译文应先改该表再重新执行补丁脚本。

| 英文 | 中文 | 备注 |
|------|------|------|
| Safe Jump Analyzer and Library | 安全跳分析器与套路库 | 「套路库」为本版新增译法，指分析器附带的套路收藏 |
| Meaty Analyzer and Library | 压起身分析器与套路库 | 同上 |
| Advanced Meter Indicators | 高级帧数指标 | 高级页副标题 |
| Settings and Languages | 设置与语言 | 设置页副标题 |
| About and Credits | 关于与致谢 | 关于页副标题 |
| Save State / Load State | 即时存档 / 读取状态 | 存档页副标题 |
| 中文 | 语言下拉首项 | 顶替原「Darija (Latin)」槽位 |

## 八、界面全面汉化译名补充（v1.0.1-cn.1 第二批）

第二批覆盖 F1 实时帧数框与 F2 各页面的 lea 直接引用文案，底稿在 `tools/lea_translations.py`（原文 → 中文），与 decisions.tsv 一并通过补丁脚本生效。

### 8.1 帧数表状态名（F1 悬停提示与图例）

| 英文 | 中文 | 备注 |
|------|------|------|
| Startup / Active / Recovery | 启动 / 持续 / 恢复 | 术语表既有译名的单词形 |
| Hitstun / Blockstun | 受击硬直 / 防御硬直 | |
| Stop / freeze candidate | 停顿 / 卡帧候选 | FreezeCandidate（卡帧候选）为同一状态的键名形 |
| Free gap / Gap | 自由间隙 / 间隙 | |
| Neutral | 中立 | 色块状态语境 |
| Pre-jump / Airborne / Landing | 起跳前摇 / 滞空 / 落地 | |
| Guard ready / Throw sequence / Captured | 防御就绪 / 投技序列 / 被捕捉 | |
| Knockdown / Ukemi | 倒地 / 受身 | |
| Unclassified attack / Unknown | 未分类攻击 / 未知 | |

### 8.2 帧数框汇总行与徽章

| 英文 | 中文 | 备注 |
|------|------|------|
| Startup X / Total Y / Advantage ±Z | 启动 X / 总计 Y / 优势 ±Z | 汇总行格式串 |
| KD Advantage / Air Hit Advantage / Air Total | 倒地优势 / 空中命中优势 / 空中总计 | |
| SAFE JUMP / UNSAFE JUMP | 安全跳 / 不安全跳 | 画面徽章 |
| PERFECT MEATY / EARLY / LATE | 完美压起身 / 过早 / 过晚 | 画面徽章 |

### 8.3 分析器判定词

| 英文 | 中文 | 备注 |
|------|------|------|
| None / Pending | 无 / 等待中 | 安全跳判定 |
| WakeContact (untested) | 起身接触（未验证） | |
| Blocked (reversal blocked) | 被防（确反被防） | |
| Hit (unsafe) / NoContact | 命中（不安全）/ 无接触 | |
| Inconclusive | 无法判定 | |
| Perfect / Late / Early | 完美 / 过晚 / 过早 | 压起身判定 |
| Whiff (no contact) | 挥空（无接触） | |

### 8.4 判定框图例分组

| 英文 | 中文 | 备注 |
|------|------|------|
| OFFENSE / DEFENSE | 进攻 / 防御 | |
| BODY & COLLISION | 身体与碰撞 | |
| PROJECTILE INTERACTION | 飞行道具交互 | |

### 8.5 保留英文的范围

许可证正文与第三方署名（法律文本）；角色名筛选列表（专有名词，暂以英文呈现）；连段记法与指令记号（{2}A、236P 等）；内部诊断日志与 CSV 列名；ini 键名；按键名（F1–F9、Home、Numpad 0 等）。
