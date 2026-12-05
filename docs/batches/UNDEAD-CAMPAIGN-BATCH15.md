# 亡灵战役第15批：最终章与尾声

2026-11-26。按用户指定完成Level52b的选项、关联战斗、结果及对白，范围至Level56通关后返回世界地图。以下为内部范围说明；公开简介只更新进度，不公开剧情细节。

新增91条：关卡正文51条，独立对白40条。累计674/732（92.1%），关卡322/344、对白352/388，剩余58条。长篇叙事只计一条；条目覆盖率不是字数或全游戏完成率。

| 资源组 | 新增内容条目 |
| --- | ---: |
| Level52b | 18 |
| Level53 | 21 |
| Level54 | 1 |
| Level55 | 9 |
| Level56 | 2 |
| U14_Fiend_death | 4 |
| U14_Fiend_turn | 8 |
| U14_UndeadKing_death | 14 |
| U14_Vampire_death | 14 |

银厅 (Silverhall)、人类王国 (Human Kingdom)、冥界 (Underworld)沿用术语。通关提示保留原商品名Age of Fear: The Undead King，不改为Total。保留最终章开始前不能返回其他关卡的提示、被打断的台词、诺娅的王后玩笑与双方的嘲讽。

## 选项、战斗与结局

- Level52b的第一项选择直接返回地图；第二项锁定节点后进入Level52c商店，再前往Level53。两项选择及说明完整翻译，没有新增选项条件。商店没有独立文本。
- Level53初始化复用四组既有UXX反应；胜利进入Level54，失败前往动态defeat-level-name。战斗目标只检查敌军undeadking数量为0，执行noop；不补写金币或物品奖励，不将目标清零与全部战斗结束混为一谈。
- Level54退出解锁MarchOfTheDeadAchievement，将英雄克里尔升级为undeadking并更新头像，随后进入Level55。中文叙事保留原结局，没有修改升级与成就配置。
- Level55第0项显示第六次幻象图片，1–4为克里尔对白；退出将show-visions-enabled设为no，赋予UndeadCrownItem属性，然后进入Level56。该幻象是关卡内嵌内容，不另造UXX组。
- Level56第0项为theend图片，第1项为通关提示；退出按顺序执行ask-for-review、win-game false、goto-world-map。保留false参数与评价命令，不推断自由探索实际运行表现。此前评价提示加载警告仍未诊断，本批不通过删改命令掩盖问题。

## 验证与原文问题

- 两份英文参考逐字节匹配亡灵归档。五组关卡、四组独立对白全部字段与XML核对，包含选择问题、选项文字及说明；Level53内部战斗摘要不在英文properties，明确排除。
- U14_Undead_King战场含Fiend_death、Fiend_turn、UndeadKing_death各一处与Vampire_death四处精确序列化名称引用，共七处。没有检出其他亡灵资源对白组名称；仅读取解压数据，不执行序列化对象。
- U14_Fiend_turn第0、2项与U14_Vampire_death第0项的ignore-dead=true均保留；两个图片空位保留，不补造姓名或对白。
- `inspection/check_undead_batch15.py`校验上述字段、命令、条件和引用，报告为`inspection/undead-batch15-xml-validation.json`。静态检查不证明运行时触发、评价提示、通关后地图访问或排版正确。
- 诺娅在U14中声称克里尔第一次叫她名字，但U12_SkeletonRider_damage中已出现Noea称呼。两处原文均保留，记录为TXT-008；不同战斗反应是否在同一流程出现尚未实测。
- 构建检查键集、占位符次数、HTML顺序、=BR=、元数据、ASCII编码及命名空间。此前583条亡灵内容逐键保留，其他84份可编辑和16份运行时properties逐字节不变。
- Java解码10,487条运行时条目，四种字体样式和引擎符号通过。所提供参考的1,815条英文回退为亡灵关卡22、亡灵对白36、猎魔人对白1,757，不是全游戏未译总数。三个物品页夹具均为497/500像素，面板590×467。

## 后续范围与安装状态

主线已译至结局；仍有58条资源待译：LevelAlchemist01、LevelPirates01各11条，以及UXX_Krill_teddy（6）、UXX_LampOfBlood_gain（4）、UXX_please_review_us（14）、UXX_Noea_rose（8）、UXX_DarkRitual_gain（2）、UXX_ConvertLiving_gain（2）。后续应分别核对扩展入口、零散角色／据点能力对白及评价提示的实际依赖；不能因主线结束而宣称整个文件或游戏已全译。

进度、术语及无剧透战役表格简介已更新，简介低于7,999 UTF-8字节。详见`inspection/undead-batch15-validation.json`。第6–15批尚未安装，安装版亡灵仍为251条。本批未提交、推送或上传Steam，游戏内测试暂缓。
