# 矮人战役第1批：下水道序章、芬与遗失的胸针

2026-11-26。开始《The Legend of Gilrock / 吉尔洛克传奇》，完成248/1,652条（15.0%）：关卡正文188/981、独立对白60/671。原始文件合计1,652条内容；计数不包括元数据，不代表字数或整个游戏的完成度。

## 完整组范围

正文覆盖LevelSewers01–11（含04a／04b／04c和05a／05b）、LevelMageFin01、LevelSewersExtra01–04、LevelDefeatSewers、LevelDefeatNecromancerSewer及LevelDefeat，另含战役标题与简介。共22个XML节点，其中21个有内容，LevelSewersExtra02是无独立文字的商店。

九组独立对白：D01_Rat_panic、D02_RatOrZombie_damage、D02_Slime_damage、D03_Golem_damage、D03_Golem_death、D03_Zombie_damage、D04_ExplosiveBarrel_detonate、D04_Necromancer_death、DXX_Gilrock_damage。前八组在战场数据中有名称引用，最后一组由胸针支线战斗初始化命令调用。

保留矮人向孩子们讲述旧日冒险的叙事口吻，以及醉话、粗口和打趣。吉尔洛克、芬、吉姆利、多林、埃林采用已有译名，凯洛戈暂定音译。地点标签保留英文：下水道 (Sewers)、老朋友 (Old Friend)、遗失的胸针 (Lost Brooch)。

## 原始资源与分支

- 两份英文properties逐字节匹配aof3-dwarves.zip。本批全部内容字段与XML匹配；六条内部战斗摘要排除，一个纯图片索引和15个对白标记保留。
- 正常开场建立埃林、吉姆利、多林并开放LevelSewers02；跳过序章则建立吉尔洛克和三名同伴，给予原脚本装备、经验及1200金币，直接开放LevelMageFin01。两条开场选项与目标均有译文。
- LevelSewers03三条选择分别进入僵尸、史莱姆路线，或给予25经验后跳过战斗。三条路线的叙事页均已译齐，最终汇合到LevelSewers06。吉尔洛克在该节点加入，再进入亡灵与死灵法师战斗。
- LevelSewers09失败进入独立的死灵法师失败页。LevelSewers07失败使用`goto ${defeat-level-name}`；本批补齐通用LevelDefeat文字，但当前XML核对不确认该变量在各运行场景中的最终值。教学期不会永久死亡的原提示和脚本失败页都保留，不擅自改写机制。
- LevelMageFin01清除tutorial变量、移除DisableCapture，并建立芬，开放仓库与酒馆路线。原文关于序章结束后单位可能永久死亡的提示保留，自动检查不替代运行验证。
- 胸针支线LevelSewersExtra01–04由后期LevelTavern07开放。本批提前完整翻译该支线，不表示酒馆主线已经完成。两项任务分别为第7回合结束前结束战斗获得500金币，以及不损失单位获得念珠；条件与奖励命令一致。
- 六张战场共38个精确序列化对白名称字符串通过核对。五个选择、两项任务及相关命令已记录。对白内没有附加命令或trigger-ref；SXX_Defeat_difficulty使用既有通用译文，不重复计数。

## 验证与交付

构建与`inspection/check_dwarves_batch1.py --game <game-directory>`通过。CheckPilot通过15,254条Java Properties解码、四种字体样式、引擎符号及1,404条剩余英文回退检查。CheckInventoryLayout的三个夹具均保持所需高度497/500、面板590×467。

原有94份可编辑properties和26份运行时properties逐字节保留。新增两份运行时文件，当前合计28份／15,254条（含元数据），`git diff --check`通过。简介将本战役更新为15.0%，保持双语表格、纯百分比进度及无剧透内容，当前3,352 UTF-8字节。进度、术语、变更日志和检查记录已更新；见`inspection/dwarves-batch1-validation.json`与`inspection/dwarves-batch1-xml-validation.json`。

没有同步模组、提交、推送或上传，游戏内测试继续暂缓。本地模组仍为人类完成版20份运行时文件／11,391条；矮人、森林、绿皮及恶魔新增内容尚未安装。

下一批从LevelMerchant01及其关联失败支线继续，再处理LevelWarehouse01和LevelTavern01。突变世界地图事件、后续主线、其他可选分支及扩展入口仍待后续翻译。
