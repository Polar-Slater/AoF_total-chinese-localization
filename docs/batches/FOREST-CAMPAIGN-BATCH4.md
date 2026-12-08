# 森林战役第4批：资源全文完成

2026-11-26。按用户要求补齐《Nature of the Monster / 怪物的本性》剩余878条：正文532条、独立对白346条。累计2,086/2,086条（100%），其中正文1,266/1,266，独立对白820/820，共104组。百分比表示两份资源文件的内容条目覆盖，不表示字数、全游戏或所有动态文本完成度。

## 本批范围

新增37个正文组、41个独立对白组，涉及43个XML节点。正文包括LevelStonehenge01–02、LevelBloodMoon01–03、LevelCity01–04的昼夜分支、LevelMagesGuild01–05、LevelTheGoodEnd01–03、LevelZellanLab01–04、LevelTheBadEnd01–03、LevelArenaExtra01–06及06b、LevelVolcano01–04、LevelSecretBlackMonolith01、剩余失败页，以及LevelElementalist01和LevelWerewolf01扩展入口。无正文的商店节点只核对脚本，不增加内容条目。

独立对白补齐竞技场重返所用的F02组、后半段F16–F20及F22组，以及基地开放、玫瑰、自然之泉、共享地点入场、献祭、泰德与评价等FXX组。准确组和键见`translation/campaign-coverage.json`与`inspection/forest-complete-xml-validation.json`。已有通用及扩展资源不重复计数。

泽兰的第一人称旁白与其死后继任者的旁白按各自语境处理。人物之间的讥讽、暴力描写、浪漫误会及结局反差忠实保留，不依据内部GoodEnd／BadEnd键名重写剧情。地名附原始英文，原商品名与Pigada Kedavra咒语保留。人名、单位和物品沿用术语表；新增暂定译名另行记录。

## 原始资源与分支核对

- 两份英文properties逐字节匹配本机aof3-forest.zip；所有内容键均匹配原XML，没有仅源文件键或字段差异。126个XML节点中，102个有正文、22个是无正文商店，另有一个无正文战斗节点和一个隐藏世界地图节点。36条内部战斗摘要及隐藏节点位置名共37项排除。
- 全部104组对白XML、八个纯图片索引和26个对白标记已核对。36张战场检出197个精确序列化对白名称字符串，计数不等于实际触发次数。对白内没有附加命令或trigger-ref。
- 25项主战役选择、44项战斗任务均记录原条件与命令。41项限时任务采用LESS_EQUAL的包含指定回合语义；本批新增13项任务的奖励数量与命令一致。
- 城门白天与夜间进攻各有完整开场、任务和结果，夜间潜行提示保留先部署奈丽部队、避免靠近沉睡敌人的要求。
- 法师公会战初始化把forestcampaign-cathedral-available设为no。战场数据包含SetVariableOnControl属性及该变量的yes值；胜利出口先按变量进入LevelMagesGuild04，否则进入LevelMagesGuild05。两套对白完整翻译，不把未俘获法师的路线遗漏。
- LevelMagesGuild04可选教堂结局或继续追击泽兰；LevelMagesGuild05直接继续追击。追击路线在LevelZellanLab01移除奈丽，并分别缓存队伍、泰德与阿齐尔。实验室后两条结局的旁白、对白及后续地图提示完整保留。两个最终节点均执行ask-for-review、win-game false和goto-world-map；不据此宣称所有后续游玩行为已实测。
- 竞技场最后一战根据己方是否存在dwarflord进入LevelArenaExtra06b俘虏分支，不能简单按阿齐尔死亡判断。该分支恢复队伍缓存并给予EndlessPurseItem；另一胜利出口给予1000金币并恢复缓存。两条出口及相关F02／F19对白均保留。
- 元素使与血与月入口的四个选项已核对：原Steam商店地址不变，打开网页或稍后再来后均返回地图；入口翻译不增加独立扩展统计。

## 基地、补充对白与已知限制

森林基地仍属于通用资源：核对其31个既有字段及12个选项（含两个调试选项），未更改或重复计数。巨石阵开放、自然之泉及共享地点调用均有中文资源。自然之泉命令每次对各单位移除一处重伤，故补充对白从宽泛的“全部治愈”改为“每个受伤单位的一处重伤已治愈”，保留次日可用提示，见TXT-019。

主战役命令／战场未直接引用的八组中，五组在活动共享XML中找到名称，两组玫瑰对白在生产类文件中找到名称。仅FXX_Please_review_us尚未找到明确的字面名称引用，但两个结局都有ask-for-review命令，可能由引擎动态构造；完整译文与原键保留，见REP-014。静态搜索不能证明对白无效，也不能解决既有亡灵评价警告。

## 验证与交付

构建与`inspection/check_forest_complete.py --game <game-directory>`通过。游戏Java运行时CheckPilot通过15,002条Properties解码、四种字体样式和引擎符号检查，两份森林资源均无缺键英文回退。CheckInventoryLayout三个夹具均保持所需高度497/500、面板590×467。原有1,208条森林译文逐值保留，其他92份可编辑properties和24份运行时properties逐字节保留；`git diff --check`通过。

当前仓库26份运行时文件／15,002条（含元数据）。公开简介只将本战役进度从57.9%改为100%，保留双语表格、纯百分比进度和无剧透内容，当前3,349 UTF-8字节。进度记录、术语、变更日志和问题记录已更新。详见`inspection/forest-completion-validation.json`及`inspection/forest-complete-xml-validation.json`。

没有同步模组、提交、推送或上传；游戏内测试继续暂缓。本地模组仍为人类完成版20份运行时文件／11,391条，森林、绿皮和恶魔更新尚未安装。两份森林战役源文件已无待译键；后续战役按用户安排推进。
