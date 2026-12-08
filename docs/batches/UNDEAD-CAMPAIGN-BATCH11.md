# 亡灵战役第11批：北菲与黑骑士

2026-11-26。按用户指定继续Level35a及关联分支、对白。以下为内部范围说明；公开简介仅更新进度数字。

新增49条：五组关卡正文23条，五组独立对白26条。累计502/732（68.6%），关卡224/344、对白278/388，剩余230条。长叙事只计一条；条目覆盖率不是字数或全游戏完成率。

| 资源组 | 新增内容条目 |
| --- | ---: |
| Level35a | 2 |
| Level36 | 10 |
| Level37 | 1 |
| Level37b | 8 |
| Level39 | 2 |
| U10_Knight_damage | 4 |
| U10_Knight_death | 4 |
| U10_Mage_death | 4 |
| U10_RoyalGuard_death | 6 |
| UXX_Vision_4 | 8 |

北菲 (Northfay) 采用用户建议；黑骑士 (Black Knight) 地图标签保留原名。弩炮、魔法沙漏、圣教会、冰封之地等沿用术语。两个任务脚本均允许第二十回合，故译为“在第二十回合结束前”。普通战利品treasures仍用财宝，不套用界面资金名称。

## 分支与依赖

- Level35a退出锁定节点、给予1000金币并进入Level35b商店，之后进入Level36。商店没有独立关卡文本；单位与物品名沿用正文。
- Level36胜利给予各单位150经验并进入Level37，失败使用原有动态defeat-level-name。任务分别检查所有法师已消灭／战斗已结束，同时要求回合数不大于20；奖励为魔法沙漏／1000金币。
- Level37叙事后进入Level37b黑骑士观战过场。该过场胜负两路都解锁Level39及Level45，仅在show-visions-enabled为yes时播放UXX_Vision_4，然后返回地图。
- Level39是可选招募节点；退出锁定节点，给予Baron_Boris一名老兵和Sir_Austin、Sir_Gerry两名正规军黑骑士，再解锁Level41并返回地图。保留原单位标识，不在剧情中额外补写姓名或奖励。Level38是无独立文本的商店过渡，其goto Level39已检查，不据此声称它在本路线实际触发。
- Level41、Level45只有目标存在性核对，不计入已译；下一批优先Level41及战斗、后续和U11对白。既有五组UXX通用战斗反应已覆盖，复用而不重复计数。

## 验证

- 两份英文参考逐字节匹配亡灵归档。五组关卡及五组独立对白的全部字段逐一匹配XML；UXX_Vision_4第0项仅为图片，保留1–4的姓名／对白索引。
- Level36.text与Level37b.text是英文properties中没有的内部战斗摘要，明确排除；不造出额外玩家文本。
- U10_Attack_on_Northfay战场精确序列化名称引用为Knight_damage两处、Mage_death两处、RoyalGuard_death三处；U10_Black_Knights引用Knight_death一处。共两个战场、八处引用，只作静态检查，不执行序列化对象。
- `inspection/check_undead_batch11.py`检查完整字段、上述命令、条件、奖励、地图路线和战场引用；输出`inspection/undead-batch11-xml-validation.json`。没有修改游戏脚本，自动检查不证明运行时触发及排版。
- 构建检查键集、占位符次数、HTML顺序、=BR=、元数据、ASCII编码与命名空间。此前453条亡灵内容逐键保留，其他84份可编辑和16份运行时properties逐字节不变。
- Java解码10,315条运行时条目，四种字体样式及引擎符号通过。所提供参考的1,987条英文回退包括亡灵关卡120、亡灵对白110、猎魔人对白1,757，不是全游戏未译总数。物品页三个夹具均为497/500像素，面板590×467。

进度、术语、无剧透战役表格简介已更新；简介低于7,999 UTF-8字节，详见`inspection/undead-batch11-validation.json`。第6–11批尚未安装，安装版亡灵仍为251条。本批未提交、推送或上传Steam，游戏内测试暂缓。
