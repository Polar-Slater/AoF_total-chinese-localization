# 恶魔战役第1批：竞技场与逃离冥界

2026-11-26。开始《The Demon's Lover / 恶魔的恋人》，新增83条，累计83/889（9.3%）：关卡正文63/487、独立对白20/402。统计包含标题、署名和提示，一篇长故事也只占一条，不等同于字数或整部游戏完成度。

## 覆盖范围

- 14个完整关卡组：LevelArena01–04、LevelTower01–02、LevelTunnels01–03、LevelPortal02–03、LevelHumanRealm01–02及LevelDefeat；另含战役标题和简介。
- 五组独立对白：C01_Yagon_damaged、C01_Yagon_death、C02_Slime_damage、C03_Berserker_damage、C03_Demonologist_damage。
- 包含正常／跳过序章选择、竞技场决斗、地下隧道与高塔两条逃离路线、传送后的共同结果、人界过渡及通用失败剧情。

## 原始脚本核对

`inspection/check_chaos_batch1.py`逐字节比较英文参考与aof2-chaos.zip，并核对本批全部关卡和对白XML字段。四个内部战斗text概要未出现在英文properties中，显式排除；本批没有图片占位或源文件独有内容键。

四个选择的完整命令已检查。正常序章会给予两名指定狂战士并进入LevelArena02；跳过序章仍设置tutorial yes，给予357点直接经验后开放LevelHumanRealm01。保持原逻辑，不把“跳过序章”译成“关闭全部教程”。

两条逃离路线都给予套娃，并各自进入完整战斗与结果页。高塔胜利给予RingOfMagicItem和100点经验；隧道路线先后经历两场战斗。两路会合于LevelPortal03，执行成就、经验、移除非英雄单位及开放人界节点等命令。LevelHumanRealm01给予1500金币，LevelHumanRealm02给予部落项链并开放LevelKnightPercival01。这些脚本内容只记录在内部笔记，公共简介不列奖励或剧情。

四张战场共检出五处序列化对白名称：竞技场两处、隧道两处、传送门I一处；传送门II未检出本战役独立对白名称。名称出现次数不是实际触发次数。C03_Berserker_damage另由LevelPortal02的狂战士受伤命令关联；XML中说话者是Imp，中文按“小恶魔”署名，保留Berserker键和调用。受伤者和发言者可以不同，静态资料不足以认定这是错误。

四个战斗败北出口使用动态变量`${defeat-level-name}`。本批译入LevelDefeat，并确认其调用的SXX_Defeat_difficulty已有通用译文；失败页结束游戏的命令保持原样。未验证引擎在各场战斗实际设置的动态目标。

## 翻译处理

- 沿用贝尔卡拉、卡拉、秘会、冥界、凶魔、炼金工匠、恶魔术士、召唤师、史莱姆及套娃。新增人物暂译扎尔雅贡／雅贡、阿斯塔罗斯；blood lord暂译血契之主。
- Human Realm＝人界 (Human Realm)，Void＝虚空 (Void)，Tower of the Void／Tower of Void均译虚空之塔并保留各句原英文拼写；地名Underworld／underworld同样保留大小写差异。泛称hell仍为地狱。
- LevelArena02正文中的咒语及LevelArena03.conversations.1.text原样保留。咒语混有拉丁式表达、虚构音节和真名，不擅自赋予虚构词含义。后者作为已处理的完整资源条目计入覆盖，不能据此声称每个拉丁字母串都已改为中文。
- Bel'Kara的怒骂、讥讽与逃亡动机保留；未改写角色行为或删去原文情节。欢迎提示中的原游戏商品名Age of Fear: The Chaos Lord保留英文。

## 校验与状态

构建检查键集、占位符次数、HTML标签顺序、=BR=、元数据、命名空间及ASCII Java-properties转义。Java解码22份运行时资源，共11,478条含元数据；本战役剩余806条英文回退（正文424、对白382）。四种字体样式与引擎符号通过；三个物品页夹具均为497/500像素、面板590×467。此前88份可编辑properties及20份运行时properties逐字节保留；`git diff --check`通过。

简介仅将本战役的0%改为9.3%，保留双语名称与纯百分比表格，3,344 UTF-8字节。本批新增两份运行时资源及新版简介尚未同步；本地模组仍为人类战役完成版的20份／11,391条及3,342字节简介。未提交、推送、上传Steam或进行游戏内测试。

后续从LevelKnightPercival01及其战斗／结果、C04关联对白继续。动态英文、实际触发与画面排版仍需后续核实。详见`inspection/chaos-batch1-xml-validation.json`和`inspection/chaos-batch1-validation.json`。
