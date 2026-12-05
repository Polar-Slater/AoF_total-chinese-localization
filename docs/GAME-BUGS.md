# 翻译过程中发现的游戏问题

更新：2026-12-01。适用版本：Age of Fear: Total v11.0.5。

集中记录翻译期间发现的原版脚本错误、原文矛盾、本地化兼容问题和待调查报告。静态脚本证据与游戏内复现分别记录；“中文显示已修正”不代表原版程序或英文资源已修复。后续发现沿用编号追加，修复后保留记录。

## 问题总表

| 编号 | 问题 | 类型 | 当前状态 |
| --- | --- | --- | --- |
| BUG-001 | 萨满净化菜单与命令指向不同英雄 | 原版脚本 | 静态确认；运行影响待复现 |
| BUG-002 | 灵魂之井重复调用献祭对话 | 原版脚本 | 静态确认；重复显示待复现 |
| BUG-003 | 海盗夜袭任务要求潜海者却检查元素生物 | 原版任务条件 | 静态确认不一致；奖励触发待复现 |
| TXT-001 | 头盔升级价格与材料说明错误 | 原版显示文本 | 中文已按脚本修正；原版未改 |
| TXT-002 | 方尖碑数量及破坏后的叙述矛盾 | 原版叙事 | 已确认原文不一致；部分保留 |
| TXT-003 | 灯神对白中的愿望数量不一致 | 原版叙事 | 已记录；是否刻意安排待核实 |
| TXT-004 | 修道院祈祷选项进入草药店伏击叙述 | 原版分支与叙述 | 静态确认不一致；游戏内表现待复核 |
| TXT-005 | 合成封印对白与实际道具名称不同 | 原版显示文本 | 已确认名称差异；保留原文，不改道具 |
| TXT-008 | 诺娅首次被叫名字的台词与此前对白不同 | 原版叙事 | 静态确认文本差异；触发顺序未实测 |
| TXT-009 | 限时任务截止回合措辞不符 | 原版显示文本 | 人类战役23项截止条件均包含指定回合；中文按条件修正，未实测 |
| TXT-010 | 返乡叙事的Silverhill与此前Silverhall不同 | 原文地名差异 | 原始拼写分别保留，是否笔误待确认 |
| TXT-011 | 修道院祝福声称覆盖全军，脚本却有过滤 | 原文提示范围 | 新提示改为受祝福的部队；实际作用未实测 |
| REP-009 | 人类评价对白未找到明确组名调用 | 引用待确认 | HXX_Please_review_us完整保留；可能由引擎动态构造 |
| REP-008 | 黑骑士返回叙事与关卡出口衔接待核对 | 原版叙事／路线 | 叙事写再次战地精，出口却解锁食人魔节点；未实测 |
| RES-006 | 人类首战宝箱任务标签没有对应当前关卡任务 | 原版资源差异 | 保留翻译；实际加载和奖励未确认 |
| LOC-001 | 中文数字仍按英文规则拼接 | 引擎本地化限制 | 已通过格式化探针确认；未修复 |
| LOC-002 | 小游戏脚本直接生成英文 | 资源外文本 | 猜杯子／纸牌／轮盘补丁已安装；游戏内待验证 |
| LOC-003 | 旧字体缺少提示符号 | 字体兼容 | 已换字体并自动验证；保留历史记录 |
| LOC-004 | 物品仓库两栏挤缩、属性截断 | 字体与固定布局兼容 | 模组缓解方案已安装；完整界面复测待办 |
| LOC-005 | 脚本自定义单位名绕过普通文本译文 | 资源外名称／标识耦合 | 70名隔离探针确认直接改名破坏匹配；显示原型通过，正式展示接口待接入 |
| REP-001 | `UXX_Please_review_us` 加载警告 | 待调查报告 | 根因未定 |
| REP-002 | Workshop Manager 上传返回 `InvalidParam` | 待调查报告 | 历史截图；根因未定，后来有成功上传反馈 |
| RES-001 | 沙虫开放战役缺少对应properties资源 | 资源覆盖缺口 | 已派生12条、通过引擎键函数检查并安装；游戏内加载未实测 |
| RES-002 | 维克多的实验扩展属性文件落后于当前关卡 | 原版资源版本差异 | 当前主战役资源与XML一致；中文按此版本覆盖，运行优先级未实测 |
| REP-017 | 黑龙战失败跳入巴尔布斯匪帮杀人的叙述 | 原版分支与叙述 | 静态确认出口及文本差异；游戏内表现未验证 |
| TXT-021 | 因杜尔夫离场对白的头目死亡人数与巴尔布斯存活叙述冲突 | 原版叙事 | 静态确认文本差异；保留原意，触发顺序未实测 |
| REP-018 | 吸血鬼猎人四组对白的明确调用待确认 | 原版引用待调查 | XML及译文保留，未在已查主战役／共享资源和核心类中验证调用 |
| RES-007 | 吸血鬼猎人旧扩展商店入口与当前扩展资源不同 | 原版资源版本差异 | 18个入口字段无当前源键；沿用当前扩展XML，实际加载未验证 |
| REP-019 | 鼠人下水道首岔路写入的返回变量与随机战斗读取变量不同 | 原版变量待调查 | 静态不一致已确认；实际返回位置未验证 |
| TXT-022 | 鼠人精灵塔奖励标签漏列魔法水晶 | 原版显示文本 | 中文按脚本补全；实际发奖未实测 |
| REP-020 | 鼠人八组对白未找到明确调用 | 原版引用待调查 | XML与译文完整保留；不据此认定不可达 |
| RES-008 | 开放战役重复源与XML措辞存在差异 | 原版资源差异 | 差异已单列；保留源键与现有格式，未改脚本 |

## 原版脚本问题

### BUG-001 萨满净化目标不一致

- **证据位置：** `aof-data.zip` 内 `com/aof/resource/campaign/level/shared/shared-shamanhut.xml`，`LevelShamanHut01` 的 `on-select-42`。
- **静态事实：** 按钮使用 `${hero-107-name}`，可用条件检查英雄107的类型和诅咒物品；扣除200金币后却执行 `unequip-items-cursed ${hero-17-id}`。其余35项服务的目标索引一致。
- **可能影响：** 选择英雄107的服务时可能作用于英雄17，或扣费后未处理预期目标。具体表现尚未实测。
- **处理：** 未改脚本，也未将中文按钮改成英雄17来掩盖错误。后续使用备份存档检查两名英雄的物品与扣费结果，再向原作者报告目标索引问题。
- **记录：** [第16批](batches/SHARED-EVENTS-BATCH16.md)。

### BUG-002 灵魂之井重复播放命令

- **证据位置：** `aof-data.zip` 内 `com/aof/resource/campaign/level/shared/shared-soulswell.xml`，`LevelSoulsWell02` 的 `on-function-3`。
- **静态事实：** 非空单位选择先调用 `SXX_SoulsWell_sacrifice`，随后在非矮人战役再次调用同一对话；矮人战役则追加 `DXX_SoulsWell_sacrifice`。
- **可能影响：** 非矮人战役可能重复显示通用献祭对白；矮人战役会排入通用和专属两组对白。命令重复已确认，最终显示行为尚待验证。
- **处理：** 原脚本与译文均保留。后续分别检查矮人及其他战役，确认是否需要删除或限制第一条播放命令。
- **记录：** [第15批](batches/SHARED-EVENTS-BATCH15.md)。

### BUG-003 海盗夜袭任务的目标种族不一致

- **证据位置：** `aof-pirates-dlc.zip` 内 `com/aof/resource/campaign/level/shared/piratesdlc.xml`，`LevelPirates17` 的 `on-battle-task-1`。
- **静态事实：** 英文提示为 `Gold Bar: Kill all Divers before turn eight`，条件却为 `(${battle-enemy-race-Elementals-count}=='0')AND(${battle-turn-number}LESS_EQUAL_8)`，奖励是一个 `GoldBarItem`。`aof-data.zip` 中 `seadiver.xml`、`seadiverfisher.xml`、`seadiverwarrior.xml` 的种族均为 `Divers`，与 `Elementals` 不同。
- **可能影响：** 任务奖励可能按元素生物而非潜海者的剩余数量触发；是否提前发奖、是否有其他战场条件影响，需要用备份存档复现。仅确认XML条件与提示／单位定义不一致，不声称已观察到实际奖励错误。
- **处理：** 中文仍按原文写“消灭所有潜海者”，未改成元素生物来掩盖问题，也未修改游戏脚本。后续分别检查两类单位存活时的任务状态及金锭获得时机，再决定是否向原作者提交修复建议。
- **记录：** [第30批](batches/SHARED-EVENTS-BATCH30.md)。

## 原文显示与叙事问题

### TXT-001 符文锻造师头盔升级说明

`shared-runesmith.xml` 中 `LevelRuneSmith01.on-select-6` 的按钮写500金币，说明写400金币，并把输入物品误写成 Quality Armour。脚本检查并扣除400金币，将 `QualityHelmetItem` 换成 `HelmetOfHasteItem`。

中文按钮和说明已统一为“精制头盔 → 迅捷头盔，400金币”。游戏价格、交换逻辑及英文原文未修改。见[第12批](batches/SHARED-EVENTS-BATCH12.md)。

### TXT-002 魔力方尖碑叙事矛盾

`shared-manasource.xml` 的 `LevelManaObelisks01/02` 及 `SXX_ManaObelisks_gain` 对应文本存在两项矛盾：地图名为 Four Obelisks，结果却提到三座；结果称方尖碑炸裂，后续地点却仍描述它们与离开时相同。

中文结果使用“这些魔法造物”避免数量冲突，但保留后续叙事，没有编造重建过程。调试选项只给予6枚碎片，而触发门槛为7枚；这是一项调试配置差异，暂不认定为正式玩法错误。见[第13批](batches/SHARED-EVENTS-BATCH13.md)。

### TXT-003 灯神愿望数量

灯神事件许愿前提到一个愿望，入队对白又提到三个愿望。差异来自原文，是否属于角色台词或旧版本遗留尚未确定。译文保留原意，不据此改动愿望规则。定位范围为 `SXX_DjinLamp` 相关对话；见[第8批](batches/SHARED-EVENTS-BATCH8.md)。

### TXT-004 祈祷入口与草药店叙述不一致

`shared-vampiremonastery.xml` 中 `LevelVampireMonastery01.on-select-2`（到礼拜堂祈祷）和 `on-select-3`（拜访草药师店铺）都在 `${date-hour}LESS_THAN_4` 时跳转 `LevelVampireMonastery03b`。然而该段原文明确叙述英雄前往草药师店铺、刚跨入店门便撞见仪式，不能直接衔接祈祷选项。

两个入口共享伏击可能是设计意图；已确认的问题限于选项与叙述衔接，不据此断言时间判定错误。中文保留原意，未修改选项目的地或脚本。后续分别从两种入口复现，再考虑由原作者拆分或改写共用介绍。见[第24批](batches/SHARED-EVENTS-BATCH24.md)。

### TXT-005 合成封印提示与结局奖励同名

`AXX_DragonStatueSeal_whole.conversations.5.text` 祝贺玩家完成 Black Dragon Seal，但触发该对白的 `LevelAlchemist15.on-select-5` 实际给予 `DragonStatueSealWholeItem`，即完整封印。另一个道具 `BlackDragonSealItem` 则由 `LevelAlchemist18` 的献祭结局给予。两者用途及脚本标识不同。

中文对白保留原文“黑龙封印”，物品名继续分别使用完整封印／黑龙封印。不修改奖励或把两类物品混为一谈；这里只记录静态文本与道具命名差异，不宣称奖励逻辑有故障。见[永生之旅独立对白第1批](batches/ALCHEMIST-DIALOGUE-BATCH1.md)。

## 本地化兼容问题

### LOC-001 中文数字拼接

`StringHelper.numberToString` 的实际探针结果包括21 → “二十 一”、101 → “一 百 一”、10,000 → “十 千”。引擎仍采用空格和千进位分组，不能单靠数字词properties实现中文的补零及万／亿分组。当前保留正确数量级，不以错译替代引擎修复。后续应在格式化逻辑层处理。见[正文第8批](batches/MAIN-TEXT-BATCH8.md)。

### LOC-002 脚本生成的英文片段

猜杯子脚本把 `game-cups-result` 直接设为 `first/second/third`；纸牌换牌与牌型标签、轮盘部分组合也有XML直接生成的英文。当前翻译保留变量，必要时给出中文对应提示。这些片段不因properties文件覆盖率上升而自动汉化。后续需盘点脚本文本并确认可维护的本地化方式。见[通用文本50%记录](batches/SHARED-TEXT-50-PERCENT.md)。

2026-12-01补充：小游戏脚本文本第1批已在仓库完成这三类游戏的34条显示标签，通过原版XML派生覆盖文件替换44处显示赋值，并新增30处仅供显示的本地化标签读取。使用指南所述`${[key]}`机制；纸牌复合表达式先读取普通变量，再填入完整牌型模板，避免引擎对复合表达式内本地化键和首尾空格的处理限制。赔率、随机数、胜负比较、条件和原有玩法命令保持不变。2,709组显示样例通过实际脚本引擎的中／英／第三语言回退检查，包含全部2,401种四张手牌。资源文件全覆盖统计不变；此项尚未安装，资源覆盖优先级、存档中途恢复及游戏内布局仍未实测。见[小游戏第1批](batches/MINIGAME-SCRIPTS-BATCH1.md)。同日后续已授权安装，完整56文件备份及61份安装文件均核验，55份既有文件保留；游戏内限制仍有效。见`../inspection/minigames-installation-validation.json`。

### LOC-003 字体缺字

旧SimHei配置不能完整覆盖引擎提示中的U+00A0及U+2022等字符。已替换为静态常规字重Noto Sans SC；按钮随后使用AoF Han UI派生字体。Java检查覆盖译文、英文回退、引擎符号及四种字体样式。用户曾反馈更新后的版本正常，但不据此宣称所有屏幕均已逐项检查。见[测试指南](TESTING.md)。

### LOC-004 物品仓库布局挤缩

用户截图显示角色和物品栏挤在中央。字体度量与独立Swing夹具确认：固定500像素高的布局中，物品列表加资金标签需要502像素，触发布局缩窄。紧凑行高的AoF Han UI将其降至497像素；夹具检查通过，模组字体配置已安装。

这是本地化字体与游戏固定布局的兼容问题，未证明原版默认字体下也会发生。游戏程序未修改；重启后的完整物品仓库画面仍待确认。详细证据和验证边界见[布局修复记录](batches/INVENTORY-LAYOUT-FIX.md)。

## 待调查报告与资源缺口

### REP-001 对话加载警告

早期验证记录出现 `UXX_Please_review_us` 无法加载的警告。尚未确定资源来源、触发条件和根因。后续保留完整日志，核对归档内对话定义及引用关系，再判断是原版资源、版本差异还是模组问题。不新增虚构对白或删除触发来隐藏警告。见[测试指南](TESTING.md)。

2026-11-26补充：当前亡灵归档实际存在`UXX_please_review_us.xml`及14条同前缀英文键（小写p），已按完整XML译入。历史记录中的警告写作`UXX_Please_review_us`（大写P）。目前仅确认字面大小写差异，尚未证明引擎实际请求、查找规则或警告根因；不新增大写别名、不改名、不删除ask-for-review命令，也不宣称补译已修复加载问题。

### REP-002 Workshop Manager InvalidParam

用户历史截图显示 `Cannot update item. Error: Workshop Item not updated. Error: InvalidParam`。截图没有给出具体失败字段，不能据此认定是简介长度、格式或所有者字段导致。用户后来报告上传成功，尚无可重复的故障条件。

保留为历史报告。若再次发生，记录管理器版本、上传日志和失败前后的配置差异；日志留在本地并去除账号信息后再分享。目前不宣称已找到或修复根因。

### RES-001 沙虫开放战役资源缺口

2026-11-17盘点发现：`data/aof-total.zip` 内有 `com/aof/resource/campaign/owsandwormcampaign.xml`，包含标题、简介、开场、选项和失败文本；当前提取的英文资源中没有 `owsandwormcampaign-en.properties` 或对应对话properties。

记录为翻译接入缺口，不判定战役不可玩或引擎无法加载。后续核对本地化键导出规则及运行时查找方式，再建立资源基线；未找到properties不能记作“0条，已完成”。

## 后续维护

新增记录应包含发现版本、资源键或触发器、实际证据、预期与实际差异、复现状态、翻译影响及下一步。修复时注明改动的是译文、模组资源还是游戏逻辑，并分别记录自动验证、安装和游戏内复测状态。排版截图或源码疑点不足以证明原版玩法故障时，保持“待调查”分类。

### RES-002 维克多的实验扩展属性文件与当前关卡不一致

- **证据：** `aof4-zombiefranky-dlc.zip` 中 `zombiefrankydlc-en.properties`（99条内容）与 `campaign/level/vampirehuntercampaign/zombiefrankydlc.xml`；`aof4-vampirehunter.zip` 中主战役英文资源的114条LevelZombieFranky文本完全匹配当前XML。
- **差异：** 45个当前新键、30个旧键不再出现在当前XML，以及一个战斗任务值变化。旧LevelZombieFranky07拆为07a／07b；当前仅有五回合内获胜获得雷霆魔杖的任务，旧资源还显示三回合条件及另一条200金币奖励。
- **处理：** 原始英文归档保持不变。中文采用当前主战役资源中经XML确认的114条基线，并记录来源，避免翻译退役键或承诺旧奖励。未修改关卡脚本。
- **限制：** 仅确认资源版本差异，不判断原版英文界面实际优先加载哪个版本，也不声称奖励故障已复现。后续主战役工作需避免同命名空间重复这些键。

### RES-003 风暴山旧扩展属性文件与当前资源不一致

- **版本与证据：** v11.0.5，`aof4-newseapeople-dlc/newseapeopledlc-en.properties` 有522条内容；主战役资源中的当前LevelNewSeaPeople文本有536条，与扩展XML逐字段一致。
- **差异：** 当前增加10条任务标签及4条对白键；22个已有键不同，其中Level13新增登山话题引起对白索引移位，Level17／25为段落格式差异。XML另外九个内部字段未导出到当前英文properties，明确排除，不计作玩家正文缺译。
- **处理与限制：** 中文采用当前536条基线及其HTML格式，记录原始归档，未修改游戏脚本。仅确认资源差异，原版加载优先级和实际显示尚未实测。

### REP-003 风暴山矮人幽灵反应未找到触发引用

v11.0.5的扩展同时有 `N06_Angela_damage.xml` 和对应四条英文内容，但该名称未出现在扩展关卡XML或八份战场中的完整序列化字符串引用里。幽灵洞窟LevelNewSeaPeople22给安吉拉设置的是主战役的 `VXX_Angela_damage`。

中文已译入这四条，并保留原触发配置。当前只记录资源关联疑点，不认定原版运行时一定不会调用；后续游戏内受伤触发或引擎查找方式需要另行核对。见[风暴山第1批](batches/STORM-EXPANSION-BATCH1.md)。

### TXT-006 生者与死者蓝宝石奖励数量不一致

v11.0.5扩展XML的 `LevelQuickFemaleAssassin03.on-battle-task-2` 标签为“2x Sapphire”，条件是第8回合结束前获胜，命令却列出 `give-items-direct SapphireItem SapphireItem SapphireItem`。当前主战役英文properties也保留两颗的标签。

中文标签按命令列项写“蓝宝石×3”，保留原回合条件；脚本、英文源与奖励内容均未改。仅确认静态说明与命令不一致，未在游戏内核实实际获得数量。该关卡另一任务的Ring of Ambush是同一物品ID的旧显示名，中文沿用正文的游荡者戒指。

### RES-004 生者与死者扩展文件遗漏当前提示与任务

v11.0.5的旧 `quickfemaleassassindlc-en.properties` 有279条内容，当前 `ratmencampaign-en.properties` 的LevelQuickFemaleAssassin范围为293条，与扩展XML一致：新增两组莉扎说明（四个键）及10条战斗任务，其余原有键值未变。中文采用当前293条；六个不在英文properties中的内部XML字段显式排除。只确认资源差异，不判断原版加载优先级。

### REP-004 莉扎送玫瑰对白触发待确认

`QXX_Rizza_rose` 的10条英文内容与独立XML定义均存在，但扩展关卡与五个战场中未找到明确名称引用；主程序与鼠人主战役XML检索也未找到直接引用。可能的动态调用尚未验证，不能据此认定对白无法触发。

中文完整译入并保留原配置。后续需核对引擎调用方式或实际触发情况，不补写节日条件。见[生者与死者第1批](batches/QUICK-EXPANSION-BATCH1.md)。

### TXT-007 战争机器解毒剂奖励数量不一致

v11.0.5扩展XML中 `LevelMachineWarAncientCoal01.on-battle-task-1` 写“3x Advanced Antidote”，条件是第5回合结束前消灭腐化蜘蛛；命令却只列 `give-items-direct AdvancedAntidotePotionItem AdvancedAntidotePotionItem`。当前主战役英文properties同样写三份。

中文按两项奖励命令写“高效解毒剂×2”，其余条件保留。未修改英文源或游戏脚本，实际发奖未游戏内实测。见[战争机器第1批](batches/MACHINE-EXPANSION-BATCH1.md)。

### RES-005 战争机器旧扩展文件缺少任务标签

v11.0.5旧 `machinewardlc-en.properties` 有311条内容，当前鼠人主战役的LevelMachineWar范围为323条。新增12条战斗任务，其余原有英文值未变；当前源与扩展XML一致。中文采用323条基线，另外五条内部XML字段显式排除。此处只确认资源差异，不判断原版实际加载优先级。

### REP-005 战争机器材料交付未检查工具路线

v11.0.5中，纯铁、远古煤炭和龙骨三条路线的胜利命令，在三类物品数量均大于0时就会锁定BrinWorkshop01／04并解锁BrinWorkshop05。该条件没有检查工具路线是否完成，也没有检查工具包物品；此前剧情却明确要求先去取回工具。

静态配置存在绕过工具路线的可能，但尚未按不同收集顺序在游戏中复现，不认定必然卡关。译文保留原叙事与条件，不补脚本前置或隐去工具要求。后续需分别以工具优先、材料优先顺序验证，再判断是否需要原作者调整。

### REP-006 亡灵战役酋长受伤对白触发待确认

2026-11-26，v11.0.5。`aof-undead.zip` 包含 `U07_Chieftain_damage.xml` 及英文properties中的八条内容；但亡灵归档的全部XML正文和解压后的战场数据中未找到 `U07_Chieftain_damage` 字面引用。`U07_Greenskins_Dispute.brd` 可确认的本批对白引用为 `U07_Ogre_damage` 与 `U07_OgreOrShaman_death`，后者出现两次。

本批完整翻译酋长对白，保留原脚本。没有字面引用不证明运行时一定不会调用，也可能涉及动态命名；尚未游戏内复现，不认定为确定故障。后续需检查酋长受伤时的实际表现或引擎查找方式。见 `batches/UNDEAD-CAMPAIGN-BATCH7.md`。

### REP-007 血腥复仇固定叙事与尸妖路线可能不一致

2026-11-26，v11.0.5。亡灵战役XML中，LevelSecret01b将克里尔升级为wight，随后解锁Level30；主线Level26将他升级为lich，经Level28也会解锁Level30。Level30–32的已查命令未再转换英雄形态，Level32英文却固定写“As a Lich”，并提及此前在山洞中被圣骑士杀死。

这是静态分支与固定文本的适配疑点，尚未用尸妖路线存档验证实际显示或其他运行时处理，不认定必然发生错误。中文保留英文的“巫妖”及山洞回忆，游戏脚本不变。后续应从LevelSecret01b路线进入血腥复仇，核对英雄形态、叙述与完整前置条件。

另有角色身份待核对：U09对白署名Sir Jarvis，前一场山洞战U08署名Sir Lucan，而Level32没有点名，只称对方为此前杀死克里尔的圣骑士。可能存在不同人物或源文命名差异，当前证据不足以合并姓名；译文分别保留贾维斯爵士和卢坎爵士。

### TXT-008 诺娅首次被叫名字的台词与此前对白不同

2026-11-26，v11.0.5。`U14_Vampire_death.conversations.3.text`明确说克里尔第一次叫出诺娅的名字；但较早的`U12_SkeletonRider_damage.conversations.1.text`已经直接以Noea称呼她。两句均在英文properties及对应对白XML中存在；U12与U14战场分别含对应组的三处和四处序列化名称引用。

这是原文在不同战斗反应之间的叙事适配疑点。玩家是否在同一流程中听到两组对白，仍取决于触发顺序，尚未游戏内复现。两处译文都保留原意，不删除此前称名，也不改写“第一次”为其他含义。没有修改游戏脚本。

### TXT-009 地精战斗治疗药液任务的截止回合

2026-11-26，v11.0.5。人类战役Level04.on-battle-task-1的英文标签写“before turn six”，实际条件使用`${battle-turn-number}LESS_EQUAL_6`，包含第6回合。中文按条件译为“在第6回合结束前消灭所有地精”，奖励仍为LifePotionItem（治疗药液）。脚本和英文源未改；奖励实际触发未游戏内测试。

### RES-006 人类首战宝箱任务标签没有对应当前关卡任务

2026-11-26，v11.0.5。aof-human.zip的humancampaign-en.properties包含Level04.triggers.on-battle-task-2.text，原文为“100 gp: Open Treasure Chest”；同一归档当前humancampaign.xml的Level04只有on-battle-task-1，没有第二条任务或其奖励命令。H01战场确有宝箱受击对白名称，但这不能证明任务标签或100金币奖励仍有效。

中文保留该源键并完整翻译；不添加任务脚本，不将原任务存在性或运行效果视为已验证。见`batches/HUMAN-CAMPAIGN-BATCH1.md`。

### TXT-009补充：食人魔任务同类回合差异

人类战役Level06.on-battle-task-1写“before turn eight”，实际使用LESS_EQUAL_8，包含第8回合。中文按条件译为“在第8回合结束前消灭食人魔”，保留200金币奖励和脚本。与Level04同类，运行触发尚未验证。

### REP-008 黑骑士返回叙事与关卡出口衔接待核对

2026-11-26，v11.0.5。LevelSecret04.text写爱德华从传送门回到森林后又在与地精交战，但对应on-exit只执行unlock-level Level05与goto-world-map；Level05叙事承接地精战后、转向食人魔洞穴，随后进入Level06。当前节点未直接重开地精战斗。

此处可能是回顾式叙述或遗留文本，静态差异不等于已确认运行错误。保持原文含义与原脚本，不补造战斗，不改写故事；后续需沿黑骑士失败路线实测。见`batches/HUMAN-CAMPAIGN-BATCH2.md`。

### TXT-009补充：狼患任务的截止回合

人类战役Level10.on-battle-task-1写“before turn ten”，实际使用LESS_EQUAL_10，包含第10回合。中文按条件译为“在第10回合结束前消灭所有狼”，保留QualityArmorItem（精制护甲）奖励和Wolves种族数量条件。脚本与英文原件未改，实际奖励触发尚未验证。

### TXT-009补充：完整人类战役限时任务

第4批检查全部34项任务，其中23项使用LESS_EQUAL截止回合。中文均按脚本包含指定回合表述，未修改条件或奖励。每项原文、条件与命令列在`inspection/human-complete-xml-validation.json`；原版英文仍保留before措辞，实际触发时序未游戏内测试。

### TXT-010 返乡叙事的Silverhill与此前Silverhall不同

2026-11-26，v11.0.5。Level62.text将刚结束的战斗地点写为Silverhill；前后其他章节及地点标签使用Silverhall。英文properties与XML一致，属于源文差异。可能是笔误，但未获确认。暂分别使用银丘 (Silverhill)、银厅 (Silverhall)，保留原英文；同段的Oldriver与其他处Old River也按原拼写保留。

### TXT-011 修道院祝福提示的作用范围过宽

HXX_ReceiveBlessing_gain说牧师祝福了所有部队；aof-human.zip中shared/human-base.xml的二、三级据点on-select-5实际使用`give-unit-attribute [-Undead][-Demon][-Elemental][-MagicImmunity]* Blessed`，排除亡灵、恶魔、元素生物和魔法免疫单位。新中文提示采用“受祝福的部队”，保留下场战斗与次日可再次使用的说明。游戏脚本和既有通用据点文本未改；运行作用范围未实测。

### REP-009 人类评价对白的明确引用待确认

HXX_Please_review_us有16条内容，properties和XML均用大写P。完整主战役、据点命令和19张战场未检出明确组名引用；结局及复活后节点保留ask-for-review命令。引擎可能动态构造名称，静态搜索不能证明该组不可用。中文完整译入，未加别名、未删评价命令，也未替用户提交评价。此记录不解决先前亡灵UXX_Please_review_us警告。

### TXT-012 恶魔冥界末战任务奖励标签过时

2026-11-26，v11.0.5。chaoscampaign-en.properties的LevelQueenOfHell06.triggers.on-battle-task-1.text写Conclave Amulet；同档当前XML写Hellish Candle，奖励命令为give-items-direct HellishCandleItem。中文按实际命令采用地狱蜡烛，并保留第6回合结束前条件。游戏原件未改，奖励触发未实测。

### TXT-013 两处“unwinnable”提示仍有独立胜利出口

LevelNitriko02胜利恢复缓存部队并开放LevelSwamps01，失败进入实验室；LevelTheEnd03胜利进入海军陆战队隐藏战斗LevelSecretDulcoSwamps01，该战斗胜败都回到LevelTheEnd04，常规失败直接进入LevelTheEnd04。两段英文提示均称unwinnable，同时邀请玩家尝试获胜。中文采用“预设为败局”，保留原提示其余信息；有胜利脚本不证明运行时可以达成胜利，也不证明所有分支的部队恢复提示都准确。

### TXT-014 村庄任务提示遗漏一项奖励

LevelVillage03.on-battle-task-2的英文任务标签只写Gold Bar，命令实际为give-items-direct StrengthPotionItem GoldBarItem。中文列出蛮力药液与金条，仍要求第6回合结束前消灭萨满。未修改脚本，未实测奖励。

### REP-010 恶魔战役两组对白的明确调用待确认

C19_Fiend_death及CXX_Please_review_us均有完整XML和英文内容。当前108个主战役节点、24张战场和同档其他战役XML未检出明确引用，完整中文保留。评价可由动态代码构造，静态搜索不能证明组无效。另两组已找到外部证据：aof-data.zip中恶魔城的条件调用CXX_DemonCity_enter，aof.jar中两个核心类包含CXX_BelKara_rose字符串。以上不等同运行触发验证，也不解释历史亡灵评价加载警告。详见`batches/CHAOS-CAMPAIGN-BATCH2.md`。

### REP-011 绿皮棋盘支线的承诺与胜败出口不同

2026-11-26，v11.0.5。LevelSecretChessboard01叙述称赢下棋局便放卡佐克离开；但LevelSecretChessboard02的on-win和on-lose完全相同，都是remove-units * false后goto LevelVillage01。也就是无论棋盘战胜败，都回到战役开场。保留原文和脚本，尚未游戏内验证，不将此差异直接认定为运行错误。首战失败会进入这条支线。

### TXT-015 卡佐克父亲的人名拼写不一致

开场LevelVillage01使用Stuhard Bloody Axe；LevelClan01使用Stuharg Bloody Axe；LevelClan04另出现Sturharg。上下文均指卡佐克的父亲。暂统一中文为斯图哈尔·血斧，未修改原始英文资源，也不宣称其中某种拼写已获官方确认。

### TXT-016 绿皮任务的奖励数量与回合标签不符脚本

2026-11-26，v11.0.5。aof2-greenskins.zip中LevelDwarvenMines03.on-battle-task-1的properties与XML标签均写2x Gold Bar，奖励命令却只有`give-items-direct GoldBarItem`，中文按一个命令项写1块金锭。LevelUndeadServants03b.on-battle-task-1写before turn eight，条件实际使用`${battle-turn-number}LESS_EQUAL_10`，中文采用第10回合结束前。原脚本和英文资源未改，奖励触发仍未实测。本战役24条限时任务全部按LESS_EQUAL的包含指定回合语义处理。

### TXT-017 屠龙奖励的旧名称与当前物品名不一致

LevelDragonCave03.on-battle-task-1标签写Dragon Teeth Sword，奖励命令为`give-items-direct DragonTeethItem`，正文显示名为Dragon Teeth／龙牙。中文统一为龙牙，保留不损失任何单位的条件；没有误用另一件DragonSwordItem／巨龙之剑，也没有修改奖励脚本。

### REP-012 绿皮部分对白没有已验证的活动引用

G04_Razhir_damage、G10_Razhir_death、GXX_Please_review_us均有XML与英文资源，但主战役及同档战役XML、23张战场未找到明确调用。对本机aof2-greenskins.zip、aof-data.zip和aof.jar内XML、战场解压数据与类文件的字面名称搜索，也未找到这些组在自身定义之外的引用。静态搜索不能排除动态构造或其他加载机制。

GXX_SlaveMarket_gain的唯一找到的外部调用位于greenskins-base.xml的注释中，旁注说明引擎已有获得金币的提示；活动出售命令直接删除选定非英雄单位、给予金币并返回市场。中文仍保留完整对白，不恢复被注释的调用，不新增别名。GXX_BrawlArena_battle则确有两条活动goto-random-battle命令引用，不能因没有play-conversation就视作未引用。以上均未游戏内验证，不解决历史亡灵评价警告。

### TXT-013补充：绿皮归乡战也有胜利出口

LevelClan02b的提示沿用“预设为败局”。胜败出口都恢复A缓存、给予125经验并前往LevelClan03；失败额外授予失败成就。因此恢复部队的提示有脚本依据，但不能据此证明战斗实际可胜。后续固定叙事仍按败退写法保留，未更改剧情或脚本。

### REP-013 森林竞技场两组惊慌对白被顺序赋值

2026-11-26，v11.0.5。aof3-forest.zip的forestcampaign.xml中，LevelArena07.on-exit给巴尔瓦设置`ConversationOnPanic,F02_Balvar_panic`；紧接着的LevelArena08.on-init又设置`ConversationOnPanic,FXX_Balvar_panic`。两组均有完整XML与源文。重复属性是覆盖、并存还是依触发上下文选择，当前未进行引擎行为或游戏内验证；仅记录静态顺序，不认定为已确认故障。两组完整翻译，属性命令和键名均未修改。

### TXT-013补充：森林吸血多头蛇战的固定逃脱出口

LevelArena08的英文提示称unwinnable，胜败出口却都执行`goto LevelEscape01`。沿用“预设为败局”，保留原文军队恢复提示；当前出口没有显式缓存恢复命令，恢复机制可能由其他游戏逻辑处理，未验证。两次提前逃脱选项也通向LevelEscape01，不改变原剧情与脚本。

### TXT-018 森林战役提示中的旧技能与单位称呼

2026-11-26，v11.0.5。LevelPlains03.conversations.2.text使用Control Nature，当前aof-data.zip的dryad.xml与dryadsorceress.xml均配置ControlPlantSpell，正文CONTROLPLANT_SPELL为Command Plant／控制植物；本批中文提示采用控制植物。LevelDwarvesMines03.on-battle-task-1标签使用Flame Throwers，条件检查dwarfflamethrower数量，当前正文显示名为Dwarven Engineer／矮人工程师；本批任务统一采用矮人工程师。原始英文与脚本未改，不据此宣称运行时技能或任务存在故障。

### TXT-019 自然之泉对白的治疗范围比脚本描述宽泛

2026-11-26，v11.0.5。FXX_NatureSpring_heal.conversations.1.text英文称所有受伤单位已治愈。forest-base.xml中LevelForestPlayerBase02和03的on-select-3描述为每日治疗一处重伤，实际执行`remove-unit-permanent-wounds * 1`并播放该对白。中文改为“每个受伤单位的一处重伤已治愈”，保留次日可用提示；未改共享基地文本或脚本。记录的是提示范围差异，尚未游戏内验证多处重伤时的实际结果。

### REP-014 森林评价对白的明确名称引用待确认

FXX_Please_review_us有完整XML及英文资源，本批完整翻译，保留大写P。126个主战役节点、36张战场，以及本机aof3-forest.zip、aof-data.zip和aof.jar内活动XML与生产类文件的字面名称搜索，未找到其在自身定义之外的明确名称引用。两个结局均包含`ask-for-review`，可能由引擎动态构造对白名，因此不能断言此组不会触发。未新增别名、删除调用或改动评价文本；不解决历史亡灵评价警告。其他补充组已找到共享XML或生产类中的名称证据，包括两组玫瑰对白；静态证据仍不等于实际触发验证。

### TXT-020 桥上领主的姓名前后不一致

2026-11-26，v11.0.5。dwarvescampaign的LevelBridge01.conversations.1.text迎宾称Lord Katras The Mighty，LevelDefeatBridgeBrawl.text也称Lord Katras；但LevelBridge01.conversations.3.text自报High Lord Azil，署名、任务和D12_Azil_death亦用Azil。properties与XML均保留这项差异。中文分别使用卡特拉斯和阿齐尔，不擅自认定哪一处才是官方正确姓名。

### REP-015 矮人沙发反应与评价对白的明确引用待确认

D07_Couch_damage和DXX_Please_review_us均有完整XML及英文资源，中文已全部译入。142个主战役节点、档内38张战场，以及aof3-dwarves.zip、aof-data.zip、aof.jar内活动XML和生产类文件的名称搜索，未找到两组在自身定义之外的明确引用。评价命令仍保留，动态命名及其他加载机制未排除。没有删除文本、改键或添加别名；本记录不解决历史UXX_Please_review_us加载警告。详见`batches/DWARVES-CAMPAIGN-BATCH2.md`。

### REP-016 桥上让路分支重复给予经验

2026-11-26，v11.0.5。dwarvescampaign.xml的LevelBridge01.on-select-2依次执行`give-unit-experience * 75`、`lock-level *`，再次执行`give-unit-experience * 75`，随后开放LevelUnderground01并返回世界地图。记录的是重复命令，可能是设计意图或脚本疏漏；尚未验证实际累计经验。该选择文字没有承诺经验数额，译文保持“让对方通行”，不改动脚本或额外宣称奖励。

### REP-017 黑龙战失败复用巴尔布斯匪帮失败页

2026-12-01，v11.0.5。`aof4-vampirehunter.zip`中`vampirehuntercampaign.xml`的`LevelBalbusHarpy04`为救援巴尔布斯的黑龙战，`on-lose`却执行`goto LevelDefeatBalbus`。该失败页的英文properties与XML一致，描述安吉拉被独眼巨人的棍棒击倒、巴尔布斯与匪帮杀死队伍，和当前黑龙战情境不同。营地战`LevelBalbus04`也使用此失败页。

这是已核对的出口与固定叙事差异，不能据此确认实际败北后显示或证明作者意图。中文忠实保留失败页内容，未改键、删文本或修改游戏脚本。游戏内测试暂缓；详见`batches/VAMPIREHUNTER-CAMPAIGN-BATCH5.md`及`../inspection/vampirehunter-batch5-xml-validation.json`。

### TXT-021 因杜尔夫离场对白声称三个犯罪头目已死

2026-12-01，v11.0.5。`VXX_DarkCastleCasino_Indulf_exit.conversations.2.text`原文明确说五个头目中三个死亡、第四个愤怒、第五个下落不明；但同批`VXX_DarkCastleCasino_FifthCrimeLord_info.conversations.6.text`说巴尔布斯大概仍在外面活动，前面的LevelBalbusHarpy05也有他离开的对白。因杜尔夫结果页另说明死者是替身Eadulf，并非因杜尔夫本人。

英文properties和XML均保留这些表述。中文忠实保留“三个死了”，不自行改成两个，不推断巴尔布斯另有未见的死亡剧情。记录静态文本矛盾，不宣称游戏内触发顺序或角色存活机制已验证。见`batches/VAMPIREHUNTER-CAMPAIGN-BATCH8.md`。

### REP-018 吸血鬼猎人四组对白的明确调用待确认

2026-12-01，v11.0.5。`V03_RoyalGuard_damage`、`V07_MandrakeRoot_damage`、`V11_Angela_turn`、`VXX_Please_review_us`均有英文properties和完整对白XML；第9批已全部译入。主战役完整XML命令、34张归档战场的精确序列化名称、主战役与共享资源中的活动XML，以及核心aof.jar生产类字节中，未找到可验证的明确名称引用。检查范围和证据见`../inspection/vampirehunter-complete-xml-validation.json`。

保留所有键和大小写，不改脚本、不将其判为死代码。结局仍执行`ask-for-review`，但这里的扫描不能确认动态构造的名称或实际触发。此项不等同于早先亡灵战役的大写P加载警告，也不宣称该警告已修复。

### RES-007 吸血鬼猎人旧扩展商店入口与当前扩展资源不同

2026-12-01，v11.0.5。主战役XML仍含`LevelZombieFranky01`和`LevelNewSeaPeople01`两个商店入口桩，每个有九个未列入当前英文properties的字段，包括购买提示、选择标题及网站／返回按钮；部分同名正文键也与当前扩展开场不同。当前英文主战役资源已收录完整扩展关卡，共114＋536条，分别与扩展归档的当前XML完全匹配。

沿用《维克多的实验》《风暴山》现有独立译文和vampirehuntercampaign命名空间，不向主战役文件重复添加同名键，也不把18个旧桩字段当作已翻译。旧桩购买／返回命令另行记录，实际加载优先级及未安装扩展时的表现尚未测试。主战役100%只指已声明源键覆盖，不代表这些资源外入口已汉化。与RES-002／RES-003的旧扩展properties差异相关，但此项具体记录的是主战役XML中的旧商店桩。

### REP-019 鼠人下水道首岔路使用不同的战后返回变量

2026-12-01，v11.0.5。`aof5-ratmen.zip`中的`ratmencampaign.xml`：`LevelSorodonSewers02.on-init`执行`set-val ratmencampaign-sorodon-sewers-return-level-name ${level-name}`；其余18个迷宫节点使用`set-val return-level-name ${level-name}`。随机遭遇的`LevelSorodonSewersBattle.on-select-1`四条`goto-random-battle`命令均将`${return-level-name}`作为胜后返回目标，失败目标为LevelDefeat。首岔路同样可能调用这组遭遇选项。

当前战役XML中只找到前一个专用变量的一次写入，没有对应读取。可能影响首次进入该岔路时的战后去向，但引擎默认值、其他调用上下文及运行结果尚未验证，不能断言必然跳错或报错。中文完整保留四项应对选项和原节点，未修改脚本。详见`batches/RATMEN-CAMPAIGN-BATCH2.md`及`../inspection/ratmen-batch2-xml-validation.json`。

### TXT-013补充：鼠人初战的固定谈判出口

LevelSorodonSewersRatmen01b的英文提示称unwinnable，脚本却保留完全相同的胜败出口：清除非英雄单位、恢复A缓存、给全队250经验并前往LevelSorodonSewersRatmen01c。中文沿用“预设为败局”，保留可以尝试获胜及军队恢复说明，不声称已实测可胜或所有恢复细节。

### TXT-022 鼠人精灵塔任务标签漏写魔法水晶

2026-12-01，v11.0.5。`aof5-ratmen.zip`的`LevelDarkCastleElvenTower01c.on-battle-task-1`英文标签只写Anti-Magic Shield，命令实际为`give-items-direct AntiMagicShieldItem MagicCrystalItem`。条件检查oracleevil类型数量为0，且回合数LESS_EQUAL_7。中文提示补全为“抗魔盾与魔法水晶：在第7回合结束前击败奥罗拉”。未修改原脚本或英文资源，未验证实际奖励触发。证据见`../inspection/ratmen-complete-xml-validation.json`。

### REP-020 鼠人八组对白的明确引用未验证

2026-12-01，v11.0.5。R03_RatmanAssassin_turn、RXX_DarkCastle_Progress_01、RXX_DarkCastle_Progress_02、RXX_Lexa_camp3、RXX_Please_review_us、RXX_RatmenCampaign_unready、RXX_SlaveMarket_gain、RXX_Vladamir_damage2均有XML及完整译文；在主战役命令、战场精确序列化组名，以及aof5-ratmen.zip、aof-data.zip和aof.jar的有效XML／核心类名称扫描中，没有找到明确的外部名称引用。扫描排除对白自身定义、测试资源和XML注释；不证明引擎没有动态构造调用，也不证明这些对白不可达。

保留全部资源键、评价组大写P和原始调用。主线结尾仍有ask-for-review命令，不能用“未找到显式组名”推断评价功能失效。unready组保留原版开发中提示，其实际使用未验证，不把它当成当前汉化进度声明；RXX_SlaveMarket_gain是否由通用脚本动态拼出仍待确认。见`../inspection/ratmen-complete-xml-validation.json`。

### RES-001 后续：沙虫参考与键名已建立（2026-12-01）

当前归档仍没有沙虫英文properties。新增`inspection/open_campaign_reference.py`，由setup_local.py从原始XML派生12条内容参考，存放在忽略的source/aof-total/derived目录；覆盖声明显式指定level_reference。中文通过正常构建生成独立owsandwormcampaign资源，没有替换战役XML。模组指南第56–57页说明战役文件以CAMPAIGN与LOCALE标记加载；实际引擎键函数进一步确认全部12个内容键。资源发现、加载优先级和游戏内排版仍未测试，不将本次静态验证称为已实测修复。

### RES-008 开放战役原文版本差异（2026-12-01）

- owundeadcampaign的aof-undead版本description多出CHAPTER I；aof-total版本没有该标题，与当前XML一致。采用Total文本，不把两份源文件扁平覆盖，也不推断真实加载顺序。
- owchaoscampaign的欢迎语在properties中包含Age of Fear，XML只写欢迎进入开放战役。中文沿用带系列名称的properties版本，差异不改变选项或玩法。
- 六份完全相同的OXX_Please_review_us资源仅输出一份全局对白。其第二段与aof-data.zip的当前XML措辞不同，后者补充反馈有助改进；中文表达当前XML完整含义，并保留properties的HTML结构。键集均一致。

证据见`../inspection/open-campaigns-validation.json`。未修改英文或脚本，未验证实际资源优先级。

### LOC-005 脚本自定义单位名与逻辑标识共用

2026-12-01，v11.0.5。19个归档的XML审计发现111处带显式名字的单位创建命令及2处改名命令，合计70个不同英文名称值。GiveUnitCommand在创建后直接调用GameObject.setName；selected-unit-name从getName读取。ChangeUnitNameCommand按旧名精确匹配。至少40个名称还出现在其他XML命令的完整参数中，因此不能单独把创建时的名字改成中文。例：Krill、Sir_Edward、Nazell／Zellan，以及Sea_Diver、Royal_Guard等自定义标签。静态证据确认名称路径绕过普通兵种译文；未修改名字，未宣称全部名字均已游戏内复现。后续验证显示名与内部匹配名分离方案。完整位置与引用见`../inspection/script-english-audit.json`，范围和限制见[脚本英文审计](SCRIPT-ENGLISH-AUDIT.md)。

2026-12-01后续：`CheckScriptedDisplayNames.java`使用真实名字匹配器和两条改名命令验证70个名字；直接改成中文或中英合并存储均破坏独立姓名匹配。纯展示查表原型保留原始名和对象序列化字节，但没有接入真实界面，也未找到现有Workshop资源可配置的独立显示姓名接口。正常兵种i18n会覆盖存储名，不能替代专名别名。40个名字有当前对白译名候选，30个待其他语境核对。未改译文、模组或存档。见[显示名调查](DISPLAY-NAME-INVESTIGATION.md)及`../inspection/scripted-display-name-investigation.json`。
