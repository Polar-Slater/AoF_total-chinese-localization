# 鼠人之日第3批：供水与餐馆任务

2026-12-01。本批新增152条：正文100条、独立对白52条／八个新组。累计1,150/3,710条（31.0%），正文765/2,420、对白385/1,290（42组）。此前998条逐值保留，616条已译扩展关卡继续单列。

## 范围和术语

完整翻译LevelSorodonRatmenWaterSupply01a–01d和LevelSorodonRatmenRestaurantRaid01a–01d，共八个节点，包含委托、出发、战斗任务与结果。

新增对白为R07_ElementalWater_damage／death、R08_DwarfDeathSeeker_damage／death、R08_DwarfWarrior_damage、RXX_Indulf_impatient、RXX_Indulf_story、RXX_RatmenBase_SewerDefense。既有RXX_Indulf_damage与RXX_Lexa_damage共16条作为依赖复核，未重复计数。

Water Supply＝水源 (Water Supply)，Food Raid＝食物劫掠 (Food Raid)。鼠人巢穴的英文大小写按当前句子保留为Ratmen nest或Ratmen Nest；Sorodon沿用索罗顿 (Sorodon)。White Whisker沿用白须；Dwarven Cook＝矮人厨师。钻石、生命精华、防护戒指、火元素、矮人战士及矮人工程师均沿用正文术语，不把ImprovedLifePotionItem的内部类名直译成物品显示名。

lady-thing译为“女人玩意儿”，与前批man-thing／“人类玩意儿”相呼应。保留莱克莎的粗口、鼠人的重复语气和火鸡／许愿骨笑话；源文中的叙事顺序与对白署名不擅自重排。

## 脚本及引用核对

- 两份本地英文参考与安装归档逐字节一致。八个节点和十份独立对白XML的资源字段完整匹配；两个内部战斗摘要不在英文properties中，明确排除。没有额外选项、纯图片索引或特殊对白旗标。
- 两张战场共五处精确序列化对白名称：地下湖两处水元素反应、厨房战三处矮人反应。十组关联对白均有明确命令或战场引用，新增八组、复核既有两组。
- 两条任务线都按a→b→c→d衔接，战斗胜利进入结果，失败使用原动态defeat-level-name。两场均给英雄设置既有受伤反应；RXX_Indulf_impatient分别在地下湖第16回合、厨房第12回合的命令中赋给Indulf。该名称虽然含impatient，实际文本是莱克莎询问亡灵之王麾下往事，按原文翻译，不根据键名编造内容。
- 供水战的500金币任务要求战斗结束且盟军死亡数量为零；另一项为第8回合结束前消灭全部火元素，奖励钻石。供水结果页没有无条件付款命令，不把对白承诺理解成额外固定奖励。
- 厨房战第6回合结束前消灭全部矮人战士奖励生命精华，第4回合结束前消灭矮人工程师奖励防护戒指。三个限时条件均为LESS_EQUAL，中文包含指定回合。
- 供水结果关闭三个等级的鼠人基地，开放LevelSorodonRatmenSewerDefense01a并播放入侵提示；该提示已完整译入。三个基地节点的存在已核对，没有改动共享基地文本。
- 餐馆结果开放LevelSorodonRatmenDairyRaid01a，给予500金币，播放RXX_Indulf_story后返回地图。基地防御与奶场任务均为本批范围外的后续，不把解锁计作任务内容已翻译。

详见`../../inspection/ratmen-batch3-xml-validation.json`。静态命令不证明实际奖励发放、动态失败目标或对白触发时序，本批没有新增已确认的运行故障。

## 验证与交付

构建、`inspection/check_ratmen_batch3.py --game <game-directory>`及战役依赖检查通过。31份运行时资源／21,768条（含元数据）；剩余主战役英文回退2,560条，正文1,655、对白905。616条扩展关卡未重复。

此前998条鼠人译文逐值保留；97份其他可编辑properties、29份其他运行时properties逐字节不变。占位符、HTML标签顺序、=BR=、ASCII转义、Java解码和四种字体样式通过；三个物品仓库夹具均为497/500像素、面板590×467。git diff --check及新增文件空白检查通过，见`../../inspection/ratmen-batch3-validation.json`。

公开简介仅将鼠人进度改为31.0%，保持双语表格和纯百分比进度列，共3,354 UTF-8字节，无任务细节或剧透。鼠人第1–3批尚未安装；本地模组仍为钢铁杀手之谜完成版，29份运行时资源／20,614条，安装简介3,350字节。未提交、推送或上传；游戏内测试继续暂缓。下一批可接下水道防御与奶场任务。
