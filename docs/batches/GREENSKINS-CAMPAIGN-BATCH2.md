# 绿皮战役第2批：剩余正文与对白全部完成

2026-11-26。完成《The Horde / 部落》剩余522条：关卡正文新增327条、独立对白新增195条。累计624/624条（100%），其中正文383/383、对白241/241（45组）。条目包含姓名、提示和整页叙事，不等同字数或整部游戏完成度。

## 范围

补齐归乡与拉兹希尔冲突、赫尔加入、矮人矿场、完整迷宫与塔兹分支、法师与恶魔、暗影氏族与沼泽女巫、亡灵、夺回酋长之位、威文城堡日战／夜战／地牢、邪教徒与冰原、屠龙及最终战、结局。失败支线包括矮人酒馆、暗影氏族人类刺客与核爆地精工兵；首批棋盘支线保持原译。

补齐34组独立对白，包括全部剩余战斗反应、基地开放、竞技场、迷宫与龙穴提示、工兵自爆、奴隶市场与评价请求。既有102条逐值保留；其他90份可编辑properties和22份运行时properties逐字节保留。没有修改游戏脚本或其他战役译文。

## 原始资源与分支检查

- 两份英文properties均逐字节匹配本机aof2-greenskins.zip，全部624条与XML字段匹配；无源文件独有内容键。检查104个主战役节点：84个有内容、18个无文本商店、两个无独立内容键的隐藏战斗。24个只在XML出现的内部战斗摘要明确排除。
- 45份对白XML、五个纯图片索引、三个ignore-focus／ignore-dead标记、23张战场中的60个序列化对白名称字符串均已核对。名称引用不证明运行触发。
- 检查31个主线／迷宫选择、30项战斗任务及全部命令与条件。24项限时任务按LESS_EQUAL条件写作“第N回合结束前”。每项条件、奖励、选择出口均见完整XML报告。
- LevelClan02b胜败都会恢复缓存部队并前往LevelClan03，失败额外授予失败成就；沿用“预设为败局”的提示，不宣称绝对无法获胜。赫尔在LevelClan04加入；塔兹通过迷宫胜利结果加入。迷宫中的随机目的地`goto *`及动态失败目的地保持原脚本。
- 城堡白天进攻可继续地牢或跳过；夜袭胜利直接进入结果页，失败进入人类刺客支线。矮人矿场失败通往酒馆，酒馆胜利返回LevelDwarvenMines05。相关奖励与招募命令均记录，未修改。
- 最终章先缓存并移除赫尔、萨满和术士，屠龙胜利后恢复。后续骑士战失败开启核爆地精分支，该隐藏战斗胜败均进入结局；普通末战胜利进入同一结局。结局保留ask-for-review、win-game false及返回地图命令。
- 同档greenskins-base.xml的两条随机战斗命令调用GXX_BrawlArena_battle，奴隶市场调用GXX_SlaveMarket_select。对白中的三个trigger-ref分别对应出售、重新选择、返回村落；既有通用文本已覆盖这些选项，不重复计入本战役。

## 原文问题与译法

- TXT-016：矿场奖励标签写2x Gold Bar，命令只有一个GoldBarItem；中文按命令写1块金锭。亡灵仆从任务标签写第8回合，条件实际为LESS_EQUAL_10，中文采用第10回合结束前。
- TXT-017：屠龙任务写Dragon Teeth Sword，实际奖励DragonTeethItem，沿用正文物品名龙牙，不误作另一件DragonSwordItem／巨龙之剑。
- REP-012：G04_Razhir_damage、G10_Razhir_death、GXX_Please_review_us未找到明确调用；GXX_SlaveMarket_gain的调用在XML注释中停用，注释说明引擎已有金币提示。四组保留完整翻译，未添加触发或别名，也未解决历史亡灵评价加载警告。
- Hurl＝赫尔、Razhir＝拉兹希尔、Dathnog＝达斯诺格、Sir Thomas＝托马斯爵士；Taz沿用塔兹。Stuhard／Stuharg／Sturharg统一斯图哈尔，延续TXT-015。兽人对白保持简短直接和名字自称；普通叙事自然行文。
- Wyverncastle采用用户地点表的威文城堡 (Wyverncastle)，Iceland／Icelands分别保留原英文。地图节点、兽人村落 (Orcs Village) 和斗殴竞技场 (Brawl Arena) 均保留双语。

## 验证与交付状态

`build_translation.py`、`inspection/check_greenskins_complete.py --game <game-directory>`、游戏Java运行时的CheckPilot与CheckInventoryLayout均通过。仓库24份运行时properties共12,912条（含元数据），绿皮两份英文源缺键回退为零；四种字体样式及引擎符号覆盖通过。三个物品仓库夹具均为所需高度497/500像素、面板590×467。自动检查不代替游戏内排版和触发测试。

简介只将《部落》进度更新为100%，保留双语战役表格与纯百分比进度，3,347 UTF-8字节，低于7,999字节限制，无新增剧情细节。

本批与恶魔完成版尚未安装，本地模组仍是人类战役完成时的20份运行时资源／11,391条与3,342字节简介。本轮未提交、推送GitHub、上传Steam或进行游戏内测试。详见`inspection/greenskins-complete-xml-validation.json`与`inspection/greenskins-completion-validation.json`。绿皮源文件已无剩余缺键，下一战役按用户安排推进。
