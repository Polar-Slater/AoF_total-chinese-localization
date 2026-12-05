# 开放战役第1批：全部16个阵营

2026-12-01。按用户确认的方向，补齐开放战役的介绍、英雄选择和失败文本。本批新增271条：16个战役共267条正文，以及去重后的4条评价对白。新增17份可编辑资源与对应运行时文件；此前剧情、共享及扩展译文保持不变。

## 范围与来源

覆盖Human Kingdom、Undead Legion、Chaos Demons、Greenskins Horde、Forest Folk、Dwarves、Sea People、Ratmen、Cyclops Tribe、Elementals、Ikeus、Giants、Marines、Pirates、Shinobi和Sandworm。每个战役均包含标题、简介、LevelStart01完整字段和LevelDefeat。它们属于独立开放战役，不增加八个剧情战役或共享资源的分母。

15个战役的255条正文采用归档内英文properties；沙虫12条采用当前XML派生参考。六个归档的开放战役conversation文件逐字节相同，都是OXX_Please_review_us四个全局键，只在owhumancampaign-conversations中输出一次，避免键冲突。其XML定义位于aof-data.zip。英雄介绍中的系列商品名保持英文，沿用现有单位和技能术语；地名保留中文与原文。

## 沙虫接入与原文差异

模组指南第56–57页说明，战役properties使用CAMPAIGN和LOCALE标记，缺键则回退。`inspection/open_campaign_reference.py`从未改动的owsandwormcampaign.xml生成本地参考；`setup_local.py`已接入该步骤。参考放在忽略的source/aof-total/derived中，覆盖声明明确标记level_reference，不能把它当成原版自带的英文properties。

`inspection/CheckOpenCampaignKeys.java`使用实际引擎的键名函数，验证沙虫全部12个内容键。探针只初始化内存中的空配置，不读取或保存玩家配置，也不启动游戏。沙虫的资源发现、实际加载优先级、选择界面布局和玩法仍未实测；RES-001保持这一限制。未覆盖或修改原始战役XML。

RES-008记录三处版本差异：旧亡灵描述多出CHAPTER I，Total版与当前XML一致；混沌欢迎语的properties包含系列名而XML没有；OXX评价第二段的当前XML增加“反馈有助改进”的含义。前两处按选定源处理，评价译文完整表达当前XML，同时保留properties原有HTML结构。各版本留在各自归档目录，不假定优先级。

## 静态核对

完整审计46个XML节点及52项英雄选择。14个隐藏节点的技术地点标签不在英文资源内，明确排除；没有图片空位或对白旗标。每个战役的失败页均调用已译SXX_Defeat_difficulty并最终end-game；所有显式独立对白引用均有译文。选择条件、命令和说明保存在`../../inspection/open-campaigns-validation.json`，不把复制文本视为实际执行玩法测试。

共享地点、随机事件和脚本生成的英文继续归各自范围，不重复计入本批。小型阵营的俘获限制、沙虫单单位队伍等按源文保留；英雄旧产品可用性说明没有擅自改写成新的所有权规则。

## 验证和状态

- setup_local.py可复现新参考；构建、开放战役XML审计和战役依赖检查通过。48份运行时资源共24,633条（含元数据），17份新参考的英文回退均为0。
- Java Properties解码、四种字体及引擎符号通过；三个物品仓库夹具均为497/500像素，物品面板590×467。
- 既有99份可编辑properties及31份运行时properties逐字节保留；新译文的HTML、占位符和=BR=标记经过校验。验证汇总见`../../inspection/open-campaigns-batch1-validation.json`。
- 简介开放战役表格改为“双语名称／翻译进度”，16行进度仅显示100%，共3,501 UTF-8字节。界面与共享资源汇总保持不变，没有新增剧情细节。

本批尚未同步模组。本地仍为鼠人完成版：31份运行时资源／24,328条，安装简介3,352字节。未提交、推送、上传或进行游戏内测试。开放战役资源全覆盖不代表资源外英文和整个游戏均已完成。

## 后续安装记录（2026-12-01）

用户授权后，本批17份资源及更新后的简介已同步到本地模组。完整39文件备份与安装后56文件均通过哈希校验，48份运行时文件／24,633条与仓库一致；38份既有文件保留，config.xml仅description改变。安装简介3,500字节。暂存Java、四种字体和物品仓库夹具检查通过。未上传、推送或游戏内测试，沙虫的实际资源加载仍未验证。见`../../inspection/open-campaigns-installation-validation.json`。
