# 钢铁杀手之谜第3批：亚兹古特支线

2026-11-26。本批新增298条：正文176条、独立对白122条（16个新组）。主战役累计1,033/3,972条（26.0%），正文547/2,197、对白486/1,775，共56组。650条已单列扩展关卡保持原有归属。

## 完整范围

13个关卡节点：LevelYazgut01–03、LevelYazgutSwampMonsters01–04、LevelYazgutOrcsFort01–05及LevelDefeatYazgut。包括墓园追踪、沼泽巨兽、堡垒战斗、离开／留下调查两条路线、可选座狼战、线索结果和专用失败页。

新增16组完整对白：V08_Angela_battle、V08_Orc_death、V08_Wight_turn、V09_Nazell_damage、V09_SwampBeast_damage、V09_SwampBeast_death、V10_Angela_damage、V10_GoblinWolfRider_damage、V10_Warg_death、V10_Wolf_damage、V10_Wolf_death、V10_Yazgut_death、VXX_Clue_gain、VXX_IronGolem_damage、VXX_NextClue_info、VXX_OrcsFort_GolemPiece_info。另核对已有四组VXX受伤／催促反应18条，共检查20组140条，不将已有反应重复计入新增量。

LevelYazgut03开放LevelBlacksmithGilrock01，但铁匠铺是独立后续，本批不将它计作已译。酒馆中已有的亚兹古特情报保留原值。下一批可接格罗甘支线与相关矿场调查，并单独核对铁匠铺入口。

## 术语与文风

沿用莫尔巴克墓园 (Morbak Gardens)、黄铜盾旅店 (Brass Shield Inn)、利爪山 (Claw Mountain) 和利爪山脉 (Claw Mountains)，保持英文原始单复数。新地点标签为沼泽追踪 (Swamp Chase)、亚兹古特的堡垒 (Yazgut's Fort)。Yazgut用作地点标签时附英文，人物姓名仍为亚兹古特。

沿用钢铁魔像、沼泽巨兽、座狼、尸妖、骷髅战士、地精狼骑兵、娜迦战士、潜海者、亡灵克星、精灵石和金锭。Hellhammer clan暂译地狱之锤氏族，与地狱之锤格罗甘对应。构装体对白使用简短的指令式措辞；安吉拉继续尖锐调侃，纳泽尔保持学者口吻。吼叫保留非语言性质，不增添剧情信息。

## 脚本和分支核对

- 两份英文参考逐字节匹配原始压缩包。本批内容字段匹配XML，无源文件独有键；四个战斗节点的内部text不在英文properties中，明确排除：LevelYazgut02、LevelYazgutSwampMonsters03、LevelYazgutOrcsFort02、LevelYazgutOrcsFort04。保留两个纯图片索引和六个对白标记。
- 墓园战两项任务分别检查绿皮队伍和亡灵队伍数量为零，且回合数LESS_EQUAL_12；奖励沼泽钉锤和亡灵克星。沼泽巨兽任务检查敌方swampbeast数量为零且LESS_EQUAL_10，奖励精灵石。四项限回合任务均使用包含指定回合的中文措辞。
- 堡垒战两个100金币任务分别检查绿皮队伍先归零或Iron_Killer队伍先归零，另一队仍须存在。保留两项原标签与奖励，不凭战前打赌对白推断实际结算逻辑。
- 堡垒战后两项选择都会将亚兹古特任务状态设为9。离开路线播放VXX_NextClue_info并返回世界地图；调查路线进入座狼战。该战限时任务原条件为battle-over且LESS_EQUAL_12，给予两块金锭；保持原文“赢得战斗”标签，不据静态条件断言失败时的任务评估顺序。
- 调查战胜后，LevelYazgutOrcsFort05在格罗甘任务状态为1时播放VXX_OrcsFort_GolemPiece_info；之后无条件将GolemPiece线索计数设为1并播放VXX_Clue_gain。该条件只限制说明对白，不限制后面的线索记录。
- 墓园失败使用动态`${defeat-level-name}`；另外三场战斗失败均进入LevelDefeatYazgut，授予战败成就并结束游戏，失败页禁止存档。四场胜利分别给予100／80／100／60经验。
- 四张战场共23处精确序列化对白名称引用，另有初始化反应及结果对白调用。全部选定独立组均有本批命令或战场引用；没有对白trigger-ref。完整条件和命令见`inspection/vampirehunter-batch3-xml-validation.json`。
- LevelYazgutSwampMonsters04包含ask-for-review命令，保持不变；此次静态核对不能诊断或解决历史评价对白加载警告。固定战后叙事、触发时序、实际结算和布局仍待运行时验证。

## 验证与交付

构建和`inspection/check_vampirehunter_batch3.py --game <game-directory>`通过。Java Properties解码29份运行时文件／17,675条（含元数据），四种字体样式和引擎NBSP／项目符号检查通过。主战役派生参考只排除此前已核对的650条扩展内容，剩余回退2,939条：正文1,650、对白1,289；原始英文参考未修改。

物品仓库三个夹具保持497/500像素、面板590×467。此前735条译文逐值保留，其他95份可编辑properties和27份运行时properties逐字节不变；新增文本保留原HTML标签顺序、占位符及换行标记。`git diff --check`及本批新文件空白检查通过。详见`inspection/vampirehunter-batch3-validation.json`。

简介将本战役更新为26.0%，保持双语表格和仅百分比的进度列，无剧情细节，共3,352 UTF-8字节。覆盖声明、README、计划、术语和变更记录已更新。

未同步模组、提交、推送或上传。游戏内测试继续暂缓；本地安装仍为人类完成版20份运行时文件／11,391条。
