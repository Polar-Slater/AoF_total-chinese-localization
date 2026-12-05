# 鼠人之日第5批：鹰身女妖巢穴

2026-12-01。本批新增70条：正文62条、独立对白8条／两个新组。累计1,358/3,710条（36.6%），正文953/2,420、对白405/1,290（47组）。此前1,288条逐值保留；616条扩展关卡仍单列。

完整覆盖LevelSorodonRatmenHarpyNest01a–01d的委托、巢穴探索、战斗与结果，以及R09_BlackSpider_death、R09_Harpy_death两组反应。RXX_Indulf_damage、RXX_Lexa_damage、RXX_Indulf_impatient和RXX_Indulf_story共40条作为既有依赖复核，不重复计数。

## 译文和范围

Harpies!沿用鹰身女妖来袭！ (Harpies!)，Sorodon沿用索罗顿 (Sorodon)，Black Spider为黑蜘蛛。白须称鹰身女妖为lady-birdies，译作“女人鸟儿”，保留与正式名称之间的区别；lady-thing仍为“女人玩意儿”。保留鼠人抱怨害兽的反讽、尖叫与驱逐笑话，不根据键名编造对白。蜘蛛任务按整个Spiders种族翻译，不缩窄为黑蜘蛛。

## 静态核对

- 两份英文参考与本地游戏归档逐字节一致；四个节点、六份独立对白XML的资源字段完整匹配。一条不在英文properties中的内部战斗摘要排除。没有额外选择、图片索引或特殊对白旗标。
- R09_Harpy_Nest.brd含两个精确序列化组名，分别为黑蜘蛛与鹰身女妖死亡反应；其余四组均由原命令引用。
- 结盟结果LevelSorodonSewersRatmen03开放该可选入口。任务按a→b→c→d衔接，开场保留lock-level *，战胜进入结果，失败使用原动态defeat-level-name。没有新增后续解锁节点。
- 初始化保留两位英雄受伤反应，以及第16回合给Indulf设置RXX_Indulf_impatient的命令。
- 第一项任务检查第8回合以内敌方Spiders种族数量为零，奖励三个AntidotePotionItem，中文为“3瓶解毒剂：在第8回合结束前消灭所有蜘蛛”。
- 第二项任务检查战斗结束且盟军死亡数量为零，给予500金币；结果页另有固定500金币命令，然后播放已有RXX_Indulf_story并返回地图。两笔命令分别记录，不将条件奖励写成固定收入，也不声称实际累计发放已测试。

详见`../../inspection/ratmen-batch5-xml-validation.json`。本批未发现需新增登记的明确资源差异；静态检查不证明运行触发、战斗结果或排版。

## 验证和状态

构建、`inspection/check_ratmen_batch5.py --game <game-directory>`及战役依赖检查通过。31份运行时文件／21,976条（含元数据）；主战役英文回退剩余2,352条（正文1,467、对白885）。扩展键没有重复。

此前1,288条鼠人译文逐值保留，97份其他可编辑properties与29份其他运行时properties逐字节不变。占位符、HTML顺序、=BR=、ASCII转义、Java解码与四种字体样式检查通过。三个物品仓库夹具均为497/500像素、面板590×467。git diff --check和新文件空白检查通过，见`../../inspection/ratmen-batch5-validation.json`。

简介只将鼠人进度改为36.6%，保持双语表格、纯百分比进度列和无剧透内容，共3,354 UTF-8字节。鼠人第1–5批尚未安装；本地仍为钢铁杀手之谜完成版，29份运行时资源／20,614条，安装简介3,350字节。未提交、推送或上传，游戏内测试继续暂缓。下一批可进入LevelSorodonBurglary01a及后续盗窃主线。
