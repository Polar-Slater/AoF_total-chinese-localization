# 鼠人之日第9批：国王赎金

2026-12-01。本批新增110条：正文72条、独立对白38条／六个新组。累计2,115/3,710条（57.0%），正文1,578/2,420、对白537/1,290（70组）。此前2,005条逐值保留；616条扩展关卡仍单列。

## 范围与译文

完整覆盖LevelDarkCastleKingsRansom01a–01g的委托、车队伏击、追逐、爱德华对白、土元素战斗和结果。新增R17_EarthElemental_damage、R17_EarthElemental_death、R17_Indulf_turn、R17_Paladin_damage、R17_Paladin_death、RXX_Indulf_story2。已有RXX_Indulf_damage2、RXX_Indulf_impatient、RXX_Lexa_damage2共30条复核，不重复计数。

Ransom!译为赎金！ (Ransom!)，Dark Castle沿用黑暗城堡 (Dark Castle)。威廉国王、爱德华爵士、奈丽和“小骑士”称呼保持一致，House of Blackhearts译为黑心家族。保留因杜尔夫复仇未遂的恼怒、莱克莎对家世的好奇，以及他对血统和小胡子的夸耀。

## 静态核对

- 两份英文参考与当前游戏归档逐字节一致。七个关卡节点、九份独立对白XML字段完全匹配；两条不在英文properties中的内部战斗摘要排除。保留爱德华召唤场景的conversations.6及家族纹章对白的conversations.2图片索引，无额外对白旗标或选择。
- R17_Mountain_Road_I.brd包含圣骑士受伤／死亡组各一处精确序列化名称；R17_Mountain_Road_II.brd包含土元素受伤组三处、死亡组两处。其余四组由XML命令引用。
- 两场战斗均赋予既有damage2反应；第一场第4回合使用R17_Indulf_turn，第二场第20回合使用RXX_Indulf_impatient。
- 据点02的on-select-23一次性进入委托；委托开放01b后回据点。01b锁定当前地图入口并进入01c，胜后依次经过01d、01e、01f、01g。两场失败均使用动态defeat-level-name，未新增或修改固定失败页。
- 第一场的抗魔滴剂任务检查Priests种族数量为零、回合数LESS_EQUAL_8；魔法水晶任务检查mage类型数量为零、LESS_EQUAL_6。第二场烈焰之剑任务检查battle-over且LESS_EQUAL_8；圣殿骑士之盾要求battle-over且盟军死亡数为零。三个截止回合均含指定回合。
- 烈焰之剑原标签写Win battle，脚本只有battle-over和回合判断，没有显式胜方条件。保留“赢得战斗”的原意，不据此推断失败也能获奖；失败处理和触发顺序尚未实测。
- 第二战场确有EarthQuakeGlobal类。提示忠实保留“直到所有元素被消灭”，但序列化名称扫描不证明地震结束条件或实际持续时间。
- 结果页描述绑架失败，但来自第二场战斗的on-win出口，两者并不矛盾。结果固定给2000金币、任务计数加1、播放RXX_Indulf_story2、解锁BlackheartCrestAchievement，再回世界地图。没有国王交付、赎金选择或玩家可选的绑架成功分支，不补造此类文本。

详见`../../inspection/ratmen-batch9-xml-validation.json`。本批未发现需新增登记的明确运行故障；上述条件边界和验证限制保留在批次记录中。静态检查不证明实际奖励、对白顺序、地震表现或排版。

## 验证和状态

构建、批次审计及战役依赖检查通过。31份运行时文件／22,733条（含元数据），主战役英文回退剩余1,595条（正文842、对白753），扩展键没有重复。

此前2,005条鼠人译文逐值保留，97份其他可编辑properties与29份其他运行时properties逐字节不变。HTML顺序、占位符、=BR=、ASCII转义、Java解码、四种字体和引擎符号检查通过。三个物品仓库夹具均为497/500像素、面板590×467。git diff --check与新文件空白检查通过，见`../../inspection/ratmen-batch9-validation.json`。

简介只将鼠人进度更新为57.0%，保留双语表格、纯百分比进度列和无剧透内容，共3,354 UTF-8字节。鼠人第1–9批尚未安装；本地仍为钢铁杀手之谜完成版，29份运行时资源／20,614条，安装简介3,350字节。未提交、推送或上传，游戏内测试暂缓。下一批可继续矮人要塞投毒任务。
