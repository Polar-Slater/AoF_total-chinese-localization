# 人类战役第1批：序幕与地精猎手

2026-11-26。开始《The Tale of Sir Edward / 爱德华爵士传》，新增104条内容：关卡文件44条、独立对白60条。两份英文资源共842条内容，当前覆盖104/842（12.4%）；关卡44/456，对话60/386。统计不含四条资源元数据，包含战役标题、简介和原文的纯标点反应。长篇叙事仍按一个键计数。

## 范围

| 资源组 | 新增条目 |
| --- | ---: |
| 战役标题、简介 | 2 |
| Level00 | 16 |
| Level01a | 8 |
| Level01b | 2 |
| Level03b | 1 |
| Level04 | 12 |
| Level05 | 2 |
| LevelSecret01 | 1 |
| H00_Paladin_death | 6 |
| H01_Goblin_panic | 4 |
| H01_TreasureChest_damage | 4 |
| HXX_Edward_damage | 4 |
| HXX_Edward_impatient | 12 |
| HXX_Jacob_damage | 8 |
| HXX_Jacob_death | 4 |
| HXX_Marcos_damage | 4 |
| HXX_SirEdward_damage | 6 |
| HXX_SirEdward_impatient | 8 |

Level02为没有独立文本键的商店，另行核对其出口。地图节点采用地精猎手 (Goblin Hunter)、值得一猎的对手 (Worthy Prey)；叙事中的红堡 (Red Castle) 沿用已有术语。

## 分支与依赖

- Level00为观察模式序幕，胜败均进入Level01a。正常教程选择创建爱德华，设置教程标记并解锁Level01b；跳过教程另给防护戒指、治疗药液、210经验及2,000金币，解锁Level09a和Level13。两项选择及说明完整译入，原命令不变。
- Level01b的500金币预付款与叙事一致，接Level02商店、Level03b追踪故事及Level04地精战斗。胜利获得25经验并解锁Level05，失败进入LevelSecret01。两个结果页完整译入，分别通往Level06食人魔战斗与LevelSecret02黑骑士分支；这些后续关卡尚未翻译。
- LevelSecret01按原文保留黑暗契约；清除资金、移除非英雄、进阶黑骑士、更换头像和成就命令全部核对。没有改动脚本或增加选择。
- Level04初始化命令引用七组HXX反应，全部补译，包括尚未入队或后续形态的角色变体；这不表示所有角色会在第一场战斗中出现。
- 两个战场中确认五处序列化对白名称：H00_Paladin_death一次、H01_Goblin_panic三次、H01_TreasureChest_damage一次。只检查解压后的序列化字符串，不执行游戏对象反序列化。
- Level04第0项为纯图片；独立对白六处ignore-focus保留。马儿的标点反应照原文保留，不编造语言台词。

## 原文差异

- Level04的治疗药液任务原文写“before turn six”，条件却为LESS_EQUAL_6。中文按条件译为“在第6回合结束前消灭所有地精”，不改变奖励或条件；TXT-009记录此差异。
- Level04.triggers.on-battle-task-2.text在英文properties中写“100 gp: Open Treasure Chest”，但当前关卡XML没有第二个任务。按资源完整翻译，不补造脚本，也不认定奖励仍有效；RES-006记录此限制。
- Level00.text、Level04.text是英文properties未收录的内部战斗概要，显式排除。未复制内部英文到中文资源以增加进度。

## 验证与状态

- 两份英文参考与aof-human.zip逐字节一致。七个有文本关卡、商店出口、十组对白、战役标题及简介均检查；除上述源文件独有标签，其余字段与XML一致。
- `inspection/check_human_batch1.py`检查完整组键集、教程选择、奖励、胜败出口、七条HXX初始化命令及五处战场引用。报告为`inspection/human-batch1-xml-validation.json`。
- 构建检查占位符次数、HTML顺序、=BR=、命名空间和ASCII Java-properties转义。之前86份可编辑properties及18份运行时properties逐字节保留。
- Java解码20份运行时文件共10,653条含元数据，四种字体样式和引擎符号通过；提供的源文件共检查2,495条英文回退（人类738条、猎魔人1,757条，亡灵0条）。三个物品页夹具均为497/500像素，面板590×467。
- 仓库简介仅将爱德华爵士传进度改为12.4%，其余战役和扩展仍保持纯百分比表格，无剧情细节。简介3,343 UTF-8字节。
- 新增两份运行时文件尚未安装。模组仍为此前18份、10,545条，已安装简介3,340字节，人类战役0%。本批没有提交、推送、上传或游戏内测试。

下一批从Level06及关联对白、胜败结果开始，并核对LevelSecret02后续分支；Level09a与Level13跳过教程后的正文另行接续。当前完整资源组不等同于整条教程路线已完成。
