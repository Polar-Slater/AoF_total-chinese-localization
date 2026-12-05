# 鼠人之日第6批：盗窃主线与黑暗城堡邀请

2026-12-01。本批新增256条：正文216条、独立对白40条／八个新组。累计1,614/3,710条（43.5%），正文1,169/2,420、对白445/1,290（55组）。此前1,358条逐值保留；616条扩展关卡仍单列。

## 范围和译文

完整覆盖LevelSorodonBurglary01a–06的策划选择、庭院伏击、花园巡逻战、卧房战、公爵被俘／死亡结果，以及LevelDarkCastle01隐藏节点调用的邀请对白。14个节点中，12个含英文源键，LevelSorodonBurglary02aShop为无正文调试商店，LevelDarkCastle01只有未纳入properties的技术地图标签。

新增八组：R12_Ballista_death、R12_Pikeman_death、R14_Blademaster_damage、R14_Duke_death、R14_Duke_turn、RXX_DarkCastle_intro、RXX_Vladamir_damage、RXX_Vladamir_turn。RXX_Indulf_damage、RXX_Indulf_impatient、RXX_Indulf_story、RXX_Lexa_damage四组共40条作为既有依赖复核，不重复计数。

Burglars译为夜盗 (Burglars)，Fauntleroy estate译为方特勒罗伊庄园 (Fauntleroy estate)。弗拉达米尔、威尔萨玛夫人、方特勒罗伊公爵沿用既有译名。保留莱克莎编造车夫身份的玩笑、因杜尔夫对报酬的执念，以及吸血鬼品评鲜血的贵族口吻。Night Eye护符统一既有夜之眼名称，Enslave沿用奴役，Regular等级为正规军。

## 静态核对

- 两份英文参考与当前游戏归档逐字节一致；14个节点和12份独立对白XML字段完整匹配。三条内部战斗摘要和一个隐藏技术标签排除。保留LevelSorodonBurglary01b的图片索引0、RXX_DarkCastle_intro的图片索引4，不补造文本键；无额外对白旗标。
- 三张战场共五处精确序列化对白组名：庭院伏击两处、花园巡逻战零处、卧房战三处。花园战通过XML命令赋予弗拉达米尔受伤与第3回合反应；因杜尔夫在第一战第16回合、其余两战第12回合使用既有催促对白。
- 结盟结果LevelSorodonSewersRatmen03开放盗窃入口。策划页保留“改日／准备好了”两个选项；开战分支缓存队伍并移除非英雄，给因杜尔夫两次、莱克莎一次暗影油物品命令，另赋予莱克莎隐身术。伏击胜利后恢复并清空缓存。记录原始命令，不推断重复给物品为故障。
- 庭院任务检查battle-ambush标记，奖励3瓶暗影油；战斗结束且盟军死亡数为零时另给1块金锭。花园战同样的无损条件给3块银锭；敌方法师数量为零且回合数LESS_EQUAL_7时给魔术师法杖，译为“在第7回合结束前消灭法师”。四项任务数量及截止均与命令一致。
- 弗拉达米尔在02a加入，调试商店仅受debug条件控制；花园战胜后移除这名临时英雄。三场失败均保留动态defeat-level-name，不新增固定失败结果。
- 卧房战赋予因杜尔夫奴役，并把ratmencampaign-duke-captured设为no。R14_Bedchamber.brd有一处精确序列化属性SetVariableOnControl,ratmencampaign-duke-captured,yes，与胜后检查同名变量的条件一致。捕获分支进入04a，未捕获进入05a；低生命值提示忠实保留，未凭静态属性推断实际成功率或额外阈值。
- 被俘分支给予DiamondItem、RubyItem、两块GoldBarItem，并解锁DukeFauntleroyAchievement；死亡分支没有这些命令。两条路线汇入06，清除可能被俘的公爵、固定给500金币、解锁隐藏节点、播放已有RXX_Indulf_story后返回地图。死亡反应中的“失去宝藏”是原叙事，不能据此把共用结果页500金币删掉。
- 隐藏LevelDarkCastle01位于0,0，on-day条件为(${random}%7==0)，执行上限一次。它播放邀请、给予暗石手镯、开放LevelDarkCastle01a。不能译成固定等待七天；后者的到访正文留待下一批。

详见`../../inspection/ratmen-batch6-xml-validation.json`。未发现需新增登记的明确资源故障；法师任务的英文before措辞按当前包含截止回合的规则处理。邀请信图片资源保持原样，图片中的文字不属于properties翻译覆盖。静态检查不证明运行触发、奖励、控制效果或画面表现。

## 验证和状态

构建、`inspection/check_ratmen_batch6.py --game <game-directory>`及战役依赖检查通过。31份运行时文件／22,232条（含元数据）；主战役英文回退剩余2,096条（正文1,251、对白845）。扩展键没有重复。

此前1,358条鼠人译文逐值保留，97份其他可编辑properties与29份其他运行时properties逐字节不变。占位符、HTML顺序、=BR=、ASCII转义、Java解码与四种字体样式检查通过。三个物品仓库夹具均为497/500像素、面板590×467。git diff --check和新文件空白检查通过，见`../../inspection/ratmen-batch6-validation.json`。

简介只将鼠人进度改为43.5%，保持双语表格、纯百分比进度列和无剧透内容，共3,354 UTF-8字节。鼠人第1–6批尚未安装；本地仍为钢铁杀手之谜完成版，29份运行时资源／20,614条，安装简介3,350字节。未提交、推送或上传，游戏内测试继续暂缓。下一批可从LevelDarkCastle01a继续黑暗城堡剧情。
