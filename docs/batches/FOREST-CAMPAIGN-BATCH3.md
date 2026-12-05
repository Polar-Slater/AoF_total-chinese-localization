# 森林战役第3批：亡灵墓穴与腐化森林

2026-11-26。新增156条（正文104、独立对白52），《Nature of the Monster / 怪物的本性》累计1,208/2,086条（57.9%）：正文734/1,266、独立对白474/820，共63组对白。进度按资源内容条目统计，不代表字数或全游戏完成度。

## 本批范围

完整处理LevelUndeadCrypt01–04、LevelCorruptedForest01–04及LevelDefeatCity。九个XML节点中，LevelUndeadCrypt02与LevelCorruptedForest02是没有独立正文的商店，核对其出口但不增加内容条目；其余七个组共104条。

四组对白共52条：F15_GhostDragon_damage、F15_GhostDragon_death、F16_Golem_death、F16_Spider_damage。战斗初始化仍调用已译的FXX_Ted_death、FXX_Slurpy_death、FXX_Balvar_panic，不重复计算。新译内容保留三名主角的互相挖苦、奈丽的调停，以及泽兰冷酷自负的第一人称旁白。

## 原始脚本核对

- 两份英文properties逐字节匹配aof3-forest.zip；本批全部内容字段匹配对应XML。两个内部战斗摘要不进入译文，累计排除25个内部字段。
- LevelUndeadCrypt01清空A缓存、缓存当前队伍并移除非英雄单位，再经商店进入墓穴。战斗胜败均取回并清空A缓存；胜利给予经验和600金币后返回地图，失败授予失败成就并进入LevelUndeadCrypt04撤退页，然后返回地图。保留原提示的三名主角及部队恢复说明，不把静态命令核对当作运行验证。
- LevelCorruptedForest01将英雄奈丽进化为dryadsorceress，中文沿用自然女巫。LevelCorruptedForest04胜利给予经验、600金币，并开放LevelBloodMoon01、LevelCity01、LevelVolcano01；失败进入LevelDefeatCity并结束游戏。
- 两项新任务分别要求第8回合结束前结束战斗、第4回合结束前消灭骷髅法师，条件均为包含指定回合的LESS_EQUAL。奖励命令分别为三个MagicPotionItem和一个SacrificialMaskItem，中文对应3瓶魔力恢复剂与献祭面具。
- 两张新增战场共七个精确序列化对白名称字符串：墓穴两条、腐化森林五条。四组对白均有战场引用；无对白内附加命令或trigger-ref。名称出现次数不等同运行触发次数。
- 地点Undead Crypt采用亡灵墓穴；正文Corrupt Wood采用腐化林地。地图标签原文拼作Corrupted Forrest，中文写作腐化森林 (Corrupted Forrest)，保留原始英文拼写。技术键名GhostDragon不改变角色显示名Dracolich／龙巫妖。

## 累计核对与交付

`inspection/check_forest_batch3.py --game <game-directory>`通过，累计核对83个XML节点（65个内容组）、63组对白、15个选择、31项任务／28个包含截止回合的条件、24张战场／150个对白名称字符串，以及一个纯图片索引和11个对白标记。构建检查键、占位符、HTML、引擎标记及ASCII运行时编码。

CheckPilot通过14,124条Java Properties解码、四种字体样式、引擎符号及878条森林战役英文回退检查。CheckInventoryLayout三个夹具均保持所需高度497/500、面板590×467。原有1,052条森林译文逐值保留，其他92份可编辑properties和24份运行时properties逐字节保留，`git diff --check`通过。

当前仓库26份运行时文件／14,124条（含元数据）。公开简介只将森林战役进度改为57.9%，保持双语名称、纯百分比表格和无剧透内容，仍为3,350 UTF-8字节。进度、术语、变更日志和验证记录已更新；没有同步模组、提交、推送或上传，游戏内测试继续暂缓。本地模组仍为人类完成版20份／11,391条。详见`inspection/forest-batch3-validation.json`和`inspection/forest-batch3-xml-validation.json`。

后续从LevelCity01、LevelVolcano01及LevelBloodMoon01入口继续；LevelStonehenge01和LevelArenaExtra01分支仍待翻译。扩展入口和主战役文本单独计数，不重复计算已完成的扩展资源。
