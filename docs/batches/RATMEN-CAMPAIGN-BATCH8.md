# 鼠人之日第8批：森林清理与服装商人

2026-12-01。本批新增137条：正文87条、独立对白50条／七个新组。累计2,005/3,710条（54.0%），正文1,506/2,420、对白499/1,290（64组）。此前1,868条逐值保留；616条扩展关卡仍单列。

## 范围与译文

完整覆盖LevelDarkCastleForestThinning01a–01d、LevelDarkCastleClothesTrader01a–01d的委托、出发、战斗和结果。新增R15_DryadBlademaster_death、R15_Ent_damage、R16_Gilvak_damage、R16_Gilvak_death、R16_Indulf_turn、RXX_Indulf_damage2、RXX_Lexa_damage2七组。既有RXX_Indulf_impatient共10条复核，不重复计数。

Firewood译为柴火 (Firewood)，Clothes trader译为服装商人 (Clothes trader)，Dark Castle沿用黑暗城堡 (Dark Castle)。Hazel为哈泽尔，Gilvak为吉尔瓦克。保留森林战的平等与园艺笑话、服装行业的黑色幽默、两位水管工的暗示，以及两位主角受伤后的互相挖苦，不额外补写暗示对象。

## 静态核对

- 两份英文参考与游戏归档逐字节一致。八个关卡节点、八份独立对白XML字段完全匹配；两条不在英文properties中的内部战斗摘要排除。无图片索引或新增选择。
- 森林战场含R15_DryadBlademaster_death和R15_Ent_damage各一处精确序列化组名；商路战场含R16_Gilvak_damage和R16_Gilvak_death各一处。其余四组由战斗初始化命令引用。
- 两场初始化均赋予Indulf／Lexa新的damage2反应；森林战第20回合使用已有RXX_Indulf_impatient，商路战第4回合使用R16_Indulf_turn。
- R15_DryadBlademaster_death的首句由Hazel说出，带ignore-dead=true，按原XML保留。没有把键名中的死亡角色当作首句说话者，也不改旗标来强制播放。
- 据点02的21、22选项分别前往两项委托，均限制一次。委托解锁对应01b后回据点；出发页lock-level *并进入战斗，胜利进入01d，失败均使用动态defeat-level-name。
- 森林任务1检查敌方dryadsorceress类型数量为零且回合数LESS_EQUAL_6，给予DiamondItem；任务2检查cavebear类型数量为零且同样包含第6回合，给1000金币。保留原标签的哈泽尔／所有熊称呼，内部记录实际按类型计数，不宣称按姓名或整个熊种族判断。
- 商路任务1检查dwarflord类型数量为零且LESS_EQUAL_5，给予MaulOfStrengthItem；任务2要求战斗结束且盟军死亡数为零，给予GoldBarItem。所有限时标签写“第X回合结束前”。
- 森林结果另固定给1000金币，与限时任务的1000金币为不同命令；商路结果固定给1200金币。两项结果各把ratmen-campaign-darkcastle-missions-counter加1，再返回世界地图。固定报酬不写成条件任务奖励，也不声称实际累计发放已实测。

详见`../../inspection/ratmen-batch8-xml-validation.json`。本批未发现需新增登记的明确资源故障；包含截止回合的标签沿用既定处理方式。静态检查不证明对白触发、奖励实际发放或排版。

## 验证和状态

构建、批次审计和战役依赖检查通过。31份运行时文件／22,623条（含元数据），主战役英文回退剩余1,705条（正文914、对白791），扩展键没有重复。

此前1,868条鼠人译文逐值保留，97份其他可编辑properties与29份其他运行时properties逐字节不变。HTML顺序、占位符、=BR=、ASCII转义、Java解码、四种字体和引擎符号检查通过。三个物品仓库夹具均为497/500像素、面板590×467。git diff --check与新文件空白检查通过，见`../../inspection/ratmen-batch8-validation.json`。

简介只将鼠人进度更新为54.0%，保留双语表格、纯百分比进度列和无剧透内容，共3,354 UTF-8字节。鼠人第1–8批尚未安装；本地仍为钢铁杀手之谜完成版，29份运行时资源／20,614条，安装简介3,350字节。未提交、推送或上传，游戏内测试暂缓。下一批可继续国王赎金任务。
