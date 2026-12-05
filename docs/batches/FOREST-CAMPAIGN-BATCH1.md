# 森林战役第1批：森林序章、竞技场与逃脱出口

2026-11-26。开始《Nature of the Monster / 怪物的本性》，完成165/2,086条（7.9%）：关卡正文113/1,266、独立对白52/820。计数包含姓名、提示和整页叙事，不代表字数或整个游戏的完成度。

## 完整组范围

13个关卡组：LevelForest01–03、LevelArena01–08、LevelEscape01、LevelDefeatArena，另含战役标题与简介。涵盖正常／跳过序章选择、森林战斗与结果、三场开场竞技场战斗、两次提前逃脱选择、逃脱结果页和竞技场失败页。

11组独立对白：F01_Dryad_damage、F01_Footman_panic、F01_Knight_damage、F01_WaspNest_damage；F02_BalvarOrNairiOrHydra_death、F02_Balvar_damage、F02_Balvar_panic、F02_Barbarian_death；FXX_Balvar_panic、FXX_Slurpy_death、FXX_Ted_death。后三组由战斗初始化命令引用，提前补齐整个组；不据此宣称泰德或斯勒皮已在开场加入。

开场旁白保留神秘法师第一人称、冷酷而自负的语气。奈丽和巴尔瓦的争执、讽刺与药剂影响按上下文翻译，不将旁白改为第三人称。沿用奈丽、卡莉、巴尔瓦、阿齐尔领主、加拉德爵士，以及林妖、蛛人、恐熊、吸血多头蛇。竞技场Announcer采用正文统一角色名播报员。Ted＝泰德、Slurpy＝斯勒皮暂定音译。地点写作林妖森林 (Dryads Forest)、竞技场 (Arena)。

## 原始脚本核对

- 两份英文properties逐字节匹配本机aof3-forest.zip。本批全部内容字段匹配XML；四条仅在XML存在的内部战斗摘要排除。一个纯图片索引和八个ignore-focus标记保留。
- 正常序章建立卡莉、恐熊、两名林妖和四名幼树人，关联两处F01_Dryad_damage，再进入森林战斗。森林战斗胜败均进入LevelForest03；胜利另清空资金并授予成就。固定叙事仍按原文描述，不改写胜败故事。
- 跳过序章建立巴尔瓦与奈丽，给予原脚本资历／物品／经验及1500金币，直接开放LevelPlains01。该目的地属于后续正文，未计作本批覆盖。
- LevelArena01清除原队伍并建立两名主角。首两场竞技场战斗失败进入LevelDefeatArena并结束游戏；两次中间选择可继续比赛或直接逃脱。第三场吸血多头蛇战的胜败都进入LevelEscape01，再开放LevelEscape02。
- 原文“unwinnable”提示采用既有“预设为败局”表述；保留军队恢复提示，但当前胜败命令没有显式缓存恢复，恢复机制仍未运行验证，不宣称实际可胜或恢复机制已确认。
- 四张战场共10个序列化对白名称字符串通过检查；六个选择及所有出口、初始化命令已记录。没有本批专属限时战斗任务。
- LevelArena07先给巴尔瓦设置F02_Balvar_panic，LevelArena08初始化又设置FXX_Balvar_panic。两组均保留翻译；替换还是并存尚未确认，见REP-013。

## 验证与交付

构建、`inspection/check_forest_batch1.py --game <game-directory>`、游戏Java运行时的CheckPilot和CheckInventoryLayout均通过。26份运行时文件共13,081条（含元数据），四种字体样式及引擎符号覆盖通过；剩余1,921条森林战役英文回退也检查了字体。三个物品仓库夹具均为所需高度497/500像素、面板590×467。原有92份可编辑properties与24份运行时properties逐字节保留，`git diff --check`通过。

公开简介只将本战役进度从0%改为7.9%，保留双语表格、纯百分比进度与无剧透内容，当前3,349 UTF-8字节。没有同步模组、提交、推送或上传；游戏内测试继续暂缓。本地模组仍是人类完成版20份运行时文件／11,391条。见`inspection/forest-batch1-validation.json`与`inspection/forest-batch1-xml-validation.json`。

下一批从LevelEscape02开始，连同下水道战斗、分支选择、相应结果与F03及后续对白完整推进。后期竞技场重返内容和额外F02组、两个扩展入口仍在本战役待译范围；已完成的通用与扩展资源不重复计数。
