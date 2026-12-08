# 森林战役第2批：下水道、沼泽与地下路线，超过50%

2026-11-26。按用户的50%目标，以完整关卡和对白组为边界完成新增887条（正文517、对白370）。《Nature of the Monster / 怪物的本性》累计1,052/2,086条（50.4%）：正文630/1,266、独立对白422/820。计数是资源内容条目，不是字数或全游戏完成度。

## 完整组范围

累计58个有正文的关卡组与59组独立对白。正文从上一批的LevelEscape01继续，覆盖下水道、平原、沼泽、亡灵祭坛、矮人矿场、地下道路、恶魔陵墓、虫人隧道，推进至LevelUndergroundLake03。LevelSecretSwamp01–02失败支线及LevelDefeatEscape、LevelDefeatUndeadAltar、LevelDefeatUnderground一并补齐。隐藏世界地图节点、无独立资源文字的商店和战斗节点参与依赖核对，不冒计内容条目。

对白覆盖关联F03–F14、F21与FXX_SwampWillow_activation、FXX_Unicorn_exist完整组，保留先前F01／F02／FXX译文。确切键、组、条件和命令见`translation/campaign-coverage.json`与`inspection/forest-batch2-xml-validation.json`。没有复制英文填满未译键，也没有覆盖其他战役工作。

## 脚本与语境核对

- 两份英文properties逐字节匹配aof3-forest.zip；74个XML节点与59份对白XML的本批字段全部对应原始资源，无本批仅源文件键。22条内部战斗摘要及隐藏世界地图节点的内部位置名排除，共23条；一个纯图片索引与11个对白标记保留。
- 15项选择包括初始选择、逃脱分支、帮助兽人或树人、排斥或吸收恶魔，以及虫巢防守／进攻／全灭三条路线。三条虫巢战斗及其各自完整提示、任务和结果均有译文。
- 排斥恶魔进化为driderwarrior，吸收恶魔进化为driderbloodmage；两种选择都按条件给予DemonHeartItem和500金币。莱克莎关于附身的对白仍忠实保留，不依据选项倒改角色发言。
- 29项战斗任务已逐项核对条件与奖励，其中26项限时任务采用LESS_EQUAL的包含指定回合语义，写作“第N回合结束前”。多件奖励分别与命令项目数量相符。Control Nature旧提示改用当前控制植物；Flame Throwers旧标签改用当前矮人工程师，依据见TXT-018。
- LevelSecretSwamp01卸下装备、缓存队伍，再进入LevelSecretSwamp02。后者胜败均恢复缓存、清除缓存、给予经验、播放F21_Items_unequipped并前往LevelSwamp09；胜利额外移除新加入的Lexa。提示保留需要重新装备物品的信息，不宣称运行效果已测试。
- 22张战场检出143个精确序列化对白名称字符串。59组均有命令或战场名称引用，无对白内附加命令／trigger-ref。字符串出现次数不是实际触发次数；相关条件与引擎行为仍未游戏内验证。
- 旁白保留泽兰第一人称及讥讽语气；人名、物品、技能按术语表统一。地名保留中文加原英文。新名称与戏仿用语的暂定译法记录在术语表。

## 覆盖边界

LevelPlains04开放的LevelStonehenge01、LevelSwamp04开放的LevelArenaExtra01，以及LevelInsectoidTunnels07开放的LevelUndeadCrypt01／LevelCorruptedForest01仍是独立待译分支。下一批可从后两条地下路线继续，同时安排巨石阵和后期竞技场。其他后期正文、结局和扩展入口也未计入本批；通用资源及已完成扩展不重复计数。

## 验证与交付

构建与`inspection/check_forest_batch2.py --game <game-directory>`通过。CheckPilot通过Java Properties解码、四种字体样式、引擎符号及1,034条剩余英文回退检查。CheckInventoryLayout的三个夹具均保持所需高度497/500、面板590×467。当前26份运行时文件共13,968条（含元数据）。原有165条森林译文逐值保留，其他92份可编辑properties和24份运行时properties逐字节保留，`git diff --check`通过。

简介仅将本战役百分比7.9%改为50.4%，保留双语战役表格和无剧透内容，当前3,350 UTF-8字节。进度、术语、变更日志和核对记录同步更新。没有同步本地模组、提交、推送或上传；游戏内测试继续暂缓。本地模组仍为人类完成版20份运行时文件／11,391条，森林、绿皮和恶魔新增资源尚未安装。详见`inspection/forest-batch2-validation.json`。
