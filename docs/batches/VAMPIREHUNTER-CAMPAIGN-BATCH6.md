# 钢铁杀手之谜第6批：困境中的骑士与红堡拜访

2026-12-01。本批新增205条：正文171条、独立对白34条（五个新组）。主战役累计2,044/3,972条（51.5%）：正文1,228/2,197、对白816/1,775，共104组。650条扩展关卡仍单列，条目覆盖率不等于全文字数或游戏内验证进度。

## 完整范围

六个完整节点：LevelKnightInDistress01–03、LevelKnightInDistressRedCastle01–03。包括林中遭遇、战前对白、兽人战及两项任务、战后邀约、红堡拜访、家庭对白和恶魔语线索。

五个新对白组：V21_BlackOrc_death、V21_Percival_damage、V21_Percival_death、VXX_Angela_damage3、VXX_Nazell_damage3。另核对三个已有组VXX_Angela_impatient、VXX_Franky_damage、VXX_Clue_gain，共12条；八组总计46条，仅34条计入新增。

下一步建议接森林宝藏（LevelForestTreasure）及关联对白。教会后续和其他头目路线另行推进。

## 术语与语气

沿用珀西瓦尔爵士、贝尔卡拉、卡拉、威廉国王、安吉拉、纳泽尔及红堡 (Red Castle)。地图标签为困境中的骑士 (Knight in Distress)。叙述中的冥界 (Underworld)、人类王国 (Human Kingdom) 保留原文括号。

Dal'Atos暂译达尔阿托斯，简称阿托斯；Bel'Bexi暂译贝尔贝克茜，简称贝克茜。tiefling暂用提夫林，Beelzebubs用别西卜，保留原文低阶／高阶方言的说法，不额外解释其种族谱系。pit snails暂译地穴蜗牛，firetoss按孩子玩的扔火球游戏表达，不登记为正式技能。骑士钉锤、魅魔、兽人和地精沿用正文术语。

骑士的自夸保持郑重而滑稽的口吻，安吉拉以挖苦回应。Sir Brags-a-Lot译为吹牛爵士，smell-caster译为臭气法师，均为戏称。保留纳泽尔被打断的自我介绍，以及贝尔卡拉将一百金币改口为十枚的玩笑，不增添奖励提示。

## 原始资源与脚本核对

- 两份英文参考逐字节匹配游戏归档；六个节点与八组对白的可翻译字段完全对应XML。LevelKnightInDistress02的内部战斗摘要不在英文properties中，明确排除。无纯图片索引或对白trigger-ref，保留三个ignore-dead标记。
- V21_Knight_In_Distress.brd含五处精确序列化组名：黑兽人死亡组三处、珀西瓦尔受伤和死亡组各一处。安吉拉与纳泽尔第三受伤变体、弗兰基受伤、安吉拉第32回合不耐烦对白的初始化命令均已核对。
- 入口由已译LevelGrogan06开放；六个新节点完整接到红堡结尾。未来LevelChurchReturn06会锁定林中入口和红堡入口，这两条外部命令已检查，但该节点正文不属于本批覆盖。
- 第一项任务检查兽人种族计数为零，并使用`(parseInt(${battle-turn-number})||0)LESS_EQUAL_8`，奖励KnightsMaceItem；第二项检查battle-over及第12回合以内，奖励1000金币。中文分别写第8／12回合结束前，未改脚本或简化条件表达式。
- 战斗胜利依次给予80经验、执行`remove-units Percival false`并进入邀约页；失败使用动态`${defeat-level-name}`。V21_Percival_death虽以death命名，原文说闭目养神；保持键名及含义，不自行写成阵亡，也不把战后拜访推断为招募或复活机制。
- 红堡结尾只设置DemonicTongue线索计数1、播放已有线索提示并返回世界地图。对白中一百／十枚金币的提议没有相应给钱命令，保留其对白性质。没有额外选择按钮或奖励分支。

## 验证与交付

构建、`inspection/check_vampirehunter_batch6.py --game <game-directory>`和战役依赖检查通过。29份运行时文件共18,686条（含元数据）；Java Properties解码、四种字体样式及引擎NBSP／项目符号检查通过。只排除650条扩展键的派生参考显示主战役尚余1,928条英文回退：正文969、对白959。

三个物品仓库夹具仍为497/500像素、面板590×467。此前1,839条逐值保留；其他95份可编辑properties和27份运行时properties逐字节不变。新增内容保留HTML标签顺序、占位符及换行标记；差异和新文件空白检查通过。详见`inspection/vampirehunter-batch6-validation.json`及XML报告。

简介更新为51.5%，日期保持2026-12-01，共3,352 UTF-8字节；保留双语表格和纯百分比进度列，不添加剧情细节。

本批未同步模组、提交、推送或上传。第5–6批待同步；本地安装仍为2026-11-26格罗甘第4批：29份运行时文件／18,216条，钢铁杀手之谜39.6%，安装简介3,351字节。游戏内测试继续暂缓。
