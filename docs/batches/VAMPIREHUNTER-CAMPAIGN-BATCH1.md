# 钢铁杀手之谜第1批：序章、首次狩猎与海族基地

2026-11-26。开始《Mystery of the Iron Killer / 钢铁杀手之谜》主线，本批新增388条：关卡正文314条，独立对白74条。加上此前《风暴山》依赖批次的18条反应对白，主战役累计406/3,972条（10.2%）。正文314/2,197；对白92/1,775，共18组。

## 计数与命名空间

完整英文关卡文件有2,847条内容，其中LevelZombieFranky的114条与LevelNewSeaPeople的536条已经分别计入《维克多的实验》《风暴山》。本主战役分母排除这650条，剩2,197条；加上1,775条主战役对白，共3,972条。此前1.0%仅指18/1,775的对白文件比例，不能与本批整体比例直接比较。所有条数均排除元数据，不代表字数或全游戏进度。

新增`translation/vampirehuntercampaign-zh.properties`，扩展原有同名对白文件。两个已完成扩展仍使用各自文件与原vampirehuntercampaign命名空间，不复制其键。覆盖声明新增`separate_expansion_resources`；构建逐键核对扩展参考与原始主战役源一致，拒绝范围重叠，并在报告中保留原始分母及单列扩展数量。其他战役的统计口径不变。

## 完整范围

19个完整关卡节点：LevelCoastVillage01–04、LevelHighPriest01–02、LevelVampireCrypt01–05（含03b）、LevelWolfAmbush01–03、LevelHolyChurch01／01b／02、LevelDefeat，另含标题与简介。

新增14组完整对白：V01_Bowman_activation、V01_Footman_damage、V01_Footman_death、V01_Peasant_death、V02_RoyalGuard_damage、V02_Skeleton_death、V02_Zombie_death、V03_Vampire_damage、V03_Zombie_damage、V03_Zombie_death、V04_Wolf_damage、V04_Wolf_death、VXX_Nazell_info、VXX_SeaPeopleBase_unlocked。已有四组VXX受伤／催促反应共18条保持原值，仍计入主战役而非扩展。

人物沿用安吉拉、纳泽尔、冈瑟、乔纳特神父；保持安吉拉尖锐的调侃与纳泽尔学者式措辞。韦斯特林 (Westlyn) 沿用既有地名；米利森特大教堂 (Millicent Cathedral) 暂定。娜迦的拖长嘶声适度表现，不在每个字间堆叠拟声。

## 脚本与分支检查

- 两份原英文参考逐字节匹配aof4-vampirehunter.zip；本批全部内容字段匹配XML，没有源文件独有键或需排除的内部字段。保留一个纯图片索引及六个对白标记，HTML、占位符和换行结构通过构建检查。
- 序章的正常路线建立海族部队；跳过路线给予1220金币、安吉拉与护卫，直接进入LevelVampireCrypt05。三个仅调试模式可见的小游戏选项也完整翻译，并继续使用已译通用对话。
- 海滨袭击的胜败都进入LevelCoastVillage04固定叙事；失败额外授予战败成就。保留原故事，不据此推断运行时难度或死亡机制。
- 授职对话的500金币谈判原样保留；初始化命令是give-gold 731，这还可能承担开场资金配置，不擅自将其视作同一笔赏金或修改数字。
- LevelVampireCrypt03b更换安吉拉装备后进入吸血鬼战，白银手枪提示与实际SilverPistolItem命令一致。墓穴战后建立纳泽尔，并播放其法师说明。
- 狼群两项任务分别要求第8／6回合结束前获胜，对应两份治疗药液和沼泽钉锤。两个条件均使用LESS_EQUAL，含指定回合。
- 返回教会后清除tutorial、移除DisableCapture、移除非英雄单位，开放海族基地并播放新对白；皇家卫士离队提示有脚本依据。基地入口的16条既有通用字段已核对，不重复计数。
- 四张战场含23个精确序列化对白名称字符串；所有本批独立对白都有战场或命令引用。五项选择、两项任务、所有初始化与出口命令记录于XML报告。普通失败使用动态`${defeat-level-name}`，本批补齐LevelDefeat，但不据静态检查认定每个运行场景的变量值。
- 后续LevelGraveRobbers01、LevelGroganRoadBandits01与LevelBrassShieldInn01已开放，但不在本批范围。下一批建议先完成盗墓贼支线及关联对白，再接酒馆调查；不要只翻译酒馆菜单而遗漏所调用的选择与结果。

## 验证与交付

构建、`inspection/check_vampirehunter_batch1.py --game <game-directory>`、原风暴山依赖检查及八个扩展XML检查通过。Java Properties解码当前29份运行时文件／17,048条（含元数据），四种字体样式与引擎符号通过；物品仓库三个夹具仍为497/500像素、面板590×467。

CheckPilot若直接读取未拆分的原英文关卡参考，会报告4,216个按文件匹配的回退键，其中650条其实位于已译扩展文件。另用本地派生参考仅排除这650个已核对键后，主战役剩余回退为3,566条：正文1,883、对白1,683。原始参考不改动，派生参考不入Git；命名空间重复检查继续通过。

其他95份可编辑properties和27份运行时properties逐字节保留，既有18条主战役反应逐值保留。简介只将本战役行更新为10.2%，仍为双语战役表格和纯百分比、无剧透，当前3,352 UTF-8字节。`git diff --check`及新文件空白检查通过，详见`inspection/vampirehunter-batch1-validation.json`和`inspection/vampirehunter-batch1-xml-validation.json`。

未同步模组、提交、推送或上传；游戏内测试继续暂缓。安装仍为人类完成版20份运行时文件／11,391条；此前安装的18条VXX反应仍在，该批新正文与对白尚未安装。
