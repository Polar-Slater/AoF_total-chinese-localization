# 绿皮战役第1批：开场、商队与亡灵夜袭

2026-11-26。开始《The Horde / 部落》，完成102/624条（16.3%）：关卡正文56/383、独立对白46/241。统计包含标题、署名及提示；资源条目不等同字数或整部游戏完成度。

## 范围与译法

完整翻译11个有文本的关卡组：LevelVillage01–02、LevelCaravan01a、LevelCaravan01b、LevelCaravan03–04、LevelUndeadNight01、LevelUndeadNight02b、LevelUndeadNight03、LevelSecretChessboard01及LevelDefeat；另含战役标题、简介。11组对白涵盖G01五组、G02两组、G03三组及GXX_Katzok_impatient。

覆盖正常／跳过序章、村庄袭击、商队伏击、亡灵夜袭与结果、首战失败的棋盘支线及通用失败页。四个无正文商店与没有独立文本键的棋盘战斗也核对出口。下一批从LevelClan01开始，处理归乡冲突、失败脱逃、赫尔介入及相关G04对白。

沿用Katzok＝卡佐克。兽人对白采用短句、直接命令和名字自称，保留粗鲁与黑色幽默，不额外添加方言；旁白使用自然中文。Stuhard Bloody Axe暂译斯图哈尔·血斧；同一父亲在后文又拼作Stuharg及Sturharg，记为TXT-015。地名标签为丰收节 (Harvest Festival)、商队 (Caravan)、亡灵之夜 (Dead Night)。欢迎提示保留原商品名Age of Fear: The Horde。

## 原始脚本核对

- 正常序章建立卡佐克、三名兽人、两名地精捕手与一名地精弓手，并关联G01死亡对白；开放LevelVillage02。跳过序章给予不同资历、经验、队伍和2100金币，直接开放LevelClan01。两条选择均设置tutorial yes，不译作“关闭所有教程”。完整命令保存在XML校验报告中。
- 首战胜利进入商队路线，失败进入棋盘支线。商队胜利给予经验与金币，结果页给予AmuletOfLifeItem（健康护符）。亡灵夜袭胜利后进入爆炸地精结果页，再开放LevelClan01。本批原脚本没有独立限时战斗任务。
- 棋盘支线清空部队，建立16枚以单位表示的棋子，进入G18S_Vasa_III；胜败都清空棋子并返回LevelVillage01。原文“赢棋就放你走”并不能完整说明这一流程，登记REP-011，保留原文和原脚本。
- 商队与亡灵战斗败北出口使用`${defeat-level-name}`，没有擅自固定动态目标。LevelDefeat调用SXX_Defeat_difficulty，该通用组已有译文；结束游戏命令保持不变。
- 四张战场共17处本战役对白名称字符串；G01_Katzok_death、G01_Goblin_death和GXX_Katzok_impatient另有明确初始化命令。所有本批组都有静态引用证据，名称出现次数不代表实际触发次数。

## 校验与状态

`inspection/check_greenskins_batch1.py`逐字节核对英文参考与aof2-greenskins.zip，检查16个XML节点、11组对白、两个教程选择、胜败结果、棋盘棋子生成与返回命令。本批无纯图片索引、无ignore-focus／ignore-dead真值标志、无properties独有键；四个内部战斗text概要明确排除。

构建检查键、占位符次数、HTML顺序、=BR=、元数据、命名空间及ASCII Java-properties转义。Java解码24份运行时文件，共12,390条含元数据；本战役余下522条回退（正文327、对白195）的字体覆盖已检查。四种字体与引擎符号通过，三个物品页夹具均为497/500像素、面板590×467。之前90份可编辑properties与22份运行时properties逐字节保留；`git diff --check`通过。

仓库简介仅把本战役0%改为16.3%，保持双语名称和纯百分比战役表格，共3,347 UTF-8字节。绿皮首批、先前恶魔完成版及最新版简介仍未同步；本地模组仍为人类完成版20份／11,391条及3,342字节简介。未提交、推送GitHub、上传Steam或进行游戏内测试。自动检查不证明实际排版、动态出口或所有触发行为。

详见`inspection/greenskins-batch1-xml-validation.json`及`inspection/greenskins-batch1-validation.json`。
