# 术语表 / Terminology baseline

当前阶段：先统一术语，再推进玩法说明、通用事件及战役剧情；剧情从亡灵战役开始。

这份表收录当前已采用的 **1630 个文本键**，包括同一术语的不同界面用法。它是项目工作基线，不代表用户逐项审定，也不代表全部术语已经完成。这里的英文短名称用于定位术语；完整英文资源仍保留在 Git 忽略的 `source/` 中。

当前主文本包含 **326 个单位与场景对象名称键**、**450 个物品／材料名称及名称模板键**；技能、特性及状态另行整理。本批已覆盖全部 326 个单位／场景对象名称，以及基础种族分组段的 73 个标签；全部326条对象说明现已译完。本批还覆盖主名称段中的 538 个技能／属性／条件标签、450 个物品与材料名称／模板、9 个制作职业和30个套装标签。原来的455统计按 `_ITEM` 后缀计数，误包含5条界面提示，已修正。主消息文件中的效果说明现已全部补译，仍需游戏内校对。

## 使用规则

- 地名采用“中文名 (English)”格式，保留原文拼写和大小写，使用半角括号，例如用户给出的“斯托斯 (Storrs)”。该示例仅用于说明格式，不据此新增游戏条目。后续地点标签、叙述和对话中的地名均采用此格式。
- 用户偏好自然、贴近原意的表达，避免刻意添加方言或过度口语化。例如已确认“这个乞丐在浪费我们的时间，我们走吧。”；角色特色仍应依据原文保留。

- 单位、物品和技能的显示名称以本表为基线；将来的描述、战斗日志、通用事件及剧情复用同一译名。
- 原有通用术语继续沿用：Campaign＝战役、Battle＝战斗、Turn＝回合、Unit＝单位、Team＝队伍、Faction＝阵营、Skill＝技能、Trait＝特性、Evolve＝进阶、Items Cache＝物品仓库。
- 先按英文显示名称和玩法上下文确定含义，再翻译；不要仅依据文本键或内部类名猜测。保留原键名、占位符及功能性 HTML。
- 普通标签与窄栏简称分别记录，例如“生命值／生命”“远程攻击／远攻”；简称不替代正文中的完整名称。
- 修订术语时同步更新名称、相关说明和日志，再更新本表及变更记录。已有译文需一并检索，不能只修改新批次。
- 未确定的词保留为待定项，结合单位说明、技能效果或游戏画面核对，不把英文回退计作已翻译。

## 容易混淆的含义

- 用户确认（2026-11-17）：资历等级 Regular 统一译为“正规军”；资金栏 Treasure 译为“资金”，对应 `TREASURE_S_GP`。物品类别与叙事中的 Treasure 仍按语境使用“财宝”。

- **Affinity / alignment＝阵营倾向**：指邪恶、神圣或中立，区别于队伍所属的 Faction／阵营。
- **Prestige＝资历**：对应正规军／老兵／精英；Evolve＝进阶，指兵种进阶。界面按钮沿用“进阶”“解散”“技能”。
- **Minor hero＝次要英雄；serious wound＝重伤**。重伤需要战外治疗；不要与普通生命值损失混为一谈。

- **unblockable＝不受牵制限制**：相邻敌军使多数法术与远程攻击无法使用时，此行动仍可使用；它不是“无法格挡”。
- **Raise Dead＝唤起亡者，Resurrection＝复活术**：保留两种不同技能的区别。
- **Ensnared＝网缚，Entangled＝缠绕**：不同状态使用不同名称。
- **Lifedrain＝生命汲取，Soul Capture＝灵魂捕获**：生命与灵魂不是同一效果。
- **Wight＝尸妖，Lich＝巫妖，Ghoul＝食尸鬼**：不同单位不得混译。
- **Relic＝圣物，Artefact＝宝物，Treasure＝财宝**：分别对应当前物品品质／类别；涉及新物品时仍需核对实际背景。
- 源文键含 `OVERLOADED` 的几条战斗日志实际显示的是泛指的 “affected”；当前按显示文本译为“受到影响”，不擅自增加过载效果。

## 单位与对象 / Units and objects

| English | 中文 | 文本键 |
| --- | --- | --- |
| Abomination | 憎恶 | `game.object.abomination.name` |
| Alchemist | 炼金术士 | `game.object.alchemist.name` |
| Animated Armour | 活化铠甲 | `game.object.animatedarmor.name` |
| Battle Animated Armour | 战斗活化铠甲 | `game.object.animatedarmorupgraded.name` |
| Animated Bed | 活化床 | `game.object.animatedbeddouble.name` |
| Animated Chair | 活化椅子 | `game.object.animatedchairwooden.name` |
| Halloween Pumpkin | 万圣节南瓜 | `game.object.animatedpumpkin.name` |
| Animated Table | 活化桌子 | `game.object.animatedtablefancy.name` |
| Training Dummy | 训练假人 | `game.object.animatedtrainingdummy.name` |
| Animated Vase | 活化花瓶 | `game.object.animatedvasebig.name` |
| Anvil | 铁砧 | `game.object.anvil.name` |
| Archmage | 大法师 | `game.object.archmage.name` |
| Artificer | 炼金工匠 | `game.object.artificer.name` |
| Ballista | 弩炮 | `game.object.ballista.name` |
| Banshee | 报丧女妖 | `game.object.banshee.name` |
| Greater Banshee | 高等报丧女妖 | `game.object.bansheeancient.name` |
| Barbarian | 野蛮人 | `game.object.barbarian.name` |
| Bard | 吟游诗人 | `game.object.bard.name` |
| Barrel | 木桶 | `game.object.barrel.name` |
| Barrel | 木桶 | `game.object.barrelempty.name` |
| Barrel | 木桶 | `game.object.barrelgrain.name` |
| Barrel | 木桶 | `game.object.barrelwater.name` |
| Barricade | 路障 | `game.object.barricade.name` |
| Barricade Gate | 路障门 | `game.object.barricadegate.name` |
| Snares | 捕兽夹 | `game.object.beartrap.name` |
| Beastmaster | 驯兽师 | `game.object.beastmaster.name` |
| Bed | 床 | `game.object.beddouble.name` |
| Berserker | 狂战士 | `game.object.berserker.name` |
| Black Dragon | 黑龙 | `game.object.blackdragon.name` |
| Juggernaut Golem | 毁灭魔像 | `game.object.blackirongolem.name` |
| Black Knight | 黑骑士 | `game.object.blackknight.name` |
| Black Knight | 黑骑士 | `game.object.blackknightindulf.name` |
| Black Orc | 黑兽人 | `game.object.blackorc.name` |
| Blademaster | 剑术大师 | `game.object.blademaster.name` |
| Bone Dragon | 骨龙 | `game.object.bonedragon.name` |
| Bone Golem | 骸骨魔像 | `game.object.bonegolem.name` |
| Bone Trap | 骸骨陷阱 | `game.object.bonetrap.name` |
| Bowman | 弓箭手 | `game.object.bowman.name` |
| Bull | 公牛 | `game.object.bull.name` |
| Cactus | 仙人掌 | `game.object.cactus.name` |
| Cactus | 仙人掌 | `game.object.cactustall.name` |
| Cannon | 加农炮 | `game.object.cannon.name` |
| Swamp Ivy | 沼泽藤蔓 | `game.object.carnivorousivy.name` |
| Mutated Swamp Ivy | 变异沼泽藤蔓 | `game.object.carnivorousivymutated.name` |
| Cauldron | 大锅 | `game.object.cauldron.name` |
| Cave Bear | 洞熊 | `game.object.cavebear.name` |
| Cerberus | 地狱三头犬 | `game.object.cerberus.name` |
| Chair | 椅子 | `game.object.chairwooden.name` |
| Channeler | 引魔者 | `game.object.channeler.name` |
| Fire Hydra | 烈焰多头蛇 | `game.object.chaoshydra.name` |
| Chaos Mage | 混沌法师 | `game.object.chaosmage.name` |
| Horror | 恐魔 | `game.object.chaosspawn.name` |
| Greater Horror | 高等恐魔 | `game.object.chaosspawngreater.name` |
| Chicken | 鸡 | `game.object.chicken.name` |
| Chieftain | 酋长 | `game.object.chieftain.name` |
| Chimera | 奇美拉 | `game.object.chimera.name` |
| Clay Golem | 黏土魔像 | `game.object.claygolem.name` |
| Corrupted Ent | 腐化树人 | `game.object.corruptedent.name` |
| Corrupted Spider | 腐化蜘蛛 | `game.object.corruptedgiantspider.name` |
| Couch | 沙发 | `game.object.couch.name` |
| Couch | 沙发 | `game.object.couchcorner.name` |
| Cow | 奶牛 | `game.object.cow.name` |
| Crabman | 蟹人 | `game.object.crabman.name` |
| Crate | 木箱 | `game.object.crate.name` |
| Crystal Ball | 水晶球 | `game.object.crystalball.name` |
| Cyclops | 独眼巨人 | `game.object.cyclops.name` |
| Warrior Cyclops | 独眼巨人战士 | `game.object.cyclopswar.name` |
| Dancer | 舞者 | `game.object.dancerfemale.name` |
| Dark Acolyte | 黑暗侍僧 | `game.object.darkacolyte.name` |
| Demon Mistress | 恶魔女主人 | `game.object.demonmistress.name` |
| Demonologist | 恶魔术士 | `game.object.demonologist.name` |
| Dire Bear | 恐熊 | `game.object.direbear.name` |
| Djinn | 灯神 | `game.object.djin.name` |
| Ifrit | 伊弗利特 | `game.object.djinifrit.name` |
| Drider | 蛛人 | `game.object.drider.name` |
| Drider Blood Mage | 蛛人血法师 | `game.object.driderbloodmage.name` |
| Drider Warrior | 蛛人战士 | `game.object.driderwarrior.name` |
| Dryad | 林妖 | `game.object.dryad.name` |
| Blade Dancer | 剑舞者 | `game.object.dryadbladedancer.name` |
| Huntress | 女猎手 | `game.object.dryadhuntress.name` |
| Nature Sorceress | 自然女巫 | `game.object.dryadsorceress.name` |
| Dungeon Door | 地牢门 | `game.object.dungeondoor.name` |
| Death Seeker | 寻死者 | `game.object.dwarfdeathseeker.name` |
| Dwarven Engineer | 矮人工程师 | `game.object.dwarfflamethrower.name` |
| Forgemaster | 锻造大师 | `game.object.dwarfforgemaster.name` |
| Dwarven Ghost | 矮人幽灵 | `game.object.dwarfghost.name` |
| Gunner | 火枪手 | `game.object.dwarfgunner.name` |
| Dwarven Lord | 矮人领主 | `game.object.dwarflord.name` |
| Dwarven Mine | 矮人地雷 | `game.object.dwarfmine.name` |
| Mutated Dwarf | 变异矮人 | `game.object.dwarfmutant.name` |
| Dwarven Rogue | 矮人游荡者 | `game.object.dwarfrouge.name` |
| Runesmith | 符文锻造师 | `game.object.dwarfrunemaster.name` |
| Sentry Gun | 哨戒炮 | `game.object.dwarfsentrygun.name` |
| Tesla Gunner | 特斯拉炮手 | `game.object.dwarfteslagunner.name` |
| Dwarven Warrior | 矮人战士 | `game.object.dwarfwarrior.name` |
| Air Elemental | 风元素 | `game.object.elementalair.name` |
| Earth Elemental | 土元素 | `game.object.elementalearth.name` |
| Fire Elemental | 火元素 | `game.object.elementalfire.name` |
| Water Elemental | 水元素 | `game.object.elementalwater.name` |
| Ent | 树人 | `game.object.ent.name` |
| Saproling | 幼树人 | `game.object.entsaproling.name` |
| Evil Eyes | 邪眼 | `game.object.evileyes.name` |
| Elder | 邪眼长老 | `game.object.evileyeselder.name` |
| Executioner | 刽子手 | `game.object.executioner.name` |
| Gunpowder Barrel | 火药桶 | `game.object.explosivebarrel.name` |
| Fairy | 妖精 | `game.object.fairy.name` |
| Fiend | 凶魔 | `game.object.fiend.name` |
| Fire Archer | 烈焰弓箭手 | `game.object.firearcher.name` |
| Brazier | 火盆 | `game.object.firestand.name` |
| Footman | 步兵 | `game.object.footman.name` |
| Fungusoid | 菌人 | `game.object.fungusoid.name` |
| Elder Fungusoid | 菌人长老 | `game.object.fungusoidelder.name` |
| Parasitic Fungusoid | 寄生菌人 | `game.object.fungusoidvampiric.name` |
| Gargoyle | 石像鬼 | `game.object.gargoyle.name` |
| Elder Gargoyle | 石像鬼长老 | `game.object.gargoyleelder.name` |
| Clockwork Gargoyle | 发条石像鬼 | `game.object.gargoylemechanical.name` |
| Dracolich | 龙巫妖 | `game.object.ghostdragon.name` |
| Ghoul | 食尸鬼 | `game.object.ghoul.name` |
| Sea Snake | 海蛇 | `game.object.gianteel.name` |
| Venomous Sea Snake | 剧毒海蛇 | `game.object.gianteelpoisonous.name` |
| Ice Giant | 冰霜巨人 | `game.object.giantice.name` |
| Giant Warrior | 巨人战士 | `game.object.giantmauler.name` |
| Giant Rat | 巨鼠 | `game.object.giantrat.name` |
| Crab God | 蟹神 | `game.object.giantredcrab.name` |
| Desert Scorpion | 沙漠蝎 | `game.object.giantscorpion.name` |
| Giant Spider | 巨型蜘蛛 | `game.object.giantspider.name` |
| Black Spider | 黑蜘蛛 | `game.object.giantspiderblack.name` |
| Stone Giant | 岩石巨人 | `game.object.giantstone.name` |
| Wasp | 胡蜂 | `game.object.giantwasp.name` |
| Killer Wasp | 杀人蜂 | `game.object.giantwaspkiller.name` |
| Goblin | 地精 | `game.object.goblin.name` |
| Goblin Archer | 地精弓箭手 | `game.object.goblinarcher.name` |
| Goblin Assassin | 地精刺客 | `game.object.goblinassassin.name` |
| Goblin Catcher | 地精捕手 | `game.object.goblincatcher.name` |
| Goblin Wolf Rider | 地精狼骑兵 | `game.object.goblinrider.name` |
| Goblin Sapper | 地精工兵 | `game.object.goblinsapper.name` |
| Grain Bag | 粮袋 | `game.object.grainbag.name` |
| Grain Bags | 粮袋 | `game.object.grainbags.name` |
| Harpy | 鹰身女妖 | `game.object.harpy.name` |
| Harpy Fury | 狂怒鹰身女妖 | `game.object.harpyfury.name` |
| Storm Witch | 风暴女巫 | `game.object.harpywitch.name` |
| Heater | 暖炉 | `game.object.heater.name` |
| Hellbat | 地狱蝠 | `game.object.hellbat.name` |
| Hellblazer | 地狱雷炮 | `game.object.hellblazer.name` |
| High Priest | 大祭司 | `game.object.highpriest.name` |
| Hydra | 多头蛇 | `game.object.hydra.name` |
| Clockwork Hydra | 发条多头蛇 | `game.object.hydramechanical.name` |
| Ice Golem | 寒冰魔像 | `game.object.icegolem.name` |
| Imp | 小恶魔 | `game.object.imp.name` |
| Impaled Skeleton | 穿刺骸骨 | `game.object.impaledskeleton.name` |
| Inquisitor | 审判官 | `game.object.inquisitor.name` |
| Insectoid | 虫人 | `game.object.insectoid.name` |
| Insectoid Brute | 虫人蛮兵 | `game.object.insectoidbrute.name` |
| Insectoid Hunter | 虫人猎手 | `game.object.insectoidhunter.name` |
| Larva | 幼虫 | `game.object.insectoidlarva.name` |
| Iron Golem | 钢铁魔像 | `game.object.irongolem.name` |
| Jellyfish | 水母 | `game.object.jellyfish.name` |
| Ocean Jellyfish | 远洋水母 | `game.object.jellyfishdeep.name` |
| Jug | 水罐 | `game.object.jug.name` |
| King | 国王 | `game.object.king.name` |
| Knight | 骑士 | `game.object.knight.name` |
| Fallen Knight | 堕落骑士 | `game.object.knightevil.name` |
| Griffin Rider | 狮鹫骑士 | `game.object.knightgriffin.name` |
| Lady | 贵妇 | `game.object.lady.name` |
| Guardian | 守护者 | `game.object.laserbarrelrobot.name` |
| Armoured Guardian | 装甲守护者 | `game.object.laserbarrelrobotupgraded.name` |
| Lava Spike | 熔岩尖刺 | `game.object.lavaspire.name` |
| Lever | 拉杆 | `game.object.leverfloor.name` |
| Lich | 巫妖 | `game.object.lich.name` |
| Lightning Ball | 闪电球 | `game.object.lightningball.name` |
| Mage | 法师 | `game.object.mage.name` |
| Elementalist | 元素使 | `game.object.mageelementalist.name` |
| Magic Crystal | 魔法水晶 | `game.object.magiccrystal.name` |
| Magma Golem | 熔岩魔像 | `game.object.magmagolem.name` |
| Mancubus | 曼库魔 | `game.object.mancubus.name` |
| Mancubus Brute | 蛮力曼库魔 | `game.object.mancubusbrute.name` |
| Mandrake Root | 曼德拉草根 | `game.object.mandragora.name` |
| Marine | 海军陆战队员 | `game.object.marine.name` |
| S.W.A.T. | 特警 | `game.object.marineswat.name` |
| Mature Slime | 成熟史莱姆 | `game.object.matureslime.name` |
| Clockwork Dragon | 发条巨龙 | `game.object.mechanicaldragon.name` |
| Mimic | 拟态怪 | `game.object.mimic.name` |
| Minotaur | 牛头人 | `game.object.minotaur.name` |
| Monk | 僧侣 | `game.object.monk.name` |
| Mortar | 迫击炮 | `game.object.mortar.name` |
| Mummy | 木乃伊 | `game.object.mummy.name` |
| Naga | 娜迦 | `game.object.naga.name` |
| Naga Archer | 娜迦弓箭手 | `game.object.nagaarcher.name` |
| Naga Warrior | 娜迦战士 | `game.object.nagawarrior.name` |
| Necromancer | 死灵法师 | `game.object.necromancer.name` |
| Ninja | 忍者 | `game.object.ninja.name` |
| Noble | 贵族 | `game.object.nobleyoung.name` |
| Nuclear Goblin Sapper | 核爆地精工兵 | `game.object.nucleargoblinsapper.name` |
| Octopod | 章鱼 | `game.object.octopod.name` |
| Electrical Octopod | 电能章鱼 | `game.object.octopodelectric.name` |
| Kraken | 克拉肯 | `game.object.octopodkraken.name` |
| Ogre | 食人魔 | `game.object.ogre.name` |
| Oracle | 神谕者 | `game.object.oracle.name` |
| Fallen Angel | 堕落天使 | `game.object.oracleevil.name` |
| Orc | 兽人 | `game.object.orc.name` |
| Paladin | 圣骑士 | `game.object.paladin.name` |
| Peasant | 农民 | `game.object.peasant.name` |
| Pig | 猪 | `game.object.pig.name` |
| Pikeman | 长枪兵 | `game.object.pikeman.name` |
| Pirate | 海盗 | `game.object.pirate.name` |
| Swashbuckler | 劫掠海盗 | `game.object.pirateupgraded.name` |
| Plague Rat | 疫鼠 | `game.object.plaguerat.name` |
| Ranger | 游侠 | `game.object.ranger.name` |
| Rat Monstrosity | 畸变鼠怪 | `game.object.ratmanabomination.name` |
| Toxicologist | 毒药师 | `game.object.ratmanalchemist.name` |
| Rat Assassin | 鼠人刺客 | `game.object.ratmanassassin.name` |
| Rat Assassin | 鼠人刺客 | `game.object.ratmanassassinfemale.name` |
| Rat Master Assassin | 鼠人刺客大师 | `game.object.ratmanassassinmaster.name` |
| Rat Brawler | 鼠人格斗士 | `game.object.ratmanbrawler.name` |
| Rat Brute | 鼠人蛮兵 | `game.object.ratmanbrute.name` |
| Rat Enforcer | 鼠人执法者 | `game.object.ratmancrossbow.name` |
| Rat Grenadier | 鼠人掷弹兵 | `game.object.ratmangrenadier.name` |
| Rat Armoured Grenadier | 鼠人重甲掷弹兵 | `game.object.ratmangrenadierarmored.name` |
| Rat Guardian | 鼠人卫士 | `game.object.ratmanguardian.name` |
| Rat Headhunter | 鼠人猎头者 | `game.object.ratmanheadhunter.name` |
| Rat Hunter | 鼠人猎手 | `game.object.ratmanhunter.name` |
| Pack Master | 群鼠统领 | `game.object.ratmanpackmaster.name` |
| Acid Cannon | 酸液炮 | `game.object.ratmanplaguecannon.name` |
| Sage | 贤者 | `game.object.ratmansage.name` |
| Grand Sage | 大贤者 | `game.object.ratmansagegrand.name` |
| Rat Scout | 鼠人斥候 | `game.object.ratmanscout.name` |
| Rat Thrull | 鼠人奴仆 | `game.object.ratmanthrull.name` |
| Lava Crystal | 熔岩水晶 | `game.object.redcrystal.name` |
| Red Dragon | 红龙 | `game.object.reddragon.name` |
| Revenant | 复生亡灵 | `game.object.revenant.name` |
| Royal Guard | 皇家卫士 | `game.object.royalguard.name` |
| Fire Rune Trap | 火焰符文陷阱 | `game.object.runetrapfire.name` |
| Freezing Rune Trap | 冰冻符文陷阱 | `game.object.runetrapfreeze.name` |
| Lightning Rune Trap | 闪电符文陷阱 | `game.object.runetraplighting.name` |
| Ronin | 浪人 | `game.object.samurai.name` |
| Samurai | 武士 | `game.object.samuraiarmored.name` |
| Tengu | 天狗 | `game.object.samuraidemon.name` |
| Samurai Rifleman | 铁炮武士 | `game.object.samuraigunner.name` |
| Undead Samurai | 亡灵武士 | `game.object.samuraiundead.name` |
| Sandworm | 沙虫 | `game.object.sandworm.name` |
| Sarcophagus | 石棺 | `game.object.sarcophagusbroken.name` |
| Mummy Sarcophagus | 木乃伊石棺 | `game.object.sarcophagusmummy.name` |
| Sea Diver | 潜海者 | `game.object.seadiver.name` |
| Sea Diver Fisher | 潜海者渔夫 | `game.object.seadiverfisher.name` |
| Sea Diver Warrior | 潜海者战士 | `game.object.seadiverwarrior.name` |
| Shade | 暗影幽魂 | `game.object.shade.name` |
| Shaman | 萨满 | `game.object.shaman.name` |
| Waste Golem | 污秽魔像 | `game.object.shitgolem.name` |
| Mermaid | 美人鱼 | `game.object.siren.name` |
| Sea Witch | 海巫 | `game.object.sirenwitch.name` |
| Skeleton | 骷髅 | `game.object.skeleton.name` |
| Skeleton Archer | 骷髅弓箭手 | `game.object.skeletonarcher.name` |
| Skeletal Beast | 骸骨巨兽 | `game.object.skeletonbeast.name` |
| Skeleton Mage | 骷髅法师 | `game.object.skeletonmage.name` |
| Skeleton Rider | 骷髅骑兵 | `game.object.skeletonrider.name` |
| Skeleton Warrior | 骷髅战士 | `game.object.skeletonwarrior.name` |
| Bone Catapult | 骸骨投石车 | `game.object.skullcatapult.name` |
| Slime | 史莱姆 | `game.object.slime.name` |
| Sea Harpooner | 海洋鱼叉手 | `game.object.snailartillery.name` |
| Snake | 蛇 | `game.object.snake.name` |
| Snowman | 雪人 | `game.object.snowman.name` |
| Spores | 孢子 | `game.object.sporestrap.name` |
| Dragon Statue | 巨龙雕像 | `game.object.statuedragon.name` |
| Lampman Statue | 持灯人雕像 | `game.object.statuelampman.name` |
| Lizard Statue | 蜥蜴雕像 | `game.object.statuelizard.name` |
| Stone Golem | 岩石魔像 | `game.object.stonegolem.name` |
| Iron Stove | 铁炉 | `game.object.stoveiron.name` |
| Succubus | 魅魔 | `game.object.succubus.name` |
| Summoner | 召唤师 | `game.object.summoner.name` |
| Swamp Beast | 沼泽巨兽 | `game.object.swampbeast.name` |
| Swamp Flower | 沼泽花 | `game.object.swampflower.name` |
| Swamp Willow | 沼泽柳 | `game.object.swampwillow.name` |
| Table | 桌子 | `game.object.tablefancy.name` |
| Table | 桌子 | `game.object.tablewooden.name` |
| Table | 桌子 | `game.object.tablewoodenlong.name` |
| Tavernmaster | 酒馆老板 | `game.object.tavernkeeper.name` |
| Telescope | 望远镜 | `game.object.telescope.name` |
| Torch | 火把 | `game.object.torchlit.name` |
| Torch | 火把 | `game.object.torchlitblue.name` |
| Torch | 火把 | `game.object.torchunlit.name` |
| Battle Totem | 战斗图腾 | `game.object.totembattle.name` |
| Disease Totem | 疾病图腾 | `game.object.totemdisease.name` |
| Fear Totem | 恐惧图腾 | `game.object.totemfear.name` |
| Healing Totem | 治疗图腾 | `game.object.totemheal.name` |
| Toxic Spores | 剧毒孢子 | `game.object.toxicspores.name` |
| Training Dummy | 训练假人 | `game.object.trainingdummy.name` |
| Rubble | 碎石堆 | `game.object.trashsewer.name` |
| Treasure Chest | 宝箱 | `game.object.treasurechest.name` |
| Enhanced Treasure Chest | 强化宝箱 | `game.object.treasurechestmagic.name` |
| Troll | 巨魔 | `game.object.troll.name` |
| Troll Thrower | 巨魔投掷者 | `game.object.trollthrower.name` |
| Turtle | 乌龟 | `game.object.turtle.name` |
| Turtle Beast | 巨龟兽 | `game.object.turtlebeast.name` |
| Altar of Undead | 亡灵祭坛 | `game.object.undeadaltar.name` |
| Undead King | 亡灵之王 | `game.object.undeadking.name` |
| Unicorn | 独角兽 | `game.object.unicorn.name` |
| War Unicorn | 战争独角兽 | `game.object.unicornwar.name` |
| Valkyrie | 女武神 | `game.object.valkyrie.name` |
| Vampire | 吸血鬼 | `game.object.vampire.name` |
| Vampiric Bat | 吸血蝙蝠 | `game.object.vampirebat.name` |
| Vampiric Mist | 吸血迷雾 | `game.object.vampirefog.name` |
| Vampire Hunter | 吸血鬼猎人 | `game.object.vampirehunter.name` |
| Vampire Hydra | 吸血多头蛇 | `game.object.vampirehydra.name` |
| Vampiress | 女吸血鬼 | `game.object.vampirelady.name` |
| Vampire Lord | 吸血鬼领主 | `game.object.vampirelord.name` |
| Vase | 花瓶 | `game.object.vasebig.name` |
| Decorative Vase | 装饰花瓶 | `game.object.vasedecorative.name` |
| Vase | 花瓶 | `game.object.vaseempty.name` |
| Vase | 花瓶 | `game.object.vaseflowers.name` |
| Warg | 座狼 | `game.object.warg.name` |
| Warlock | 术士 | `game.object.warlock.name` |
| War Ogre | 战争食人魔 | `game.object.warogre.name` |
| Wasp Nest | 胡蜂巢 | `game.object.waspnest.name` |
| Weapon Rack | 武器架 | `game.object.weaponrack.name` |
| Werewolf | 狼人 | `game.object.werewolf.name` |
| Alpha Werewolf | 狼人首领 | `game.object.werewolfalpha.name` |
| Wight | 尸妖 | `game.object.wight.name` |
| Will-o'-Wisp | 鬼火 | `game.object.willowisp.name` |
| Witch | 女巫 | `game.object.witch.name` |
| Witch | 女巫 | `game.object.witchyoung.name` |
| Wolf | 狼 | `game.object.wolf.name` |
| Wyvern | 双足飞龙 | `game.object.wyvern.name` |
| Wyverns Nest | 双足飞龙巢 | `game.object.wyverneggs.name` |
| Zombie | 僵尸 | `game.object.zombie.name` |
| Plague Zombie | 瘟疫僵尸 | `game.object.zombieplague.name` |
| Super Zombie | 超级僵尸 | `game.object.zombiesuper.name` |


## 种族与阵营 / Races and alignment

| English | 中文 | 文本键 |
| --- | --- | --- |
| Dragons | 龙族 | `DRAGONS` |
| Knights | 骑士 | `KNIGHTS` |
| Soldiers | 士兵 | `SOLDIERS` |
| Pirates | 海盗 | `PIRATES` |
| Samurais | 武士 | `SAMURAIS` |
| Mages | 法师 | `MAGES` |
| Chaos Mages | 混沌法师 | `CHAOS_MAGES` |
| Human Mages | 人类法师 | `HUMAN_MAGES` |
| Sages | 贤者 | `SAGES` |
| Priests | 祭司 | `PRIESTS` |
| Peasants | 农民 | `PEASANTS` |
| Nobles | 贵族 | `NOBLES` |
| Sandworms | 沙虫 | `SANDWORMS` |
| Goblins | 地精 | `GOBLINS` |
| Golems | 魔像 | `GOLEMS` |
| Grogan | 格罗甘 | `GROGAN` |
| Orcs | 兽人 | `ORCS` |
| Ogres | 食人魔 | `OGRES` |
| Trolls | 巨魔 | `TROLLS` |
| Shamans | 萨满 | `SHAMANS` |
| Wolves | 狼 | `WOLVES` |
| Wargs | 座狼 | `WARGS` |
| Ghosts | 幽灵 | `GHOSTS` |
| Zombies | 僵尸 | `ZOMBIES` |
| Necromancers | 死灵法师 | `NECROMANCERS` |
| Alchemists | 炼金术士 | `ALCHEMISTS` |
| Rat Grenadiers | 鼠人掷弹兵 | `RATMEN_GRENADIERS` |
| Ratmen | 鼠人 | `RATMEN` |
| Skeletons | 骷髅 | `SKELETONS` |
| Vampires | 吸血鬼 | `VAMPIRES` |
| Demons | 恶魔 | `DEMONS` |
| Desert Dwellers | 沙漠居民 | `DESERT_DWELLERS` |
| Constructs | 构装体 | `CONSTRUCTS` |
| Assassins | 刺客 | `ASSASSINS` |
| Hydras | 多头蛇 | `HYDRAS` |
| Beasts | 野兽 | `BEASTS` |
| Dwarves | 矮人 | `DWARVES` |
| Liches | 巫妖 | `LICHES` |
| Slimes | 史莱姆 | `SLIMES` |
| Slavers | 奴隶贩子 | `SLAVERS` |
| Ifrit | 伊弗利特 | `IFRIT` |
| Insectoids | 虫人 | `INSECTOIDS` |
| Ents | 树人 | `ENTS` |
| Fungusoids | 菌人 | `FUNGUSOIDS` |
| Executioners | 刽子手 | `EXECUTIONERS` |
| Mandragoras | 曼德拉草 | `MANDRAGORAS` |
| Ivies | 藤蔓 | `IVIES` |
| Dryads | 林妖 | `DRYADS` |
| Fairies | 妖精 | `FAIRIES` |
| Elementals | 元素生物 | `ELEMENTALS` |
| Furniture pieces | 家具 | `FURNITURES` |
| Driders | 蛛人 | `DRIDERS` |
| Pigs | 猪 | `PIGS` |
| Cows | 奶牛 | `COWS` |
| Turtles | 龟类 | `TURTLES` |
| Chickens | 鸡 | `CHICKENS` |
| Bears | 熊 | `BEARS` |
| Unicorns | 独角兽 | `UNICORNS` |
| Gargoyles | 石像鬼 | `GARGOYLES` |
| Octopods | 章鱼 | `OCTOPODS` |
| Nagas | 娜迦 | `NAGAS` |
| Eels | 海蛇 | `EELS` |
| Divers | 潜海者 | `DIVERS` |
| Plants | 植物 | `PLANTS` |
| Werewolves | 狼人 | `WEREWOLVES` |
| Minotaurs | 牛头人 | `MINOTAURS` |
| Harpies | 鹰身女妖 | `HARPIES` |
| Halloween | 万圣节 | `HALLOWEEN` |
| Cyclops | 独眼巨人 | `CYCLOPS` |
| Ninjas | 忍者 | `NINJAS` |
| Sirens | 海妖 | `SIRENS` |
| Jellyfishes | 水母 | `JELLYFISHES` |
| Giants | 巨人 | `GIANTS` |
| Undead | 亡灵 | `UNDEAD` |
| Humans | 人类 | `HUMANS` |
| Neutral | 中立 | `NEUTRAL` |
| Evil | 邪恶 | `EVIL` |
| Holy | 神圣 | `HOLY` |


## 属性与简称 / Statistics and compact labels

| English | 中文 | 文本键 |
| --- | --- | --- |
| Hit Points | 生命值 | `HIT_POINTS` |
| Magic Points | 魔法值 | `MAGIC_POINTS` |
| Morale | 士气 | `MORALE` |
| Attack | 攻击 | `ATTACK` |
| Defence | 防御 | `DEFENCE` |
| Speed | 速度 | `SPEED` |
| Ranged Attack | 远程攻击 | `RANGED_ATTACK` |
| Experience | 经验值 | `EXPERIENCE` |
| Kills | 击杀数 | `KILLS` |
| Race | 种族 | `RACE` |
| HP | 生命 | `HP_STATS` |
| MP | 魔法 | `MP_STATS` |
| MRL | 士气 | `MRL_STATS` |
| ATT | 攻击 | `ATT_STATS` |
| DEF | 防御 | `DEF_STATS` |
| SPD | 速度 | `SPD_STATS` |
| ATR | 远攻 | `ATR_STATS` |
| EXP | 经验 | `EXP_STATS` |
| KLS | 击杀 | `KLS_STATS` |
| Ingredient Resources | 制作材料 | `INGREDIENT_RESOURCES` |

## 物品类别与品质 / Item categories and rarity

| English | 中文 | 文本键 |
| --- | --- | --- |
| Common | 普通 | `ITEM_RARITY_COMMON` |
| Legendary | 传说 | `ITEM_RARITY_LEGENDARY` |
| Rare | 稀有 | `ITEM_RARITY_RARE` |
| \*Relic\* | \*圣物\* | `ITEM_RARITY_RELIC` |
| amulet | 护符 | `ITEM_TYPE_AMULET` |
| armour | 护甲 | `ITEM_TYPE_ARMOUR` |
| artefact | 宝物 | `ITEM_TYPE_ARTEFACT` |
| bow/crossbow | 弓／弩 | `ITEM_TYPE_BOW_WEAPON` |
| headgear | 头部装备 | `ITEM_TYPE_HEADGEAR` |
| potion | 药剂 | `ITEM_TYPE_POTION` |
| resource | 材料 | `ITEM_TYPE_RESOURCE` |
| ring | 戒指 | `ITEM_TYPE_RING` |
| shield | 盾牌 | `ITEM_TYPE_SHIELD` |
| shoes | 鞋靴 | `ITEM_TYPE_SHOES` |
| staff | 法杖 | `ITEM_TYPE_STAFF` |
| treasure | 财宝 | `ITEM_TYPE_TREASURE` |
| trophy | 战利品 | `ITEM_TYPE_TROPHY` |
| two-handed weapon | 双手武器 | `ITEM_TYPE_TWOHANDED_WEAPON` |
| weapon | 武器 | `ITEM_TYPE_WEAPON` |

## 技能与状态 / Skills and statuses

| English | 中文 | 文本键 |
| --- | --- | --- |
| Defensive Stance | 防御姿态 | `DEFENSIVESTANCE_SPELL` |
| unblockable | 不受牵制限制 | `UNBLOCKABLE` |
| self | 自身 | `SELF` |
| Lifedrain Attack | 生命汲取攻击 | `LIFEDRAINATTACK` |
| Lifedrain | 生命汲取 | `LIFEDRAIN_SPELL` |
| Lifedrain | 生命汲取 | `LIFEDRAIN` |
| Raise Dead | 唤起亡者 | `RAISEDEAD_SPELL` |
| Resurrection | 复活术 | `RESURRECTION_SPELL` |
| Soul Capture | 灵魂捕获 | `SOULCAPTURE` |
| Blinded | 失明 | `BLINDED` |
| Burning | 燃烧 | `BURNING` |
| Confused | 混乱 | `CONFUSED` |
| Crippled | 残疾 | `CRIPPLED` |
| Deep Wound | 深度创伤 | `DEEPWOUND` |
| Disease | 疾病 | `DISEASE` |
| Frozen | 冻结 | `FROZEN` |
| Head Injury | 头部创伤 | `HEADINJURY` |
| Panic | 恐慌 | `PANIC` |
| Poisoned | 中毒 | `POISONED` |
| Corrosion | 腐蚀 | `CORROSION` |
| Stunned | 眩晕 | `STUNNED` |
| Ensnared | 网缚 | `ENSNARED` |
| Entangled | 缠绕 | `ENTANGLED` |
| High Morale | 高昂士气 | `HIGHMORALE` |
| Avatar | 化身 | `AVATAR` |
| Illusion | 幻象 | `ILLUSION` |
| Shadow Oil | 暗影油 | `INVISIBILITYPOTION_ITEM` |
| Hide in Shadow | 潜入暗影 | `INVISIBILITYSELF_SPELL` |
| Invisibility | 隐形术 | `INVISIBILITY_SPELL` |
| Identify | 鉴定 | `CRAFTINGIDENTIFY` |
| Alchemist | 炼金术士 | `CRAFTINGALCHEMIST` |
| Backstab | 背刺 | `BACKSTAB` |
| Greater Backstab | 强效背刺 | `IMPROVEDBACKSTAB` |
| Camouflage | 伪装 | `CAMOUFLAGE` |
| Floating | 漂浮 | `FLOATING` |
| Incorporeal | 无实体 | `GHOST` |
| Phasing | 相位化 | `INCORPOREAL` |


## 战斗结果 / Combat outcomes

| English | 中文 | 文本键 |
| --- | --- | --- |
| Miss | 未命中 | `MISS` |
| Hit | 命中 | `HIT` |
| Resist | 抵抗 | `RESIST` |
| Failed | 失败 | `FAILED` |
| Critical Hit | 暴击 | `CRITICAL_HIT` |
| Critical | 暴击 | `CRITICAL` |
| Critical Miss | 严重失误 | `CRITICAL_MISS` |
| Critical Miss (Evade) | 严重失误（闪避） | `CRITICAL_MISS_EVADE` |

## 战场与地形 / Terrain

| English | 中文 | 文本键 |
| --- | --- | --- |
| Swamp | 沼泽 | `SWAMP` |
| Swamp | 沼泽 | `SWAMPGLOBAL` |
| Winter | 冬季 | `WINTER` |
| Sewer | 下水道 | `SEWER` |
| Cave | 洞穴 | `CAVE` |
| Village | 村庄 | `VILLAGE` |
| Lava Fields | 熔岩地带 | `LAVA` |
| Sea | 海洋 | `SEA` |
| Forest | 森林 | `FOREST` |
| Desert | 沙漠 | `DESERT` |
| Plains | 平原 | `PLAINS` |
| Crystal Forest | 水晶森林 | `MAGIC_PLAINS` |
| Dungeon | 地牢 | `DUNGEON` |

## 物品与制作材料名称 / Item and material names

| English | 中文 | 文本键 |
| --- | --- | --- |
| Acidious Bracelet | 酸蚀手镯 | `ACIDBRACELET_ITEM` |
| Acid Sword | 酸蚀之剑 | `ACIDSWORD_ITEM` |
| All-Seeing Eye | 全视之眼 | `ALLSEEINGEYE_ITEM` |
| Amulet of Chaos | 混沌护符 | `AMULETOFCHAOS_ITEM` |
| Amulet of Courage | 勇气护符 | `AMULETOFCOURAGE_ITEM` |
| Amulet of Raw Mana | 原始魔力护符 | `AMULETOFCRYSTALMAGIC_ITEM` |
| Night's Eye | 夜之眼 | `AMULETOFNIGHTEYE_ITEM` |
| Amulet of Destruction | 毁灭护符 | `AMULETOFDESTRUCTION_ITEM` |
| Amulet of False Life | 虚假生命护符 | `AMULETOFFALSELIFE_ITEM` |
| Amulet of Health | 健康护符 | `AMULETOFLIFE_ITEM` |
| Amulet of Night | 暗夜护符 | `AMULETOFNIGHT_ITEM` |
| Amulet of Scholar | 学者护符 | `AMULETOFSCHOLAR_ITEM` |
| Anti-Magic Shield | 抗魔盾 | `ANTIMAGICSHIELD_ITEM` |
| Antidote | 解毒剂 | `ANTIDOTEPOTION_ITEM` |
| Anatase | 锐钛矿 | `ANATASE_ITEM` |
| Advanced Antidote | 高效解毒剂 | `ADVANCEDANTIDOTEPOTION_ITEM` |
| Archmage Hood | 大法师兜帽 | `ARCHMAGEHOOD_ITEM` |
| Archmage Robe | 大法师长袍 | `ARCHMAGEROBE_ITEM` |
| Armour of Haste | 迅捷护甲 | `ARMOROFHASTE_ITEM` |
| Amulet of Haste | 迅捷护符 | `AMULETOFHASTE_ITEM` |
| Northman's Armour | 北地人护甲 | `NORTHARMOR_ITEM` |
| Northman's Hat | 北地人帽 | `NORTHHAT_ITEM` |
| Northman's Axe | 北地人战斧 | `NORTHAXE_ITEM` |
| Greaves | 护胫 | `ARMOREDBOOTS_ITEM` |
| Assassin's Armour | 刺客护甲 | `ASSASSINARMOR_ITEM` |
| Crossbow of Charm | 魅惑之弩 | `CHARMCROSSBOW_ITEM` |
| Multi-shot Crossbow | 连射弩 | `DOUBLECROSSBOW_ITEM` |
| Assassin's Crossbow | 刺客之弩 | `ASSASSINCROSSBOW_ITEM` |
| Assassin's Helmet | 刺客头盔 | `ASSASSINHELMET_ITEM` |
| Barbarian's Armour | 野蛮人护甲 | `BARBARIANARMOR_ITEM` |
| Barbarian King's Crown | 蛮王之冠 | `BARBARIANCROWN_ITEM` |
| Barbarian's Helmet | 野蛮人头盔 | `BARBARIANHELMET_ITEM` |
| Bard's Lute | 吟游诗人的鲁特琴 | `BARDLUTE_ITEM` |
| Squeeze Box | 手风琴 | `SQUEZEBOX_ITEM` |
| Battle Mask | 战斗面具 | `BATTLEMASK_ITEM` |
| Beating Stick | 殴打棍 | `BEATINGSTICK_ITEM` |
| Belt of Giant's Strength | 巨力腰带 | `BELTOFSTRENGTH_ITEM` |
| Berserker's Armour | 狂战士护甲 | `BERSERKERARMOR_ITEM` |
| Berserker's Helmet | 狂战士头盔 | `BERSERKERHELMET_ITEM` |
| Black Dragon's Head | 黑龙之首 | `BLACKDRAGONHEAD_ITEM` |
| Black Dragon Seal | 黑龙封印 | `BLACKDRAGONSEAL_ITEM` |
| Black Ice Mace | 黑冰钉锤 | `BLACKICEMACE_ITEM` |
| Black Pearl | 黑珍珠 | `BLACKPEARL_ITEM` |
| Black Tombstone | 黑色墓碑 | `BLACKTOMBSTONE_ITEM` |
| Blood Chalice | 鲜血圣杯 | `BLOODCHALICE_ITEM` |
| Bloody Axe | 染血战斧 | `BLOODYAXE_ITEM` |
| Bone Armour | 骸骨护甲 | `BONEARMOR_ITEM` |
| Bone Candle | 骨烛 | `BONECANDLE_ITEM` |
| Bone Helmet | 骸骨头盔 | `BONEHELMET_ITEM` |
| Bone Shield | 骸骨盾 | `BONESHIELD_ITEM` |
| Book of The Dead | 亡者之书 | `BOOKOFTHEDEAD_ITEM` |
| Dark Grimore | 黑暗魔典 | `DARKGRIMORE_ITEM` |
| Seal of Excellence | 卓越印章 | `BROOCHOFCHARISMA_ITEM` |
| Brooch of Luck | 幸运胸针 | `BROOCHOFLUCK_ITEM` |
| Carrot | 胡萝卜 | `CARROT_ITEM` |
| Witcher's Amulet | 猎魔人护符 | `CATAMULET_ITEM` |
| Cave Mushroom | 洞穴蘑菇 | `CAVEMUSHROOM_ITEM` |
| Legion Sergeant Helmet | 军团军士头盔 | `CHAOSWARRIORHELMET_ITEM` |
| Chimera's Blood | 奇美拉之血 | `CHIMERABLOOD_ITEM` |
| Anti-Magic Collar | 抗魔项圈 | `COLLAROFANTIMAGIC_ITEM` |
| Battle Collar | 战斗项圈 | `COLLAROFBATTLE_ITEM` |
| Collar of Command | 统御项圈 | `COLLAROFCOMMAND_ITEM` |
| Collar of Defence | 防御项圈 | `COLLAROFDEFENSE_ITEM` |
| Collar of Bird | 飞鸟项圈 | `COLLAROFFEATHERS_ITEM` |
| Icy Collar | 寒冰项圈 | `COLLAROFICE_ITEM` |
| Collar of Joy | 喜悦项圈 | `COLLAROFJOY_ITEM` |
| Collar of Power | 力量项圈 | `COLLAROFPOWER_ITEM` |
| Spiked Collar | 尖刺项圈 | `COLLAROFSPIKES_ITEM` |
| Conclave Amulet | 秘会护符 | `CONCLAVEAMULET_ITEM` |
| Conclave Armour | 秘会护甲 | `CONCLAVEARMOR_ITEM` |
| Conclave Helmet | 秘会头盔 | `CONCLAVEHELMET_ITEM` |
| Crest of Burning Sun | 烈日徽章 | `CRESTOFSUN_ITEM` |
| Crystal Armour | 水晶护甲 | `CRYSTALARMOR_ITEM` |
| Crystal Cap | 水晶头盔 | `CRYSTALHELMET_ITEM` |
| Crystal Shield | 水晶盾 | `CRYSTALSHIELD_ITEM` |
| Cursed Sword | 诅咒之剑 | `CURSEDSWORD_ITEM` |
| Spinning Wheel | 纺车 | `SPINNINGWHEEL_ITEM` |
| Darkstone Bracelet | 暗石手镯 | `IMMORTALITYBRACELET_ITEM` |
| Dagger of Lightning | 闪电匕首 | `DAGGEROFLIGHTING_ITEM` |
| Crossbow of Lightning | 闪电弩 | `LIGHTINGCROSSBOW_ITEM` |
| Dark Dagger | 黑暗匕首 | `DARKDAGGER_ITEM` |
| Pirate's Hat | 海盗帽 | `PIRATEHAT_ITEM` |
| Pirate's Hook | 海盗铁钩 | `PIRATEHOOK_ITEM` |
| Skull Amulet | 骷髅护符 | `SKULLAMULET_ITEM` |
| Skull Ring | 骷髅戒指 | `SKULLRING_ITEM` |
| Dark Elves Staff | 黑暗精灵法杖 | `DARKELVESSTAFF_ITEM` |
| Death's Warrior Armour | 死亡战士护甲 | `DEATHWARRIORARMOR_ITEM` |
| Death's Warrior Helmet | 死亡战士头盔 | `DEATHWARRIORHELMET_ITEM` |
| Demon's Blood | 恶魔之血 | `DEMONBLOODPOTION_ITEM` |
| Demonic Flower | 恶魔之花 | `DEMONFLOWER_ITEM` |
| Demon's Heart | 恶魔之心 | `DEMONHEART_ITEM` |
| Demon's Whip | 恶魔之鞭 | `DEMONSWHIP_ITEM` |
| Diamond | 钻石 | `DIAMOND_ITEM` |
| Divine Cross | 神圣十字架 | `DIVINECROSS_ITEM` |
| Djinn's Lamp | 灯神之灯 | `DJINLAMP_ITEM` |
| Djinn's Shoes | 灯神之鞋 | `DJINSHOES_ITEM` |
| Doombringer | 末日使者 | `DOOMBRINGER_ITEM` |
| Dolomite | 白云石 | `DOLOMITE_ITEM` |
| Dragon Boots | 龙之靴 | `DRAGONBOOTS_ITEM` |
| Dragon Scale's Armour | 龙鳞护甲 | `DRAGONSCALESARMOR_ITEM` |
| Dragon Scale's Helmet | 龙鳞头盔 | `DRAGONSCALESHELMET_ITEM` |
| Dragon Slayer | 屠龙者 | `DRAGONSLAYER_ITEM` |
| Seal Piece | 封印碎片 | `DRAGONSTATUESEALPIECE_ITEM` |
| Latern | 提灯 | `LATERN_ITEM` |
| Complete Seal | 完整封印 | `DRAGONSTATUESEALWHOLE_ITEM` |
| Dragon Teeth | 龙牙 | `DRAGONTEETH_ITEM` |
| Dwarven Shield | 矮人盾 | `DWARVENSHIELD_ITEM` |
| Dwarven Crossbow | 矮人弩 | `DWARVENCROSSBOW_ITEM` |
| Dwarven Sword | 矮人剑 | `DWARVENSWORD_ITEM` |
| Elven Crossbow | 精灵弩 | `ELVENCROSSBOW_ITEM` |
| Earrings of Viper | 毒蛇耳环 | `EARRINGSOFVIPER_ITEM` |
| Elementalist Staff | 元素使法杖 | `ELEMENTALISTSTAFF_ITEM` |
| Endless Purse | 无尽钱袋 | `ENDLESSPURSE_ITEM` |
| Enforcer's Armour | 执法者护甲 | `ENFORCERARMOR_ITEM` |
| Enforcer's Helmet | 执法者头盔 | `ENFORCERHELMET_ITEM` |
| Everfrozen Stone | 永冻石 | `EVERFROZENSTONE_ITEM` |
| Fire Rune Stone | 火焰符文石 | `FIRESTONE_ITEM` |
| Executioner Blade | 刽子手之刃 | `EXECUTIONERBLADE_ITEM` |
| Crab Pincers | 蟹钳 | `CRABPINCERS_ITEM` |
| Explorer's Boots | 探险家之靴 | `EXPLORERBOOTS_ITEM` |
| Eye Patch | 眼罩 | `EYEPATCH_ITEM` |
| Pirate's Bandana | 海盗头巾 | `PIRATEBANDANA_ITEM` |
| Luxury Witch Hat | 华贵女巫帽 | `FASHIONWITCHHAT_ITEM` |
| Feathers Shield | 羽毛盾 | `FEATHERSHIELD_ITEM` |
| Fire Walker's Shoes | 踏火者之鞋 | `FIREWALKERSHOES_ITEM` |
| Santa's Boots | 圣诞老人之靴 | `SANTABOOTS_ITEM` |
| Santa's Hat | 圣诞老人帽 | `SANTAHAT_ITEM` |
| Santa's Cape | 圣诞老人披风 | `SANTACAPE_ITEM` |
| Fire Wand | 火焰魔杖 | `FIREWAND_ITEM` |
| Burning Axe | 燃烧战斧 | `FLAMEAXE_ITEM` |
| Flame Sword | 烈焰之剑 | `FLAMESWORD_ITEM` |
| Spike Root Sword | 棘根之剑 | `SPIKEROOTSWORD_ITEM` |
| Dragon Sword | 巨龙之剑 | `DRAGONSWORD_ITEM` |
| Pyramid of Focus | 专注金字塔 | `FOCUSPYRAMID_ITEM` |
| Frost Brooch | 寒霜胸针 | `FROSTBROOCH_ITEM` |
| Ghost Katana | 幽灵太刀 | `GHOSTKATANA_ITEM` |
| Glass Crystal | 玻璃水晶 | `GLASSCRYSTAL_ITEM` |
| Gold Bar | 金锭 | `GOLDBAR_ITEM` |
| Ancessors Helmet | 先祖头盔 | `GOLDDWARFHELMET_ITEM` |
| Golden Apple | 金苹果 | `GOLDENAPPLE_ITEM` |
| Golden Axe | 黄金战斧 | `GOLDENAXE_ITEM` |
| Golden Sword | 黄金之剑 | `GOLDENSWORD_ITEM` |
| Golden Crown | 黄金王冠 | `GOLDENCROWN_ITEM` |
| Golden Sickle | 黄金镰刀 | `GOLDENSICKLE_ITEM` |
| Wand of Thunder | 雷霆魔杖 | `GOLDENWAND_ITEM` |
| Goldman's Amulet | 戈德曼护符 | `GOLDMANAMULET_ITEM` |
| Halloween Pumpkin | 万圣节南瓜 | `HALLOWEENPUMPKIN_ITEM` |
| Hammer of Lightning | 闪电战锤 | `HAMMEROFLIGHTING_ITEM` |
| Hammer of Strength | 力量战锤 | `HAMMEROFSTRENGTH_ITEM` |
| Heart Stone | 心石 | `HEARTSTONE_ITEM` |
| Heart Stone Mace | 心石钉锤 | `HEARTSTONEMACE_ITEM` |
| Meteor Iron Greaves | 陨铁护胫 | `HEAVYARMOREDBOOTS_ITEM` |
| Hellish Candle | 地狱蜡烛 | `HELLISHCANDLE_ITEM` |
| Hellish Shield | 地狱之盾 | `HELLISHSHIELD_ITEM` |
| Helmet of Haste | 迅捷头盔 | `HELMETOFHASTE_ITEM` |
| Hematite | 赤铁矿 | `HEMATITE_ITEM` |
| Potion of Heroism | 英勇药剂 | `HEROISMPOTION_ITEM` |
| High Priest's Hat | 大祭司帽 | `HIGHPRIESTHAT_ITEM` |
| Holy Chalice | 圣杯 | `HOLYCHALICE_ITEM` |
| Holy Pendant | 神圣吊坠 | `HOLYPENDANT_ITEM` |
| Hook Mace | 钩刺钉锤 | `HOOKMACE_ITEM` |
| Ice Sword | 寒冰之剑 | `ICESWORD_ITEM` |
| Ice Walker's Shoes | 踏冰者之鞋 | `ICEWALKERSHOES_ITEM` |
| Idol of Happiness | 幸福神像 | `IDOLOFHAPPINESS_ITEM` |
| Ambrosia | 神馔 | `IMMORTALITYPOTION_ITEM` |
| Mutagen | 诱变剂 | `MUTATINGPOTION_ITEM` |
| Imperial Opal | 帝王欧泊 | `IMPERIALOPAL_ITEM` |
| Essence of Life | 生命精华 | `IMPROVEDLIFEPOTION_ITEM` |
| Elixir of Youth | 青春灵药 | `FULLLIFEPOTION_ITEM` |
| Moonstone | 月光石 | `MOONSTONE_ITEM` |
| Invulnerability Formula | 无敌配剂 | `INVULNERABILITYPOTION_ITEM` |
| Jade Sword | 玉石之剑 | `JADESWORD_ITEM` |
| Jester's Hat | 弄臣帽 | `JESTERHAT_ITEM` |
| Dr Jones' Hat | 琼斯博士的帽子 | `JONESHAT_ITEM` |
| Kama | 手镰 | `KAMA_ITEM` |
| Katana | 太刀 | `KATANA_ITEM` |
| King's Armour | 国王护甲 | `KINGSARMOR_ITEM` |
| Knight's Mace | 骑士钉锤 | `KNIGHTSMACE_ITEM` |
| Knight's Warhammer | 骑士战锤 | `KNIGHTSWARHAMMER_ITEM` |
| Kunai | 苦无 | `KUNAI_ITEM` |
| Lamp of Blood | 鲜血之灯 | `LAMPOFBLOOD_ITEM` |
| Limestone | 石灰石 | `LIMESTONE_ITEM` |
| Legion Armour | 军团护甲 | `LEGIONARMOR_ITEM` |
| Legion's Banner | 军团战旗 | `LEGIONBANNER_ITEM` |
| Legion Helmet | 军团头盔 | `LEGIONHELMET_ITEM` |
| Legion Mage's Hood | 军团法师兜帽 | `LEGIONMAGEHOOD_ITEM` |
| Healing Brew | 治疗药液 | `LIFEPOTION_ITEM` |
| Pirate's Rum | 海盗朗姆酒 | `MORALEPOTION_ITEM` |
| Lizard Mask | 蜥蜴面具 | `LIZARDMASK_ITEM` |
| Love Potion | 爱情药剂 | `LOVEPOTION_ITEM` |
| Magical Bell | 魔法铃铛 | `LUCKYBELL_ITEM` |
| Golden Clover | 金色三叶草 | `GOLDENCLOVER_ITEM` |
| Lucky Horseshoe | 幸运马蹄铁 | `LUCKYHORSESHOE_ITEM` |
| Lucky Rabbit's Foot | 幸运兔脚 | `LUCKYRABBITFOOT_ITEM` |
| Bear Claw | 熊爪 | `BEARCLAW_ITEM` |
| Magic Crystal | 魔法水晶 | `MAGICCRYSTAL_ITEM` |
| Radagast's Isolator | 拉达加斯特的隔绝药剂 | `MAGICIMMUNITYPOTION_ITEM` |
| Magician Mirror | 魔术师之镜 | `MAGICMIRROR_ITEM` |
| Mana Restorative | 魔力恢复剂 | `MAGICPOTION_ITEM` |
| Purified Mana | 纯净魔力 | `IMPROVEDMAGICPOTION_ITEM` |
| Power Concentrate | 魔力浓缩液 | `MAGICREGENERATIONPOTION_ITEM` |
| Anti-Magic Drops | 抗魔滴剂 | `MAGICRESISTANCEPOTION_ITEM` |
| Magic Torc | 魔法颈环 | `MAGICTORC_ITEM` |
| Magical Hourglass | 魔法沙漏 | `MAGICALHOURGLASS_ITEM` |
| Magical Compass | 魔法罗盘 | `MAGICALCOMPASS_ITEM` |
| Pirate's Parrot | 海盗鹦鹉 | `PIRATEPARROT_ITEM` |
| Pirate's Leg | 海盗假腿 | `PIRATELEG_ITEM` |
| Magician Staff | 魔术师法杖 | `MAGICIANSTAFF_ITEM` |
| Mana Shard | 魔力碎片 | `MANASHARD_ITEM` |
| Assassin's Dagger | 刺客匕首 | `MASTERASSASSINDAGGER_ITEM` |
| Maul of Strength | 力量重锤 | `MAULOFSTRENGTH_ITEM` |
| Mechanical Heart | 机械之心 | `MECHANICHEART_ITEM` |
| Meteor Iron Armour | 陨铁护甲 | `METEORARMOR_ITEM` |
| Meteor Iron Helmet | 陨铁头盔 | `METEORHELMET_ITEM` |
| Mirror Cloak | 镜面斗篷 | `MIRRORCLOAK_ITEM` |
| Moon Key | 月之钥 | `MOONKEY_ITEM` |
| Singing Hat | 歌唱之帽 | `MUSICIANHAT_ITEM` |
| Nature Crown | 自然之冠 | `NATURECROWN_ITEM` |
| Necromancer's Rod | 死灵法师权杖 | `NECROMANCERROD_ITEM` |
| Stick of Ikeus | 伊凯乌斯之杖 | `IKEASTICK_ITEM` |
| Nesting Doll | 套娃 | `NESTINGDOLL_ITEM` |
| Night Robe | 暗夜长袍 | `NIGHTROBE_ITEM` |
| Night Slippers | 暗夜便鞋 | `NIGHTSLIPPERS_ITEM` |
| Scorpion Kusarigama | 蝎之锁镰 | `NINJAFLAILFIRE_ITEM` |
| Tremor Kusarigama | 震颤锁镰 | `NINJAFLAILHAND_ITEM` |
| Sub-zero Kusarigama | 零度锁镰 | `NINJAFLAILICE_ITEM` |
| Kusarigama | 锁镰 | `NINJAFLAIL_ITEM` |
| Shadow Kusarigama | 暗影锁镰 | `NINJAFLAILNIGHT_ITEM` |
| Pain Kusarigama | 痛苦锁镰 | `NINJAFLAILRAZOR_ITEM` |
| Ninja's Sandals | 忍者草鞋 | `NINJASANDALS_ITEM` |
| Patent of Nobility | 贵族敕书 | `NOBILITYPATENT_ITEM` |
| Noble's Cloak | 贵族斗篷 | `NOBLECLOAK_ITEM` |
| Noble Clothes | 贵族服饰 | `NOBLECLOTHES_ITEM` |
| Head Bag | 头颅袋 | `HEADBAG_ITEM` |
| Nunchaku | 双节棍 | `NUNCHAKU_ITEM` |
| Ogre's Head | 食人魔头颅 | `OGREHEAD_ITEM` |
| Ogre's Mace | 食人魔钉锤 | `OGREMACE_ITEM` |
| Ogre's Skin Shoes | 食人魔皮鞋 | `OGRESKINBOOTS_ITEM` |
| One-Of-Many Ring | 万中之一戒指 | `ONEOFMANYRING_ITEM` |
| Orc's Fang | 兽人獠牙 | `ORCFANG_ITEM` |
| Ornamental Buckler | 装饰圆盾 | `ORNAMENTALBUCKLER_ITEM` |
| Incrusted Sword | 镶嵌之剑 | `ORNAMENTALSWORD_ITEM` |
| Sabre | 军刀 | `PIRATESABRE_ITEM` |
| Falchion | 弯刃刀 | `FALCHIONSWORD_ITEM` |
| Owl's Head Helmet | 枭首头盔 | `OWLHELMET_ITEM` |
| Patron Cookie | 赞助者饼干 | `PATRONCOOKIE_ITEM` |
| Cheese | 奶酪 | `CHEESE_ITEM` |
| Pearl | 珍珠 | `PEARL_ITEM` |
| Phantom Shield | 幻影之盾 | `PHANTOMSHIELD_ITEM` |
| Phasing Cape | 相位披风 | `PHASINGCAPE_ITEM` |
| Phoenix Feather | 凤凰之羽 | `PHOENIXFEATHER_ITEM` |
| Soul Phylactery | 灵魂命匣 | `PHYLACTERY_ITEM` |
| Pirate's Knife | 海盗小刀 | `PIRATESKNIFE_ITEM` |
| Pitchfork | 干草叉 | `PITCHFORK_ITEM` |
| Poison Axe | 剧毒战斧 | `POISONAXE_ITEM` |
| Poisonous Extract | 剧毒提取液 | `POISONSKIN_ITEM` |
| Prayer Beads | 念珠 | `PRAYERBEADS_ITEM` |
| Protector Shield | 护卫之盾 | `PROTECTORSHIELD_ITEM` |
| Pyrope | 镁铝榴石 | `PYROPE_ITEM` |
| Pyromancer's Sceptre | 火焰术士权杖 | `PYROMANCERSPECTRE_ITEM` |
| Meteor Staff | 陨石法杖 | `METEORSTAFF_ITEM` |
| Quality Armour | 精制护甲 | `QUALITYARMOR_ITEM` |
| Quality Axe | 精制战斧 | `QUALITYAXE_ITEM` |
| Battle Rune Axe | 战斗符文斧 | `BATTLERUNEAXE_ITEM` |
| Quality Great Sword | 精制巨剑 | `QUALITYGREATSWORD_ITEM` |
| Quality Warhammer | 精制战锤 | `QUALITYWARHAMMER_ITEM` |
| Quality Helmet | 精制头盔 | `QUALITYHELMET_ITEM` |
| Quality Sandals | 精制凉鞋 | `QUALITYSANDALS_ITEM` |
| Quality Shield | 精制盾牌 | `QUALITYSHIELD_ITEM` |
| Quality Sword | 精制长剑 | `QUALITYSWORD_ITEM` |
| Quality Mace | 精制钉锤 | `QUALITYMACE_ITEM` |
| Quality Bow | 精制弓 | `QUALITYBOW_ITEM` |
| Quality Crossbow | 精制弩 | `QUALITYCROSSBOW_ITEM` |
| Bone Bow | 骸骨弓 | `BONEBOW_ITEM` |
| Bone Crossbow | 骸骨弩 | `BONECROSSBOW_ITEM` |
| Vampiric Crossbow | 吸血弩 | `VAMPIRECROSSBOW_ITEM` |
| Golden Bow | 黄金弓 | `GOLDENBOW_ITEM` |
| Demon's Bow | 恶魔之弓 | `DEMONBOW_ITEM` |
| Bow of Grasses | 芳草之弓 | `FORESTBOW_ITEM` |
| Sniper Pistol | 狙击手枪 | `SNIPERPISTOL_ITEM` |
| Repeater | 连发手枪 | `REPEATERPISTOL_ITEM` |
| Tesla Pistol | 特斯拉手枪 | `LIGHTINGPISTOL_ITEM` |
| Silver Pistol | 白银手枪 | `SILVERPISTOL_ITEM` |
| Quality Pistol | 精制手枪 | `QUALITYPISTOL_ITEM` |
| Hand Cannon | 手炮 | `HANDCANNON_ITEM` |
| Fire Pistol | 烈焰手枪 | `FIREPISTOL_ITEM` |
| Fire Opal | 火欧泊 | `FIREOPAL_ITEM` |
| Heavy Bow | 重弓 | `HEAVYBOW_ITEM` |
| Black Ice Bow | 黑冰弓 | `ICEBOW_ITEM` |
| Ice Crossbow | 寒冰弩 | `ICECROSSBOW_ITEM` |
| Bow of Legends | 传奇之弓 | `LEGENDBOW_ITEM` |
| Night Wing | 夜翼 | `NIGHTBOW_ITEM` |
| Spider Bow | 蜘蛛弓 | `SPIDERBOW_ITEM` |
| Radiating Stone | 辐光石 | `RADIATINGSTONE_ITEM` |
| Random Item | 随机物品 | `RANDOM_ITEM` |
| Ranger's Cloak | 游侠斗篷 | `RANGERCLOAK_ITEM` |
| Ranger Shoes | 游侠之鞋 | `RANGERSHOES_ITEM` |
| Razor Edge | 剃刀之锋 | `RAZOREDGE_ITEM` |
| Razor Shurikens | 剃刀手里剑 | `RAZORSHURIKEN_ITEM` |
| Red Skull Staff | 赤颅法杖 | `REDSKULLSTAFF_ITEM` |
| Elementals Protection | 元素防护药剂 | `RESISTANCEPOTION_ITEM` |
| Stoneskin Decoction | 石肤煎剂 | `STONESKINPOTION_ITEM` |
| Ring of Agility | 敏捷戒指 | `RINGOFAGILITY_ITEM` |
| Ring of Rogue | 游荡者戒指 | `RINGOFAMBUSH_ITEM` |
| Ring of Anti-Magic | 抗魔戒指 | `RINGOFANTIMAGIC_ITEM` |
| Ring of Anti-venom | 抗毒戒指 | `RINGOFPOISONRESISTANCE_ITEM` |
| Ring of Blessings | 祝福戒指 | `RINGOFBLESSINGS_ITEM` |
| Ring of Command | 统御戒指 | `RINGOFCOMMAND_ITEM` |
| Clockwork Ring | 发条戒指 | `RINGOFGOLEM_ITEM` |
| Stone of Slimes | 史莱姆之石 | `SLIMESTONE_ITEM` |
| Ring of Lightning | 闪电戒指 | `RINGOFLIGHTING_ITEM` |
| Ring of Magic | 魔法戒指 | `RINGOFMAGIC_ITEM` |
| Ring of Protection | 防护戒指 | `RINGOFPROTECTION_ITEM` |
| Ring of Scholar | 学者戒指 | `RINGOFSCHOLAR_ITEM` |
| Ring of Sleeper | 沉睡者戒指 | `RINGOFSLEEPER_ITEM` |
| Ring of Speed | 速度戒指 | `RINGOFSPEED_ITEM` |
| Ring of Strength | 力量戒指 | `RINGOFSTRENGTH_ITEM` |
| Ruby | 红宝石 | `RUBY_ITEM` |
| Sapphire | 蓝宝石 | `SAPPHIRE_ITEM` |
| Sea Shell | 贝壳 | `SEASHELL_ITEM` |
| Sacrificial Mask | 献祭面具 | `SACRIFICIALMASK_ITEM` |
| Sai | 铁尺 | `SAI_ITEM` |
| Sailor's Sandals | 水手凉鞋 | `SAILORSANDALS_ITEM` |
| Saint's Warhammer | 圣徒战锤 | `SAINTWARHAMMER_ITEM` |
| Samurai Armour | 武士甲 | `SAMURAIARMOR_ITEM` |
| General Samurai Armour | 武士大将甲 | `SAMURAIGENERALARMOR_ITEM` |
| Noble Samurai Armour | 贵族武士甲 | `SAMURAINOBLEARMOR_ITEM` |
| Scythe | 长柄镰刀 | `SCYTHE_ITEM` |
| Seaweed | 海藻 | `SEAWEED_ITEM` |
| Seedling | 幼苗 | `SEEDLING_ITEM` |
| Mackerel | 鲭鱼 | `FISHBLUE_ITEM` |
| Red Snapper | 红鲷鱼 | `FISHRED_ITEM` |
| King Tuna | 金枪鱼王 | `FISHGOLD_ITEM` |
| Seer's Hat | 先知帽 | `SEERHAT_ITEM` |
| Serpent Staff | 蛇之法杖 | `SERPENTSTAFF_ITEM` |
| Staff Of Hippocrates | 希波克拉底之杖 | `HIPPOCRATESSTAFF_ITEM` |
| Shadow Hand | 暗影之手 | `SHADOWHAND_ITEM` |
| Shadow Hood | 暗影兜帽 | `SHADOWHOOD_ITEM` |
| Shadow Mask | 暗影面具 | `SHADOWMASK_ITEM` |
| Shard Blade | 碎晶之刃 | `SHARDBLADE_ITEM` |
| Shield of Ages | 岁月之盾 | `SHIELDOFAGES_ITEM` |
| Guardian of Faith | 信仰守护者 | `SHIELDOFFAITH_ITEM` |
| Shimmer | 微光 | `SHIMMER_ITEM` |
| Shitanto | 希坦刀 | `SHITANTO_ITEM` |
| Shuko | 手甲钩 | `SHUKO_ITEM` |
| Silver Bar | 银锭 | `SILVERBAR_ITEM` |
| Silver Sword | 白银之剑 | `SILVERSWORD_ITEM` |
| Skull Belt | 骷髅腰带 | `SKULLBELT_ITEM` |
| Souls Collector | 灵魂收集器 | `SOULCOLLECTOR_ITEM` |
| Captured Soul | 被捕获的灵魂 | `SOUL_ITEM` |
| Souls Bell | 灵魂之铃 | `SOULSBELL_ITEM` |
| Elixir of Swiftness | 迅捷灵药 | `SPEEDPOTION_ITEM` |
| Time Substance | 时间物质 | `TIMEPOTION_ITEM` |
| Scroll of {0} | {0}卷轴 | `SPELLSCROLL_OF_S_ITEM` |
| Sphere of Magic | 魔法宝珠 | `SPHEREOFMAGIC_ITEM` |
| Sphinx's Stone | 斯芬克斯之石 | `SPHINXSTONE_ITEM` |
| Living Fire | 活火 | `LIVINGFIRE_ITEM` |
| Sprite Stones | 精灵石 | `SPRITESTONES_ITEM` |
| Staff of Striking | 打击之杖 | `STAFFOFSTRIKING_ITEM` |
| Brute's Brew | 蛮力药液 | `STRENGTHPOTION_ITEM` |
| Blurry Infuse | 朦胧浸剂 | `RANGEDDEFENCEPOTION_ITEM` |
| Standstill Liquid | 定息药液 | `PRECISIONPOTION_ITEM` |
| Study Book | 研习书 | `STUDYBOOK_ITEM` |
| Suppressing Chain | 压制锁链 | `SUPPRESSINGCHAIN_ITEM` |
| Swamp Berries | 沼泽浆果 | `SWAMPBERRIES_ITEM` |
| Swamp Mace | 沼泽钉锤 | `SWAMPMACE_ITEM` |
| Tear of God | 神之泪 | `TEAROFGOD_ITEM` |
| Krill's Teddy | 克里尔的泰迪熊 | `TEDDY_ITEM` |
| Teeth Mace | 獠牙钉锤 | `TEETHMACE_ITEM` |
| Templar Knight's Shield | 圣殿骑士之盾 | `TEMPLARKNIGHTSHIELD_ITEM` |
| Bracelet of Thorns | 荆棘手镯 | `THORNBRACELET_ITEM` |
| Three Pearls Shield | 三珠之盾 | `THREEPEARLSSHIELD_ITEM` |
| Armour of Toxicity | 剧毒护甲 | `TOXICARMOR_ITEM` |
| Helmet of Toxicity | 剧毒头盔 | `TOXICHELMET_ITEM` |
| Tribal Necklace | 部族项链 | `TRIBALNECKLACE_ITEM` |
| Troll's Skin Shoes | 巨魔皮鞋 | `TROLLSKINSHOES_ITEM` |
| Undead Bane | 亡灵克星 | `UNDEADBANE_ITEM` |
| Crown of The Undead | 亡灵之冠 | `UNDEADCROWN_ITEM` |
| Undertaker's Coat | 殡葬师外套 | `UNDERTAKERCOAT_ITEM` |
| Inferno Sceptre | 炼狱权杖 | `UNDERWORLDSCEPTRE_ITEM` |
| Valentine's Rose | 情人玫瑰 | `VALENTINEROSE_ITEM` |
| Vampire's Kiss | 吸血鬼之吻 | `VAMPIREKISS_ITEM` |
| Vengeance | 复仇 | `VENGEANCESHIELD_ITEM` |
| Vial of Blood | 瓶装鲜血 | `VIALOFBLOODPOTION_ITEM` |
| Nimbus Mushroom | 灵光菇 | `WANNI_ITEM` |
| Clan's War Drum | 氏族战鼓 | `WARDRUM_ITEM` |
| Warhorn | 战争号角 | `WARHORN_ITEM` |
| Wizard's Cloak | 巫师斗篷 | `WIZARDCLOAK_ITEM` |
| Wolf's Shield | 狼之盾 | `WOLFSHIELD_ITEM` |
| World Tree's Leaves | 世界树之叶 | `WORLDTREEBRANCH_ITEM` |
| Zombie's Brain | 僵尸之脑 | `ZOMBIEBRAIN_ITEM` |
| Zombie's Hand | 僵尸之手 | `ZOMBIEHAND_ITEM` |
| Zombie's Heart | 僵尸之心 | `ZOMBIEHEART_ITEM` |
| Zombie's Leg | 僵尸之腿 | `ZOMBIELEG_ITEM` |
| Zombie's Meat | 僵尸腐肉 | `ZOMBIEMEAT_ITEM` |
| Dragon's Skull | 龙之颅骨 | `DRAGONSKULL_ITEM` |
| Pure Iron | 纯铁 | `PUREIRON_ITEM` |
| Ancient Coal | 远古煤炭 | `ANCIENTCOAL_ITEM` |
| Liver-worm | 肝虫 | `LIVERWORM_ITEM` |
| Demon's Crystal | 恶魔水晶 | `BLOODCRYSTAL_ITEM` |
| Spider Fangs | 蜘蛛毒牙 | `SPIDERFANGS_ITEM` |
| Volcano Crystal | 火山水晶 | `VOLCANOCRYSTAL_ITEM` |
| Bone Powder | 骨粉 | `BONEPOWDER_ITEM` |
| Vampire Ash | 吸血鬼灰烬 | `VAMPIREASH_ITEM` |
| Deep Potatoe | 地底薯 | `DEEPPOTATO_ITEM` |
| Star Flower | 星花 | `STARFLOWER_ITEM` |
| Copper | 铜 | `COPPER_ITEM` |
| Pyradyne | 派拉丁 | `PYRADYNE_ITEM` |
| Black Yarrow | 黑蓍草 | `BLACKYARROW_ITEM` |
| Poison Basil | 毒罗勒 | `POISONBASIL_ITEM` |
| Black Ice | 黑冰 | `BLACKICE_ITEM` |
| Black Gold | 黑金 | `BLACKGOLD_ITEM` |
| Blackheart Stone | 黑心石 | `BLACKHEARTSTONE_ITEM` |
| Sulphur | 硫磺 | `SULPHUR_ITEM` |
| Devil's Onion | 恶魔洋葱 | `DEVILONION_ITEM` |
| Lead | 铅 | `LEAD_ITEM` |
| Amber | 琥珀 | `AMBER_ITEM` |
| Quartz | 石英 | `QUARTZ_ITEM` |
| Silk Twine | 丝线 | `SILKTWINE_ITEM` |
| Toadstool | 毒蘑菇 | `TOADSTOOL_ITEM` |
| Butter-worms | 黄油虫 | `BUTTERWORMS_ITEM` |
| Night Gem | 夜之宝石 | `NIGHTGEM_ITEM` |
| Blood Berries | 血浆果 | `BLOODBERRIES_ITEM` |
| Jade Stone | 玉石 | `JADE_ITEM` |
| Salamander's Egg | 火蜥蜴卵 | `SALAMANDEREGG_ITEM` |
| Elowan Roots | 埃洛万根 | `ELOWANROOTS_ITEM` |
| Lich's Skull | 巫妖颅骨 | `LICHSKULL_ITEM` |
| King's Foil | 王叶草 | `KINGSFOIL_ITEM` |
| Fairy Sage | 妖精鼠尾草 | `FAIRYSAGE_ITEM` |
| Witch Orchid | 女巫兰 | `WITCHORCHID_ITEM` |
| Slik-spider Web | 丝蛛网 | `SILKSPIDERWEB_ITEM` |
| Tube-shrooms | 管状蘑菇 | `TUBESHROOMS_ITEM` |
| Tropical Frog | 热带蛙 | `TROPICALFROG_ITEM` |
| Slime Goo | 史莱姆黏液 | `SLIMEGOO_ITEM` |
| Pointy Peppers | 尖椒 | `POINTYPEPPERS_ITEM` |
| Dragon Fruit | 火龙果 | `DRAGONFRUIT_ITEM` |
| Cuckoo Egg | 杜鹃卵 | `CUCKOOEGG_ITEM` |
| Circle Mushrooms | 环生蘑菇 | `CIRLEMUSHROOMS_ITEM` |
| Golden Grapes | 金葡萄 | `GOLDENGRAPES_ITEM` |
| Moonlight Grass | 月光草 | `MOONLIGHTGRASS_ITEM` |
| Ent Leaves | 树人之叶 | `ENTLEAVES_ITEM` |
| Silver Lettuce | 银叶莴苣 | `SILVERLETTUCE_ITEM` |
| Dragon Scales | 龙鳞 | `DRAGONSCALES_ITEM` |
| Magnesium | 镁 | `MAGNESIUM_ITEM` |
| Mithril | 秘银 | `MITHRIL_ITEM` |
| Thick Leather | 厚皮革 | `THICKLEATHER_ITEM` |
| Meteor Metal | 陨铁 | `METEORMETAL_ITEM` |
| Mistletoe | 槲寄生 | `MISTLETOE_ITEM` |
| White Yarrow | 白蓍草 | `WHITEYARROW_ITEM` |

## 技能、特性与物品套装 / Skills, traits and item sets

| English | 中文 | 文本键 |
| --- | --- | --- |
| Corrosive Blood | 腐蚀之血 | `ACIDBLOOD` |
| Death Fog | 死亡迷雾 | `ACIDCLOUD_SPELL` |
| Acid Grenade | 酸液手雷 | `ACIDGRENADE_SPELL` |
| Acid Spit | 喷吐酸液 | `ACIDSPITRANGEDATTACK` |
| Acid Splash | 酸液飞溅 | `ACIDSPLASH_SPELL` |
| Acid Wave | 酸液波 | `ACIDWAVE_SPELL` |
| Adrenaline | 肾上腺素 | `ADRENALINE` |
| Alchemy | 炼金术 | `ALCHEMY` |
| Bad Luck | 厄运 | `BADLUCK` |
| Horrific Scream | 恐怖尖啸 | `BANSHEESCREAMWAVE_SPELL` |
| Roar | 咆哮 | `ROAR_SPELL` |
| Barkskin | 树皮术 | `BARKSKIN_SPELL` |
| Battle Forged | 久经战阵 | `BATTLEFORGED` |
| Demonborn | 魔裔 | `CHAOSCHOSEN` |
| Alpha Rat | 首领鼠 | `RATALPHA` |
| Beta Rat | 从属鼠 | `RATBETA` |
| Gambler | 赌徒 | `GAMBLER` |
| Focused | 专注 | `FOCUSED` |
| Battle Frenzy | 战斗狂乱 | `BATTLEFRENZY` |
| Battle Frenzy Aura | 战斗狂乱光环 | `BATTLEFRENZYAURA` |
| Beast | 野兽 | `BEAST` |
| Bees Swarm | 蜂群 | `BEESSWARM_SPELL` |
| Berserker | 狂战士 | `BERSERKER` |
| Big Target | 大型目标 | `BIGTARGET` |
| Tasty | 美味 | `TASTY` |
| Swiftly | 敏捷迅速 | `SWIFT` |
| Black Dragon Form | 黑龙形态 | `BLACKDRAGONSELFPOLYMORPH_SPELL` |
| Bless | 祝福术 | `BLESS_SPELL` |
| Silence | 沉默术 | `SILENCE_SPELL` |
| Blessed | 祝福 | `BLESSED` |
| Vitalized | 生命充盈 | `BLOODMAGIC` |
| Berserker's Rage | 狂战士之怒 | `BERSERKERRAGE` |
| Blood Moon | 血月 | `BLOODMOON_SPELL` |
| Battle Rage | 战斗狂怒 | `BLOODLUST` |
| Bloodlust | 嗜血 | `BLOODTHIRST` |
| Brave | 勇敢 | `BRAVE` |
| Arachnophobia | 蜘蛛恐惧症 | `ARACHNOPHOBIA` |
| Burning Skulls | 燃烧颅骨 | `BURNINGSKULLS` |
| Bear Form | 熊形态 | `CAVEBEARSELFPOLYMORPH_SPELL` |
| Chain Lightning | 连锁闪电 | `CHAINLIGHTING_SPELL` |
| Champion | 勇士 | `CHAMPIONGLOBAL` |
| Nature's Luck | 自然眷顾 | `NATURELUCKGLOBAL` |
| Motivated | 斗志昂扬 | `CHAMPION` |
| Chaos Storm | 混沌风暴 | `CHAOSSTORM` |
| Charisma | 魅力 | `CHARISMA` |
| Charm | 魅惑 | `CHARM` |
| Chill Touch | 寒冷之触 | `CHILLTOUCH_SPELL` |
| Force Push | 念力推击 | `FORCEPUSH_SPELL` |
| Cleanse | 净化术 | `CLEANSE_SPELL` |
| Cleave | 顺劈 | `CLEAVE` |
| Tenacity | 坚韧 | `TENACITY` |
| Cluster Bomb | 集束炸弹 | `CLUSTERBOMB` |
| Freezing Cold | 严寒 | `COLDGLOBAL` |
| Cold Resistance | 寒冷抗性 | `COLDRESISTANCE` |
| Cold Vulnerability | 寒冷易伤 | `COLDVULNERABILITY` |
| Collector | 收藏家 | `COLLECTOR` |
| Construct | 构装体 | `CONSTRUCT` |
| Consume Corpse | 吞食尸体 | `CONSUMECORPSE_SPELL` |
| Command Construct | 控制构装体 | `CONTROLCONSTRUCT_SPELL` |
| Command Elemental | 控制元素生物 | `CONTROLELEMENTAL_SPELL` |
| Command Plant | 控制植物 | `CONTROLPLANT_SPELL` |
| Command Undead | 控制亡灵 | `CONTROLUNDEAD_SPELL` |
| Coward | 怯懦 | `COWARD` |
| Mercenary | 雇佣兵 | `MERCENARY` |
| Crippling Shot | 致残射击 | `CRIPPLINGSHOT` |
| Precision | 精准 | `CRITICALHIT` |
| Crusader | 十字军 | `CRUSADER` |
| Crusher | 粉碎者 | `CRUSHER` |
| Curse | 诅咒术 | `CURSE_SPELL` |
| Dark Awakening | 黑暗觉醒 | `DARKBLESSING` |
| Sharp Claws | 利爪 | `SHARPCLAWS` |
| Hard Shell | 硬壳 | `HARDSHELL` |
| Darkness | 黑暗 | `DARKNESSGLOBAL` |
| Death Ray | 死亡射线 | `DEATHRAYRANGEDATTACK` |
| Death Beam | 死亡光束 | `DEATHRAYSPELL` |
| Acid Beam | 酸液光束 | `PLAGUEACIDRAYSPELL` |
| Freezing Beam | 冰冻光束 | `FREEZINGRAYSPELL` |
| Decay | 腐朽 | `DECAY` |
| Silenced | 沉默 | `SILENCED` |
| Decay | 腐朽 | `DECAY_SPELL` |
| Hold | 定身术 | `HOLDPERSON_SPELL` |
| Taunt | 嘲讽 | `TAUNT_SPELL` |
| Demon | 恶魔 | `DEMON` |
| Demons Pact | 恶魔契约 | `DEMONPACT` |
| Broken Heart | 心碎 | `BROKENHEART` |
| Crystal Battery | 水晶电池 | `DEMONICBATTERY` |
| Demons Realm | 恶魔领域 | `DEMONSREALMGLOBAL` |
| Mana Field | 魔力场 | `MANAFIELDGLOBAL` |
| Fear Attack | 恐惧攻击 | `DESPAIRATTACK` |
| Detonate | 引爆 | `DETONATE_SPELL` |
| War Bear Form | 战熊形态 | `DIREBEARSELFPOLYMORPH_SPELL` |
| Disease Spreading | 疾病传播 | `DISEASE_SPREAD` |
| Paralyze | 麻痹 | `PARALYZE` |
| Fear | 恐惧 | `FEAR` |
| Entangle | 缠绕 | `ENTANGLE` |
| Ensnare | 网缚 | `ENSNARE` |
| Push | 推开 | `PUSH` |
| Stun | 击晕 | `STUN` |
| Disease Aura | 疾病光环 | `DISEASEAURA` |
| Fear Aura | 恐惧光环 | `FEARAURA` |
| Disease Carrier | 疾病携带者 | `DISEASECARRIER` |
| Disintegration | 解离术 | `DISINTEGRATION_SPELL` |
| Dispel Magic | 驱散魔法 | `DISPELMAGIC_SPELL` |
| Magic Burn | 魔力灼伤 | `DISTURBEDMAGIC` |
| Magic Burn Attack | 魔力灼伤攻击 | `DISTURBINGMAGICATTACK` |
| Divine Shield | 神圣护盾 | `DIVINESHIELD_SPELL` |
| Double Attack | 双重攻击 | `DOUBLEATTACK` |
| Double Damage | 双倍伤害 | `DOUBLEDAMAGE` |
| Pushing Attack | 推击 | `PUSHINGATTACK` |
| Drunkard | 酒鬼 | `DRUNKARD` |
| Dual Wield | 双持 | `DUALWIELD` |
| Archer | 弓箭手 | `BOWEQUIP` |
| Dwarven Ale | 矮人麦酒 | `DWARVENALE_SPELL` |
| Earth Quake | 地震 | `EARTHQUAKEGLOBAL` |
| Elemental | 元素生物 | `ELEMENTAL` |
| Elementals Resistance | 元素抗性 | `ELEMENTALSRESISTANCE` |
| Elite | 精英 | `ELITE` |
| Enhanced Armour | 强化护甲 | `ENHANCEDARMOR` |
| Enhanced Weapon | 强化武器 | `ENHANCEDWEAPON` |
| Enslave | 奴役 | `ENSLAVE_SPELL` |
| Tame Beast | 驯服野兽 | `TAMEBEAST_SPELL` |
| Seduce | 诱惑 | `SEDUCTION_SPELL` |
| Seduced | 受诱惑 | `SEDUCED` |
| Enslaved | 被奴役 | `ENSLAVED` |
| Tamed | 已驯服 | `TAMED` |
| Ensnare | 网缚 | `ENSNARERANGEDATTACK` |
| Entangling Roots | 根须缠绕 | `ENTANGLINGATTACK` |
| Exhausted | 疲惫 | `EXHAUSTED` |
| Exorcism | 驱魔术 | `EXORCISM_SPELL` |
| Advanced Summoning | 高等召唤术 | `EXTENDEDSUMMONS` |
| Finger of Death | 死亡一指 | `FINGEROFDEATH_SPELL` |
| Fire Aura | 火焰光环 | `FIREAURA` |
| Raise Furniture | 活化家具 | `SUMMONFURNITURESSPELL` |
| Fire Strike | 烈焰打击 | `FIREDAMAGE` |
| Fire Grenade | 燃烧手雷 | `FIREGRENADE_SPELL` |
| Fire Gun | 火枪射击 | `FIREGUNRANGEDATTACK` |
| Sniper Shot | 狙击 | `LONGFIREGUNRANGEDATTACK` |
| Fire Resistance | 火焰抗性 | `FIRERESISTANCE` |
| Flammable | 易燃 | `FIREVULNERABILITY` |
| Fireball | 火球术 | `FIREBALL_SPELL` |
| Hellish Assault | 地狱突袭 | `DEMONTELEPORTATIONSELF_SPELL` |
| Tunnel | 地底穿行 | `BURROWTELEPORTATIONSELF_SPELL` |
| Blink | 闪现 | `TELEPORTATIONSELF_SPELL` |
| Dark Vision | 黑暗视觉 | `DARKVISION_SPELL` |
| Firebolt | 火焰箭 | `FIREBOLT_SPELL` |
| Sleeping Dart | 催眠飞镖 | `SLEEPDART_SPELL` |
| Flame Wave | 烈焰波 | `FLAMEWAVE_SPELL` |
| Four Arms | 四臂 | `FOURARMS` |
| Freezing Attack | 冰冻攻击 | `FREEZINGATTACK` |
| Freezing Aura | 冰冻光环 | `FREEZINGAURA` |
| Freezing Flask | 冰冻药瓶 | `FREEZINGFLASK_SPELL` |
| Freezing Tornado | 冰冻龙卷风 | `FREEZINGTORNADO_SPELL` |
| Black Vortex | 黑色漩涡 | `BLACKVORTEX_SPELL` |
| Overloaded | 过载 | `BLACKVORTEX` |
| Freezing Wave | 冰冻波 | `FREEZINGWAVE_SPELL` |
| Gate | 传送门 | `GATE` |
| Giant's Strength | 巨人之力 | `GIANTSTRENGTH` |
| Hatch Eggs | 孵卵 | `HATCHEGGSONDEATH` |
| Executioner | 刽子手 | `HEADHUNTER` |
| Heal | 治疗术 | `HEAL_SPELL` |
| Heal Undead | 治疗亡灵 | `UNDEADHEAL_SPELL` |
| Healing Aura | 治疗光环 | `HEALINGAURA` |
| Health Potion | 生命药剂 | `HEALTHPOTION_SPELL` |
| Blood Transfusion | 输血术 | `BLOODTRANSFUSION_SPELL` |
| Magic Dust | 魔法粉尘 | `MAGICDUST_SPELL` |
| Healthy | 健康 | `HEALTHY` |
| Hero | 英雄 | `HERO` |
| Hero (non-minor) | 英雄（非次要） | `HERO_NON_MINOR` |
| Church Donation | 教会捐赠 | `HOLYCHURCHOFFERING` |
| Holy Grenade | 神圣手雷 | `HOLYGRENADE` |
| Holy Ground | 圣地 | `HOLYGROUNDGLOBAL` |
| Holy Light | 圣光 | `HOLYLIGHT` |
| Holy Strike | 神圣打击 | `HOLYSTRIKE` |
| Greater Holy Strike | 强效神圣打击 | `IMPROVEDHOLYSTRIKE` |
| Drunken Master | 醉拳大师 | `DRUNKENMASTER` |
| Holy Water | 圣水 | `HOLYWATER_SPELL` |
| Howl | 嚎叫 | `HOWL_SPELL` |
| Hypnotize | 催眠术 | `HYPNOTIZE_SPELL` |
| Greater Hypnotize | 强效催眠术 | `IMPROVEDHYPNOTIZE_SPELL` |
| Hypnotized | 被催眠 | `HYPNOTIZED` |
| Ice Shard | 冰刺 | `ICEBOLT_SPELL` |
| Phoenix | 凤凰 | `PHOENIX` |
| Non-Blocking | 不造成牵制 | `NONBLOCKING` |
| Impale | 穿刺 | `IMPALE_SPELL` |
| Nullify Magic | 魔法无效化 | `IMPROVEDDISPELMAGIC_SPELL` |
| Firestorm | 火焰风暴 | `IMPROVEDFIREBALL_SPELL` |
| Meteor Fall | 陨石天降 | `METEOR_SPELL` |
| Greater Heal | 强效治疗术 | `IMPROVEDHEAL_SPELL` |
| Greater Magic Resistance | 强效魔法抗性 | `IMPROVEDMAGICRESISTANCE` |
| Beyond the Grave | 墓外归来 | `IMPROVEDRAISEDEAD_SPELL` |
| Greater Regeneration | 强效再生 | `IMPROVEDREGENERATION` |
| Complete Regeneration | 完全再生 | `COMPLETEREGENERATION` |
| Greater Soul Capture | 强效灵魂捕获 | `IMPROVEDSOULCAPTURE` |
| Greater War Runes | 强效战争符文 | `IMPROVEDWARRUNES` |
| Warriors Clan | 战士氏族 | `RATRUNES` |
| Nobles Clan | 贵族氏族 | `IMPROVEDRATRUNES` |
| Intelligent | 聪慧 | `INTELLIGENT` |
| Corpseless | 不留尸体 | `DESTROYAFTERDEATH` |
| Creature of Night | 夜行生物 | `CREATUREOFNIGHT` |
| Snares | 捕兽夹 | `BEARTRAP` |
| Bone Trap | 骸骨陷阱 | `BONETRAP` |
| Fire Rune Trap | 火焰符文陷阱 | `RUNETRAPFIRE` |
| Freezing Rune Trap | 冰冻符文陷阱 | `RUNETRAPFREEZE` |
| Lightning Rune Trap | 闪电符文陷阱 | `RUNETRAPLIGHTING` |
| Spores | 孢子 | `SPORESTRAP` |
| Immortality | 不朽 | `ANCIENT` |
| Heretic | 异端 | `CHAOSCORRUPTED` |
| Saint | 圣徒 | `SAINT` |
| Greed | 贪婪 | `GREEDY` |
| Poison Eater | 食毒者 | `SNAKEEATER` |
| Madness | 疯狂 | `MADNESS` |
| Duelist | 决斗家 | `DUELIST` |
| Iron Lungs | 钢铁之肺 | `IRONLUNGS` |
| Cold-blooded | 冷血 | `COLDBLOOD` |
| Puppet Master | 傀儡师 | `PUPPETMASTER` |
| Sharpshooter | 神射手 | `SCOUT` |
| Savage | 野蛮 | `SAVAGE` |
| Brawler | 格斗士 | `BRAWLER` |
| Memories | 回忆 | `MEMORIES` |
| Crystal Skin | 水晶皮肤 | `CRYSTAL_SKIN` |
| Moon Mage | 月之法师 | `MOONMAGE` |
| Dance of Swords | 剑舞 | `SWORD_DANCE` |
| Intoxicated | 醉酒 | `INTOXICATED` |
| Invisible | 隐形 | `INVISIBILITY` |
| Burrow | 潜地 | `BURROW_SPELL` |
| Unburrow | 钻出地面 | `UNBURROW_SPELL` |
| Rain | 降雨 | `RAIN_SPELL` |
| Earthquake | 地震 | `EARTHQUAKE_SPELL` |
| Strong Wind | 强风 | `STRONGWIND_SPELL` |
| Invulnerability Armour | 无敌护甲 | `INVULNERABILITYARMOR_SPELL` |
| Fire Shield | 火焰护盾 | `FIREAURA_SPELL` |
| Freezing Shield | 冰冻护盾 | `FREEZINGAURA_SPELL` |
| Iron Golem Form | 钢铁魔像形态 | `IRONGOLEMSELFPOLYMORPH_SPELL` |
| Black Spider Form | 黑蜘蛛形态 | `GIANTSPIDERBLACKSELFPOLYMORPH_SPELL` |
| Bat Form | 蝙蝠形态 | `VAMPIREBATSELFPOLYMORPH_SPELL` |
| Mist Form | 迷雾形态 | `VAMPIREFOGSELFPOLYMORPH_SPELL` |
| Charge | 冲锋 | `JOUSTING` |
| Greater Charge | 强效冲锋 | `IMPROVEDJOUSTING` |
| Hit and Run | 打带跑 | `HITANDRUNATTACK` |
| Sixth Sense | 第六感 | `KIEVADE` |
| KI Master | 气功大师 | `KIMASTER` |
| Evade | 闪避 | `RATMANEVADE` |
| Better Evade | 强化闪避 | `RATMANIMPROVEDEVADE` |
| Killing Blow | 致命一击 | `KILLINGBLOW` |
| Bushido | 武士道 | `BUSHIDOKILLING` |
| Midas Touch | 点石成金 | `MIDASTOUCH` |
| Knife Throw | 飞刀投掷 | `KNIFETHROWRANGEDATTACK` |
| Heat Ray | 热能射线 | `LASERRAYRANGEDATTACK` |
| Heat Beam | 热能光束 | `LASERRAYSPELL` |
| Lay on Hands | 圣疗术 | `LAYONHANDS_SPELL` |
| Leadership | 领导力 | `LEADERSHIP` |
| Grumpy | 暴躁 | `GRUMPY` |
| Lone Hero | 孤胆英雄 | `SINGLEUNIT` |
| Limited Supply | 补给有限 | `LIMITEDSUPPLY` |
| Pack Master | 群鼠统领 | `SLAVEMASTER` |
| Brainwash | 洗脑 | `DESERTIONBRAINWASH` |
| Intimidate | 威吓 | `DESERTIONINTIMIDATE` |
| Tranquility | 宁静 | `DESERTIONTRANQUILITY` |
| Drunkard | 酒鬼 | `DESERTIONDRUNKARD` |
| Seduction | 诱惑 | `DESERTIONSEDUCTION` |
| Pack Master | 群鼠统领 | `DESERTIONSLAVEMASTER` |
| Song of Bravery | 勇气之歌 | `DESERTIONSONGOFSIREN` |
| Hypnotize | 催眠术 | `DESERTIONHYPNOTIZE` |
| Prayer | 祈祷 | `DESERTIONPRAYER` |
| Drugs | 药物 | `DESERTIONDRUGS` |
| Warboss | 战争头目 | `WARBOSS` |
| Warchief | 战争酋长 | `IMPROVEDWARBOSS` |
| Vampiric Mist | 吸血迷雾 | `LIFEDRAINCLOUD_SPELL` |
| Holy Protection | 神圣庇护 | `HOLYPROTECTION` |
| Lightning Strike | 闪电打击 | `LIGHTINGATTACK` |
| Lightning Aura | 闪电光环 | `LIGHTINGAURA` |
| Lightning | 闪电 | `LIGHTINGRANGEDATTACK` |
| Lightning Resistance | 闪电抗性 | `LIGHTINGRESISTANCE` |
| Lightning Vulnerability | 闪电易伤 | `LIGHTINGVULNERABILITY` |
| Liquid Fire | 液态火焰 | `LIQUIDFIRE_SPELL` |
| Lightning Bottle | 闪电瓶 | `LIGHTINGBOTTLE_SPELL` |
| Shoot Arrow | 射箭 | `LONGRANGEDATTACK` |
| Multi-Shot Arrow | 多重射箭 | `MULTILONGRANGEDATTACK` |
| Gold | 金币 | `LOOT` |
| Luck | 幸运 | `LUCK` |
| Magic Channel | 魔力传导 | `MAGICCHANNEL_SPELL` |
| Magic Immunity | 魔法免疫 | `MAGICIMMUNITY` |
| Magic Missile | 魔法飞弹 | `MAGICMISSLERANGEDATTACK` |
| Magic Source | 魔力源泉 | `MAGICREGENERATIONAURA` |
| Magic Resistance | 魔法抗性 | `MAGICRESISTANCE` |
| Traps Resistance | 陷阱抗性 | `TRAPSRESISTANCE` |
| Magic Shield | 魔法护盾 | `MAGICSHIELD` |
| Magic Shield | 魔法护盾 | `MAGICSHIELD_SPELL` |
| Reflection Shield | 反射护盾 | `REFLECTIONMAGICSHIELD_SPELL` |
| Magic Vulnerability | 魔法易伤 | `MAGICVULNERABILITY` |
| Magical Armour | 魔法护甲 | `MAGICALARMOR` |
| Magical Weapon | 魔法武器 | `MAGICALWEAPON` |
| Mark of Pain | 痛苦印记 | `MARKOFDEATH_SPELL` |
| Mass Bless | 群体祝福术 | `MASSBLESS_SPELL` |
| Nightmares | 梦魇 | `MASSNIGHTMARES_SPELL` |
| Mass Slow | 群体迟缓术 | `MASSSLOW_SPELL` |
| Mass Confuse | 群体混乱术 | `MASSCONFUSE_SPELL` |
| Piercing Magic | 穿透魔法 | `MASSPIERCINGMAGIC_SPELL` |
| Mass Stoneskin | 群体石肤术 | `MASSSTONESKIN_SPELL` |
| Mass Black Widow Venom | 群体黑寡妇毒液 | `MASSWIDOWVENOM_SPELL` |
| Arcane Master | 奥术大师 | `MASTERMAGICIAN` |
| Raw Meat Diet | 生肉食性 | `MEATDIET` |
| Meditate | 冥想 | `MEDITATE_SPELL` |
| Blood Sacrifice | 血祭 | `BLOODSACRIFICE_SPELL` |
| Lightning | 闪电 | `MEDIUMLIGHTINGRANGEDATTACK` |
| Shoot Arrow | 射箭 | `MEDIUMRANGEDATTACK` |
| Multi-Shot Arrow | 多重射箭 | `MULTIMEDIUMRANGEDATTACK` |
| Merchant | 商人 | `MERCHANT` |
| Metal Net | 金属网 | `METALNET` |
| Knockout Gas | 昏迷毒气 | `KNOCKOUTGAS` |
| Mind Blast | 心灵冲击 | `MINDBLAST_SPELL` |
| Devour | 吞噬 | `SANDWORMCONSUME_SPELL` |
| Ironmind | 钢铁意志 | `MIND_SPELLSIMMUNITY` |
| Team Morale (Happy) | 队伍士气（愉快） | `MORALEHAPPY` |
| Team Morale (Neutral) | 队伍士气（平静） | `MORALENEUTRAL` |
| Team Morale (Regretful) | 队伍士气（懊悔） | `MORALEUNHAPPY` |
| Team Morale (Very Happy) | 队伍士气（非常愉快） | `MORALEVERYHAPPY` |
| Multi-Attack | 多重攻击 | `MULTIATTACK` |
| Multi Fire Gun | 多重火枪射击 | `MULTIFIREGUNRANGEDATTACK` |
| Multi Knife Throw | 多重飞刀投掷 | `MULTIKNIFETHROWRANGEDATTACK` |
| Multi Shuriken Throw | 多重手里剑投掷 | `MULTISHURIKENTHROWRANGEDATTACK` |
| Shuriken Throw | 手里剑投掷 | `SHURIKENTHROWRANGEDATTACK` |
| Multi Magic Missile | 多重魔法飞弹 | `MULTIMAGICMISSLERANGEDATTACK` |
| Magic Regeneration | 魔法再生 | `MULTIMAGICREGENERATION` |
| Friends of Forest | 森林之友 | `NATURECALL_SPELL` |
| Dance Macabre | 死亡之舞 | `DANCEMACABRECALL_SPELL` |
| Nature Wisdom | 自然智慧 | `NATUREWISDOM` |
| No Damage Attack | 无伤害攻击 | `NODAMAGEATTACK` |
| Static Magic | 魔法停滞 | `NOMAGICREGENERATION` |
| No Melee Attack | 无法近战 | `NOMELEEATTACK` |
| Noble | 贵族 | `NOBILITY` |
| Nuke | 核爆 | `NUKE_SPELL` |
| Paralyzed | 麻痹 | `PARALYZED` |
| Paralyzing Attack | 麻痹攻击 | `PARALYZINGATTACK` |
| Parry | 招架 | `PARRY` |
| Passive | 被动 | `PASSIVE` |
| Physical Resistance | 物理抗性 | `PHYSICALRESISTANCE` |
| Retribution | 惩戒 | `RETRIBUTION_SPELL` |
| Polymorph | 变形术 | `PIGPOLYMORPH_SPELL` |
| Plant | 植物 | `PLANT` |
| Poison Aura | 剧毒光环 | `POISONAURA` |
| Poison Cloud | 毒云 | `POISONCLOUD_SPELL` |
| Poison Flask | 毒药瓶 | `POISONFLASK_SPELL` |
| Poison Grenade | 毒气手雷 | `POISONGRENADE_SPELL` |
| Poison Immunity | 毒素免疫 | `POISONIMMUNITY` |
| Poison Resistance | 毒素抗性 | `POISONRESISTANCE` |
| Fine Senses | 敏锐感官 | `SHARPSENSES` |
| Light Source | 光源 | `LIGHTSOURCE` |
| Detector | 探测者 | `DETECTOR` |
| Poison Vulnerability | 毒素易伤 | `POISONVULNERABILITY` |
| Reloading | 装填中 | `RELOADING` |
| Poisonous Attack | 毒素攻击 | `POISONOUSATTACK` |
| Venomous Attack | 剧毒攻击 | `IMROVEDPOISONOUSATTACK` |
| Possession | 附身术 | `POSSESS_SPELL` |
| Possessed | 被附身 | `POSSESSED` |
| Power Strike | 强力打击 | `POWERSTRIKEATTACK` |
| Shield Bash | 盾击 | `SHIELDBASHATTACK` |
| Prayer | 祈祷 | `PRAYER_SPELL` |
| Clairvoyance | 灵视术 | `CLAIRVOYANCE_SPELL` |
| Sharp Eyes | 锐眼术 | `SHARPEYES_SPELL` |
| Scan | 扫描 | `SCANSENSOR_SPELL` |
| Projectiles Resistance | 投射物抗性 | `PROJECTILESRESISTANCE` |
| Projectiles Reflection | 投射物反弹 | `ARROWREFLECTION` |
| Purple Heart | 紫心勋章 | `PURPLEHEART` |
| Quadruple Attack | 四重攻击 | `QUADRUPLEATTACK` |
| Quickness | 迅捷 | `QUICKNESS` |
| Quicksilver Armour | 水银护甲 | `QUICKSILVER` |
| Warcry | 战吼 | `RALLY_SPELL` |
| Reaper | 收割者 | `REAPER` |
| Recovery | 恢复 | `RECOVERY` |
| Regeneration | 再生 | `REGENERATION` |
| Regrowth | 复生 | `REGROWTH` |
| Divine Intervention | 神圣干预 | `DIVINEINTERVENTION` |
| Regular | 正规军 | `REGULAR` |
| Reinforced | 加固 | `REINFORCED` |
| Reinforced Ale | 烈性麦酒 | `REINFORCEDDWARVENALE_SPELL` |
| Call Reinforcements | 呼叫援军 | `REINFORCEMENTSCALL_SPELL` |
| Rats Swarm | 鼠群 | `RATSWARM_SPELL` |
| Repair | 修复 | `REPAIR_SPELL` |
| Rune of Fire | 火焰符文 | `RUNEOFFIRE_SPELL` |
| Rune of Immolation | 献祭之焰符文 | `RUNEOFIMMOLATION_SPELL` |
| Rune of Freeze | 冰冻符文 | `RUNEOFFREEZE_SPELL` |
| Rune of Heal | 治疗符文 | `RUNEOFHEAL_SPELL` |
| Rune of Stone | 岩石符文 | `RUNEOFSTONE_SPELL` |
| Rune of Frenzy | 狂乱符文 | `RUNEOFFRENZY_SPELL` |
| Rune of Lightning | 闪电符文 | `RUNEOFLIGHTING_SPELL` |
| Rune of Poison | 剧毒符文 | `RUNEOFPOISON_SPELL` |
| Sacrifice | 献祭 | `SACRIFICE_SPELL` |
| Run | 奔跑 | `RUN_SPELL` |
| Sea Dog | 老海狗 | `SEADOGS` |
| Sea Sickness | 晕船 | `SEASICKNESS` |
| Sea Battle | 海战 | `SEASICKNESSGLOBAL` |
| Segmented Move | 分段移动 | `SEGMENTEDMOVE` |
| Shield Breaker | 破盾者 | `SHIELDBREAKER` |
| Sleep | 睡眠 | `SLEEP` |
| Clumsy | 笨拙 | `SLOWATTACK` |
| Slow | 迟缓术 | `SLOW_SPELL` |
| Confuse | 混乱术 | `CONFUSE_SPELL` |
| Song of Fear | 恐惧之歌 | `SONGOFFEAR_SPELL` |
| Song of Bravery | 勇气之歌 | `SONGOFSIREN_SPELL` |
| Release Swarm | 释放蜂群 | `SPAWN_WASP_ON_DEATH` |
| Sacred Armour | 神圣护甲 | `SPECIALARMOR` |
| Sacred Weapon | 神圣武器 | `SPECIALWEAPON` |
| Spikes | 尖刺 | `SPIKES` |
| Riposte | 还击 | `RIPOSTE` |
| Stationary | 固定不动 | `STATIONARY` |
| Steal Experience | 窃取经验 | `STEALEXPERIENCE_SPELL` |
| Soul Stealer | 窃魂者 | `STEALSOULATTACK` |
| Steal Item | 偷取物品 | `STEALITEM_SPELL` |
| Shadow Hand | 暗影之手 | `SHADOWHAND_STEAL_ITEM_SPELL` |
| Infravision | 红外视觉 | `STEALTHATTACK` |
| Stinky | 恶臭 | `STINKY` |
| Stone Form | 岩石形态 | `STONEFORM` |
| Burrowed | 潜地中 | `BURROWED` |
| Petrification | 石化 | `STONEFORMAFTERDEATH` |
| Stone Throw | 投石 | `STONETHROWRANGEDATTACK` |
| Stoneskin | 石肤术 | `STONESKIN_SPELL` |
| Strong Roots | 强韧根须 | `STRONGROOTS` |
| Stunning Attack | 击晕攻击 | `STUNNINGATTACK` |
| Stupidity | 愚笨 | `STUPIDITY` |
| Summon Avatar | 召唤化身 | `SUMMONAVATARS_SPELL` |
| Summon Illusions | 召唤幻象 | `SUMMONILLUSIONS_SPELL` |
| Place Mines | 布设地雷 | `SUMMONDWARFMINES_SPELL` |
| Place Sentry Gun | 架设哨戒炮 | `SUMMONDWARFSENTRYGUNS_SPELL` |
| Place Snares | 布设捕兽夹 | `SUMMONBEARTRAPS_SPELL` |
| Place Bone Trap | 布设骸骨陷阱 | `SUMMONBONETRAPS_SPELL` |
| Place Fire Rune | 布设火焰符文 | `SUMMONRUNETRAPSFIRE_SPELL` |
| Place Freezing Rune | 布设冰冻符文 | `SUMMONRUNETRAPSFREEZE_SPELL` |
| Place Lightning Rune | 布设闪电符文 | `SUMMONRUNETRAPSLIGHTING_SPELL` |
| Place Gunpowder Barrel | 放置火药桶 | `SUMMONEXPLOSIVEBARREL_SPELL` |
| Place Spores | 布设孢子 | `SUMMONSPORESTRAPS_SPELL` |
| Summon {0} | 召唤{0} | `SUMMON_S_SPELL` |
| Summoned | 召唤物 | `SUMMONED` |
| Survivor | 幸存者 | `SURVIVOR` |
| Wanted | 被通缉 | `WANTED` |
| Strong | 强壮 | `STRONG` |
| Feral | 野性 | `FERAL` |
| Fire Starter | 纵火者 | `FIRESTARTER` |
| (trait) | （特性） | `EMPTYTRAIT` |
| Maimed | 伤残 | `MAIMED` |
| Guardian | 守护者 | `DEFENDER` |
| Wild Mage | 狂野法师 | `WILDMAGE` |
| Fatso | 胖子 | `FATSO` |
| Claustrophobia | 幽闭恐惧症 | `CLAUSTROPHOBIA` |
| Die Hard | 顽强不屈 | `DIEHARD` |
| Loyal | 忠诚 | `LOYAL` |
| Deep Snow | 深雪 | `SNOWGLOBAL` |
| Slippery | 湿滑 | `SLIPPERYGLOBAL` |
| Desert Sun | 沙漠烈日 | `DESERTSUNGLOBAL` |
| Strong Wind | 强风 | `STRONGWINDGLOBAL` |
| Fog | 迷雾 | `FOG_SPELL` |
| Rain | 降雨 | `RAINGLOBAL` |
| Storm | 风暴 | `STORMGLOBAL` |
| Incendiary Cloud | 焚烧云 | `INCENDIARYCLOUDGLOBAL` |
| Acid Rain | 酸雨 | `ACIDRAINGLOBAL` |
| Blizzard | 暴风雪 | `BLIZZARDGLOBAL` |
| Teleportation | 传送术 | `TELEPORTATION_SPELL` |
| Advanced Teleportation | 高等传送术 | `IMPROVEDTELEPORTATION_SPELL` |
| Tentacle Whip | 触手鞭击 | `TENTACLEWHIPRANGEDATTACK` |
| Terror | 恐怖 | `TERRORGLOBAL` |
| Terror | 恐怖 | `TERROR` |
| Thick Hide | 厚皮 | `THICKHIDE` |
| Screaming Skull | 尖啸颅骨 | `THROWSCREAMINGSKULL_SPELL` |
| Time Shift | 时间偏移 | `TIMESHIFT_SPELL` |
| Dominate | 支配 | `DOMINATE_SPELL` |
| Whip-crack | 鞭笞 | `WHIPCRACK_SPELL` |
| Tough | 坚毅 | `TOUGH` |
| Transmutation | 转化术 | `TRANSMUTATION` |
| Scavenger | 拾荒者 | `GRAVEDIGGER` |
| Triple Damage | 三倍伤害 | `TRIPLEDAMAGE` |
| Quadruple Damage | 四倍伤害 | `QUADRUPLEDAMAGE` |
| Quintuple Damage | 五倍伤害 | `QUINTUPLEDAMAGE` |
| True Neutral | 绝对中立 | `TRUENEUTRAL` |
| Tutor | 导师 | `TUTOR` |
| Elder Tutor | 资深导师 | `IMPROVEDTUTOR` |
| Bard's Ballad | 吟游诗人的歌谣 | `BARDBALLAD` |
| Stubborn | 固执 | `STUBBORN` |
| Fire-based spells | 火焰系法术 | `FIREBASED_SPELLS` |
| (any other) | （其他任意） | `ANY_OTHER` |
| Unholy Endurance | 邪恶耐力 | `UNHOLYENDURANCE` |
| Assassin Drugs | 刺客秘药 | `ASSASSINDRUG` |
| Assassin Drugs | 刺客秘药 | `ASSASSINDRUG_SPELL` |
| Unholy Strength | 邪恶力量 | `UNHOLYSTRENGTH_SPELL` |
| False Life | 虚假生命 | `FALSELIFE_SPELL` |
| Unmorph | 恢复原形 | `UNPOLYMORPH_SPELL` |
| Chaos Magic | 混沌魔法 | `UNSTABLEMAGIC` |
| Unstable Summon | 不稳定召唤物 | `UNSTABLESUMMON` |
| Veteran | 老兵 | `VETERAN` |
| Volcano | 火山 | `VOLCANOGLOBAL` |
| Stealth Mission | 潜行任务 | `STEALTHMISSIONGLOBAL` |
| Ambush Disabled | 无法伏击 | `NOAMBUSHGLOBAL` |
| Battle Tasks | 战斗任务 | `BATTLETASKSGLOBAL` |
| Vorpal Blades | 斩首利刃 | `VORPALBLADES` |
| War Runes | 战争符文 | `WARRUNES` |
| Strong Tentacles | 强韧触手 | `STRONGTENTACLES1` |
| Stronger Tentacles | 更强韧触手 | `STRONGTENTACLES2` |
| Strongest Tentacles | 至强触手 | `STRONGTENTACLES3` |
| Advanced Design | 先进设计 | `ADVANCEDDESIGN` |
| Wasp's Sting | 胡蜂蜇刺 | `WASPSTING` |
| Barbed Blades | 倒刺利刃 | `BARBEDBLADE` |
| Bone-tip Arrows | 骨镞箭 | `BONEARROWS` |
| Jellyfish Tentacles | 水母触须 | `JELLYFISHTENTACLES` |
| Weak Melee Attack | 弱效近战攻击 | `WEAKMELEEATTACK` |
| Weakness | 虚弱术 | `WEAKNESS_SPELL` |
| Deathmark | 死亡印记 | `MARKOFHUNTED_SPELL` |
| Combat Shield Proficiency | 战盾精通 | `WEAPONANDSHIELDPROFICIENCY` |
| Armour Proficiency | 护甲精通 | `ARMORPROFICIENCY` |
| Black Widow Venom | 黑寡妇毒液 | `WIDOWVENOM_SPELL` |
| Blacksmith | 铁匠 | `CRAFTINGBLACKSMITH` |
| Runemaster | 符文大师 | `CRAFTINGRUNEMASTER` |
| Herbalist | 草药师 | `CRAFTINGHERBALIST` |
| Blesser | 赐福者 | `CRAFTINGBLESSER` |
| Evil Crafter | 邪恶工匠 | `CRAFTINGEVILCRAFTER` |
| Enhancer | 强化师 | `CRAFTINGENHANCER` |
| Jeweler | 珠宝匠 | `CRAFTINGJEWELER` |
| Potions | 药剂 | `GROUP_SET_ALCHEMY` |
| Potions | 药剂 | `GROUP_SET_HERBALIST` |
| Shadow | 暗影 | `GROUP_SET_ASSASSIN` |
| Shadow | 暗影 | `GROUP_SET_SHADOW` |
| Dark Art | 黑暗技艺 | `GROUP_SET_POISON` |
| Dark Art | 黑暗技艺 | `GROUP_SET_DARKNESS` |
| Necromancy | 死灵术 | `GROUP_SET_BONE_ART` |
| Necromancy | 死灵术 | `GROUP_SET_NECROMANCY` |
| Divine | 神圣 | `GROUP_SET_DIVINE` |
| Divine | 神圣 | `GROUP_SET_SAINT` |
| Might | 力量 | `GROUP_SET_STRENGTH` |
| Might | 力量 | `GROUP_SET_BARBARIAN` |
| Chaos | 混沌 | `GROUP_SET_CHAOS` |
| Chaos | 混沌 | `GROUP_SET_BERSERKER` |
| Headhunter | 猎头者 | `GROUP_SET_LEGION` |
| Headhunter | 猎头者 | `GROUP_SET_ENFORCER` |
| Magician | 魔术师 | `GROUP_SET_MAGICIAN` |
| Magician | 魔术师 | `GROUP_SET_ARCHMAGE` |
| Tribal | 部族 | `GROUP_SET_TRIBAL` |
| Tribal | 部族 | `GROUP_SET_FOREST` |
| Nobility | 贵族 | `GROUP_SET_KNIGHT` |
| Nobility | 贵族 | `GROUP_SET_MASTERY` |
| Runecraft | 符文工艺 | `GROUP_SET_CRYSTAL` |
| Runecraft | 符文工艺 | `GROUP_SET_RUNECRAFT` |
| Elemental | 元素 | `GROUP_SET_ICE` |
| Elemental | 元素 | `GROUP_SET_FLAME` |
| Elemental | 元素 | `GROUP_SET_LIGHTING` |
| Shinobi | 忍者 | `GROUP_SET_NINJA` |
| Shinobi | 忍者 | `GROUP_SET_SAMURAI` |
| Pirate | 海盗 | `GROUP_SET_PIRATE` |
| cursed item | 诅咒物品 | `CURSED_ITEM` |
| Quest Item | 任务物品 | `ITEM_RARITY_QUEST_ITEM` |
| duel | 决斗 | `DUEL` |
| {0} gp | {0}金币 | `S_GP` |
| {0}/{1} gp | {0}/{1}金币 | `S_S_GP` |
| serious wound | 重伤 | `PERMANENT_WOUND` |
| permanent | 永久 | `PERMANENT` |
| global | 全局 | `GLOBAL` |
| invocation | 咒术 | `INVOCATION` |
| aura | 光环 | `AURA` |
| chain | 连锁 | `CHAIN` |
| wave | 波动 | `WAVE` |
| line | 直线 | `LINE` |
| beam | 光束 | `BEAM` |
| blast | 爆发 | `BLAST` |
| delayed blast | 延迟爆发 | `DELAYED_BLAST` |
| continuous blast | 持续爆发 | `CONTINUOUS_BLAST` |
| team skill | 队伍技能 | `TEAM_SKILL` |
| activeable | 可主动使用 | `ACTIVEABLE` |
| ranged | 远程 | `RANGED` |
| {0}MP | {0}魔法值 | `S_MP` |
| {0} (+1 per level) turn(s) | {0}回合（每级增加1回合） | `S_PULS_ONE_PER_LEVEL_TURNSS` |
| {0}{1} turns | {0}{1}回合 | `SS_TURNS` |
| {0}{1} turn | {0}{1}回合 | `SS_TURN` |
| {0}{1} turn(s) | {0}{1}回合 | `SS_TURNSS` |
| {0} turns | {0}回合 | `S_TURNS` |
| {0} turn(s) | {0}回合 | `S_TURNSS` |
| {0} turn | {0}回合 | `S_TURN` |
| {0} uses | {0}次使用 | `S_USES` |
| {0} use | {0}次使用 | `S_USE` |
| Attack ({0}) | 攻击（{0}） | `ATTACK_S` |
| turns left: {0} | 剩余回合：{0} | `TURNS_LEFT_S` |
| {0} targets | {0}个目标 | `S_TARGETS` |
| {0} Slayer | {0}杀手 | `S_SLAYER` |

## 第7批补充：控制类型与作用对象

| English | 中文 | 文本键 |
| --- | --- | --- |
| Command | 统御 | `COMMAND` |
| Greenskins | 绿皮 | `GREENSKINS` |
| Heroes | 英雄 | `HEROES` |
| Paladins | 圣骑士 | `PALADINS` |
| Black Knights | 黑骑士 | `BLACK_KNIGHTS` |
| Black Guards | 黑卫士 | `BLACK_GUARDS` |
| Witches | 女巫 | `WITCHES` |
| Rat Brute | 鼠人蛮兵 | `RATMAN_BRUTE` |
| Succubi | 魅魔 | `SUCCUBI` |
| Mancubi | 曼库魔 | `MANCUBI` |
| spellcasters | 施法者 | `SPELLCASTERS` |
| archers | 弓箭手 | `ARCHERS` |
| Vampire Hunters | 吸血鬼猎人 | `VAMPIRE_HUNTERS` |
| Skeleton Mages | 骷髅法师 | `SKELETON_MAGES` |

## 第8批补充：人物与阵营

专名为当前暂定译法，剧情翻译时结合上下文复核；共享界面及战役名称沿用现有译名。

| English | 中文 | 文本键 |
| --- | --- | --- |
| Adventurers | 冒险者 | `ADVENTURERS` |
| Animals | 动物 | `ANIMALS` |
| Announcer | 播报员 | `ANNOUNCER` |
| Aurora | 奥萝拉 | `AURORA` |
| Bandits | 强盗 | `BANDITS` |
| Balbus | 巴尔布斯 | `BALBUS` |
| Barbarians | 野蛮人 | `BARBARIANS` |
| Blademaster | 剑术大师 | `BLADEMASTER` |
| Barbarian King | 蛮王 | `BARBARIAN_KING` |
| Cave Dwellers | 洞穴居民 | `CAVE_DWELLERS` |
| Chaos | 混沌 | `CHAOS` |
| Chaos Demons | 混沌恶魔 | `CHAOS_DEMONS` |
| Cheese | 奶酪 | `CHEESE` |
| Chimeras | 奇美拉 | `CHIMERAS` |
| City Guards | 城市卫兵 | `CITY_GUARDS` |
| Casino Guards | 赌场卫兵 | `CASINO_GUARDS` |
| Conclave | 秘会 | `CONCLAVE` |
| Corrupted Forest | 腐化森林 | `CORRUPTED_FOREST` |
| Crusaders | 十字军 | `CRUSADERS` |
| Crab God | 蟹神 | `CRAB_GOD` |
| Cultists | 邪教徒 | `CULTISTS` |
| Cursed | 受诅咒者 | `CURSED` |
| Defenders | 防守者 | `DEFENDERS` |
| Dummies | 训练假人 | `DUMMIES` |
| Dwarven Miners | 矮人矿工 | `DWARVEN_MINERS` |
| Dwarven Mutants | 变异矮人 | `DWARVEN_MUTANTS` |
| Earth Defence Force | 地球防卫军 | `EARTH_DEFENCE_FORCE` |
| Forest Dwellers | 森林居民 | `FOREST_DWELLERS` |
| Forest Creatures | 森林生物 | `FOREST_CREATURES` |
| Night Creatures | 暗夜生物 | `NIGHT_CREATURES` |
| Father Jonat | 乔纳特神父 | `FATHER_JONAT` |
| Forest Folk | 森林族群 | `FOREST_FOLK` |
| Greenskins Horde | 绿皮部落 | `GREENSKINS_HORDE` |
| Ghost Dragon | 幽灵龙 | `GHOST_DRAGON` |
| Graverobbers | 盗墓贼 | `GRAVEROBBERS` |
| Guardians | 守护者 | `GUARDIANS` |
| Guards | 卫兵 | `GUARDS` |
| Helna | 赫尔娜 | `HELNA` |
| Hive Defenders | 虫巢守卫 | `HIVE_DEFENDERS` |
| Holy Church | 圣教会 | `HOLY_CHURCH` |
| Human Defenders | 人类守军 | `HUMAN_DEFENDERS` |
| Human Kingdom | 人类王国 | `HUMAN_KINGDOM` |
| Hunters | 猎人 | `HUNTERS` |
| Hydra | 多头蛇 | `HYDRA` |
| Invaders | 入侵者 | `INVADERS` |
| Indulf | 因杜尔夫 | `INDULF` |
| Ikeus | 伊凯乌斯 | `IKEUS` |
| Iron Killer | 钢铁杀手 | `IRON_KILLER` |
| Kingdom Patrol | 王国巡逻队 | `KINGDOM_PATROL` |
| King William | 威廉国王 | `KING_WILLIAM` |
| Knight | 骑士 | `KNIGHT` |
| Mad Mage | 疯狂法师 | `MAD_MAGE` |
| Mages Guild | 法师公会 | `MAGES_GUILD` |
| Shinobi | 忍者 | `SHINOBI` |
| Marines | 海军陆战队 | `MARINES` |
| Moonshine Gang | 私酒帮 | `MOONSHINE_GANG` |
| Monstrosities | 怪物 | `MONSTROSITIES` |
| Mercs | 雇佣兵 | `MERCS` |
| Necromancer | 死灵法师 | `NECROMANCER` |
| Neutrals | 中立者 | `NEUTRALS` |
| Ninja | 忍者 | `NINJA` |
| Ogre | 食人魔 | `OGRE` |
| Portal Guardians | 传送门守卫 | `PORTAL_GUARDIANS` |
| Prisoners | 囚犯 | `PRISONERS` |
| Rats | 老鼠 | `RATS` |
| Rurora | 露萝拉 | `RURORA` |
| Sewer Dwellers | 下水道居民 | `SEWER_DWELLERS` |
| Sandworm | 沙虫 | `SANDWORM` |
| Sea People | 海族 | `SEA_PEOPLE` |
| Sea Creatures | 海洋生物 | `SEA_CREATURES` |
| Shades | 暗影幽魂 | `SHADES` |
| Sidra | 希德拉 | `SIDRA` |
| Sir Galad | 加拉德爵士 | `SIR_GALAD` |
| Souls Collector | 灵魂收集器 | `SOULS_COLLECTOR` |
| Spiders | 蜘蛛 | `SPIDERS` |
| Swamp Beasts | 沼泽野兽 | `SWAMP_BEASTS` |
| Swamp Dwellers | 沼泽居民 | `SWAMP_DWELLERS` |
| Swamp Witch | 沼泽女巫 | `SWAMP_WITCH` |
| Tavern Keeper | 酒馆老板 | `TAVERN_KEEPER` |
| Tunnel Dwellers | 地道居民 | `TUNNEL_DWELLERS` |
| Yazgut | 亚兹古特 | `YAZGUT` |
| Undead Altar | 亡灵祭坛 | `UNDEAD_ALTAR` |
| Undead King | 亡灵之王 | `UNDEAD_KING` |
| Undead Legion | 亡灵军团 | `UNDEAD_LEGION` |
| Villagers | 村民 | `VILLAGERS` |
| Waste Golems | 废料魔像 | `WASTE_GOLEMS` |
| Brutes | 蛮兵 | `BRUTES` |

## 新增机制用语

- 数字词按数值翻译：million＝百万、billion＝十亿。引擎仍以空格及千进位分组拼接，例如10,000显示“十 千”；不将million误译成“万”。属性加成中的“for {2}”已核实为持续时间时，统一用“持续{2}”。
- 控制效果类型 Command＝统御，替换第5批的“指挥”；心灵控制与统御并列时统一使用该译名。
- Mark of Death 的效果说明沿用游戏实际名称“痛苦印记”；Mark of Hunted 沿用“死亡印记”。已核对对应属性类的显示名称来源，避免按旧说明名称误配技能。

- Slayer＝杀手：击杀特定类型敌人后可能获得对应的攻击加成；与刺客兵种区别。
- 招架／还击说明中的 “Backstab attacks are ignored” 表示效果不适用于背刺攻击，不是免疫背刺。

- Regeneration＝再生；Regrowth＝复生（单位阵亡后在战斗结束时恢复）；Resurrection＝复活术。
- Battle Frenzy＝战斗狂乱；Battle Rage＝战斗狂怒；Bloodlust＝嗜血。
- Resistance＝抗性；Immunity＝免疫；Vulnerability＝易伤。无敌配剂保留原名称意象，其实际防护仅适用于物理攻击，后续说明不得宣称全伤害免疫。
- 内部键 HEADHUNTER 实际显示 Executioner（刽子手）；CRITICALHIT 实际显示 Precision（精准）；STEALTHATTACK 实际显示 Infravision（红外视觉）。
- Shitanto 已核对为双手武器，暂译希坦刀，不称短刀；装备效果与类型以游戏资料为准。

## 共享地点与玩法用语（50%里程碑）

- 阵营据点：混沌之门 (Chaos Portal)、兽人村落 (Orcs Village)、矮人堡垒 (Dwarven Fortress)、巨石阵 (Stonehenge)、海滨村落 (Coast Village)、地下巢穴 (Underground Nest)、骑士领地 (Knight's Estate)、废墟 (Ruins)。地点和具名设施均保留原英文；建筑名的大小写与原文一致。
- 银色森林 (Silver Forest)、索罗顿 (Sorodon)、人类王国 (Human Kingdom)、冥界 (Underworld) 沿用中文加英文的格式。
- Fin＝芬、Taz＝塔兹，暂定音译；Darius 沿用达里乌斯。
- Regular／Veteran／Elite 为单位资历：正规军／老兵／精英。Sea Diver 沿用潜海者；Rat Grenadier＝鼠人掷弹兵；Master Assassin＝鼠人刺客大师。
- 据点英文旧称 Plague Cannon 对应实际显示 Acid Cannon，沿用酸液炮。Lamp of Blood＝鲜血之灯；Ancestors Helmet＝先祖头盔；Endless Purse＝无尽钱袋。
- Pirate Rum＝海盗朗姆酒；Idol of Happiness＝幸福神像；Regretful＝懊悔；Shade＝暗影幽魂；Mermaid＝美人鱼；Siren＝海妖。
- 小游戏中的奖金／奖池与净收益区分；按实际脚本说明牌型及钓鱼机制。脚本直接赋值的英文动态片段不冒充已汉化；杯子结果附顺序对照，换牌结果用中性标签承接。
- `Dis artis, dan oute. Grotta, de feruam infera!` 为虚构咒语，保留原文，不杜撰字面含义。

## 通用事件人物与叙事用语

- 第17批：Haunted Mine＝闹鬼矿场 (Haunted Mine)，Crystal Mine＝水晶矿场 (Crystal Mine)；原文为 Crystal Mines 时保留复数形式。Cursed Wights＝受诅咒的尸妖 (Cursed Wights)，Wight 沿用尸妖，不能混作巫妖。
- 矿场的 duty 在此译为“上缴收益”，金额按当前队伍有无矮人决定；原文雇用矿工的说法保留为叙事，不额外添加不存在的雇佣选项。

- 第16批：Pearl Mermaid＝珍珠美人鱼 (Pearl Mermaid)，Shaman's Hut＝萨满小屋 (Shaman's Hut)。Crab God 沿用蟹神，Black Pearl 沿用黑珍珠。
- 萨满的 cleanse ritual 译为“净化仪式”，实际服务说明用“卸下诅咒物品”，不表示将物品变为无诅咒装备，也不表示销毁物品；任务物品除外。普通珍珠交易每日一次，黑珍珠事件是独立的一次性事件。

- 第15批：Tranquil Grove＝宁静林地 (Tranquil Grove)，Well of Souls＝灵魂之井 (Well of Souls)；原文写作 Souls Well 时保留该英文形式。Dream Forest 暂译梦境森林 (Dream Forest)。
- Seedling＝幼苗，是培育材料；Saproling＝幼树人，是单位。Mandrake Root、Fungusoid、Swamp Ivy 沿用曼德拉草根、菌人、沼泽藤蔓。
- 灵魂之井的 Offer 译为“献祭”，与月亮井献上物品供奉区分。Priest 使用种族分组“祭司”，不窄化为具体的僧侣单位；九类献祭分别限一次。Death Warrior Armor／Helmet 沿用实际物品显示名“死亡战士护甲／头盔”。

- 第14批：地点 Magic Source＝魔力源泉 (Magic Source)，World Tree＝世界树 (World Tree)。Golden Apple 沿用“金苹果”；世界树叙述中的 spirits 译为“树灵”，区别于精灵族单位。三处魔力源泉分别每日刷新；世界树的金苹果不按每日刷新机制描述。

- 第13批：Temple of The Moon＝月之神殿 (Temple of The Moon)，Moon Well＝月亮井 (Moon Well)，Four Obelisks＝四座方尖碑 (Four Obelisks)；“魔力方尖碑”作为事件统称，不改写原始地图标签。
- Moon Key 沿用“月之钥”，Mana Shard 沿用“魔力碎片”，Sapphire 沿用“蓝宝石”。月亮井的 offering 译为“供品／献上”，避免把物品供奉说成献祭单位。
- 方尖碑结果对话中的 crystal amulet 是外观叙述，译为“水晶护符”；实际奖励 `AmuletOfCrystalMagicItem` 的物品显示名仍为“原始魔力护符”。


- 第12批：Runesmith's Foundry＝符文锻造坊 (Runesmith's Foundry)；Transmuter's Laboratory＝转化实验室 (Transmuter's Laboratory)，原文缩写为 Transmuter's Lab 时保留该拼写。Transmuter＝转化师；符文锻造师沿用既有单位译名。
- Talnes 暂译“塔尔尼斯”，Lord Azil 暂译“阿齐尔领主”；Sir Edward 沿用爱德华爵士。后续战役出现时复核并保持一致。
- 本批材料沿用物品表中的金锭、银锭、龙鳞、贝壳、红宝石、钻石与珍珠。品质装备使用“精制”，升级产物严格对应脚本物品，不将头盔误写成护甲。
- 转化实验室的“每日一次”是所有转化共用的次数，不是每种各一次。让塔尔尼斯留下的选项明确写“该英雄将永久离队”，不暗示可以随时召回。


- 第11批：Mephistopheles 暂译“梅菲斯托费勒”；Fiend 沿用“凶魔”，Demon Heart 沿用物品名“恶魔之心”，Demon Pact 沿用“恶魔契约”。
- Demon City＝恶魔城 (Demon City)，用于地图标签、地点叙述和招募提示。Underworld Conclave＝冥界秘会，是组织名称，沿用 Conclave＝秘会；区别于地名 Underworld＝冥界 (Underworld)。
- 契约选项原文“lose -1 base HP”按扣减含义译为“基础生命值永久减少1点”，不把双重负号解释成增加，也不改成一次性受伤。


- 第10批：Vladamir＝弗拉达米尔，Lady Willsama＝威尔萨玛夫人，Igor＝伊戈尔，均为本批暂定人名；后续战役出现时沿用并复核原文拼写，不将 Vladamir 自动改为 Vladimir。
- Dark Castle＝黑暗城堡 (Dark Castle)，用于地图标签及具名地点叙述。委托中的 Goblin／Dwarf／Knight 沿用地精／矮人／骑士；脚本按种族分组选择，不能将“矮人”窄化为“矮人战士”。
- 保留威尔萨玛夫人礼貌措辞中的黑色幽默；伊戈尔用短句和停顿表现迟缓语气，地精惊慌、矮人愤怒，不额外添加方言。


- 第9批：Darius' Love 作为地图地点标签译为“达里乌斯的爱情 (Darius' Love)”；Black Dragon 的地图标签为“黑龙 (Black Dragon)”，对话中的单位名称仍为“黑龙”。
- Ballad of the Swords 暂译《剑之歌》，为达里乌斯拟写的作品；Maiden 是角色标签，译为“姑娘”，不将图像资源文件名中的外貌描述加进姓名。保留达里乌斯夸张、抒情的语气以及救援结局的反讽。


- 第8批沿用 Djinn＝灯神、Beastmaster＝驯兽师、Tayah＝泰娅；indestructible 在灯神愿望与石化结局中均译为“坚不可摧”，保留字面实现愿望的反讽，不改成“无敌”。
- 灯神的 meta-wishing 指用愿望要求更多愿望，说明中译作“用愿望换取愿望”，手册暂译《灯神法则与追加许愿规则》。“神意与命运变更委员会”是虚构机构，不是地点。


- IKEUS FURNITURE＝伊凯乌斯家具 (IKEUS FURNITURE)：仓库招牌按地点／店铺名保留原文大写；店主姓名仍为伊凯乌斯。
- Blood Sisters＝鲜血姐妹；Windmill＝风车磨坊 (Windmill)（与共享地点的地图标签一致）；Oracle＝神谕者。
- 兵种沿用骸骨投石车、骸骨魔像、复生亡灵、特斯拉炮手、骷髅骑兵、瘟疫僵尸；名为 Warlock 的单位沿用“术士”，叙事中泛称 shaman 时译作“萨满”。

- Holy Council＝神圣议会；Elsa＝艾尔莎；Isabelle＝伊莎贝尔。第4批暂定译名，后续剧情沿用并复核。
- Three Devils＝三魔峰 (Three Devils)；Iceland＝冰原 (Iceland)，原文为 Icelands 时写作冰原 (Icelands)。依据本机森林、绿皮战役文本，前者是南方火山区域，后者是北方积雪地区；不是现实国家名称。
- Count Passionfruit＝多情的百香果伯爵：狼人取笑吸血鬼的绰号，兼顾水果名称与 passion 的感情双关；不是正式爵号。“bird”在同段指姑娘。
- 僧侣的拉丁文祷词按含义译为“我信全能的天父，天地的创造者……”。

- Prime Source＝原初之源：第3批中的不稳定魔法源头，暂定译名；区别于技能 Magic Source＝魔力源泉。
- Bartolome＝巴托洛梅：蛇杖传说中的圣者，暂定音译；Gnomish＝侏儒的，区别于矮人。
- Warg＝座狼；Will-o’-Wisp＝鬼火；Dryad＝林妖；Mana Shard＝魔力碎片；永久创伤沿用界面术语。

- Lexa＝莱克莎：爱情药剂事件中的女巫，暂定音译；后续剧情需继续沿用并复核。
- 矮人符文事件的 Runemaster 指单位 `dwarfrunemaster`，沿用“符文锻造师”；制作职业 Runemaster 仍为“符文大师”。
- 迷失幽灵选项原文称 Ancient Banshee，实际奖励为 `bansheeancient`，沿用单位显示名“高等报丧女妖”。
- Brute’s Brew＝蛮力药液；Bone Candle＝骨烛；Love Potion＝爱情药剂；Die Hard＝顽强不屈。事件叙述与正文名称保持一致。

- Darius＝达里乌斯；Tayah＝泰娅。用于吟游诗人与驯兽师互动，暂定音译，后续对话继续沿用。
- Lord of the Ales＝麦酒之王：喝酒比赛中的荣誉称号，不擅自解释为新增属性。
- Note＝提示：系统叙述的说话者标签，不把标签混入人物台词。
- 兽人的口吻粗豪直接，吟游诗人的表白夸张抒情，泰娅的回应简短强硬。

## 通用事件第18批补充

- Jungle Pyramid＝丛林金字塔 (Jungle Pyramid)；地图短名 Pyramid＝金字塔 (Pyramid)。
- Mages Bazaar＝法师集市 (Mages Bazaar)，不定期开市，不译为固定周期。
- Bonepickle＝博恩皮克尔：金字塔守墓者，暂定音译，保留原文名供后续复核。
- Mummy 沿用“木乃伊”；ancient cloth 此处为叙述中的“古老的布片”，脚本未发放物品，不套用或新增物品名。

## 通用事件第19批补充

- Zarah＝扎拉：马戏团舞者，暂定音译。Announcer＝报幕员；Dancer 沿用“舞者”。
- Circus＝马戏团 (Circus)；通用遭遇的地图标记 Sandworm＝沙虫 (Sandworm)，泛指单位时仍为“沙虫”。
- 沙虫吞下的 treasures 为叙事中的“财宝”，不同于资金栏 Treasure＝资金。

## 通用事件第20批补充

- World Knot／World's Knot＝世界之结；每处分别保留原文英文形式，如“世界之结 (World's Knot)”。
- chronomancy＝时间魔法；alternate timeline＝另一条时间线／不同的时间线，按句意使用，不扩写为平行世界的额外设定。
- Crown of The Undead＝亡灵之冠；Demon's Heart＝恶魔之心；Bloody Axe＝染血战斧，沿用正文物品表。

## 通用对话第21批补充

- 宣传文本沿用爱德华爵士、克里尔、吉尔洛克、因杜尔夫及莱克莎。新增暂定人物译名：Bel'Kara＝贝尔卡拉、Katzok＝卡佐克、Nairi＝奈丽、Angela＝安吉拉、Nazell＝纳泽尔，后续战役接入时共同复核。
- 游戏商品名保留英文原名，例如 Age of Fear: Total；人物与种族说明正常翻译。Human Kingdom＝人类王国 (Human Kingdom)，Underworld＝冥界 (Underworld)；criminal underworld 指“地下犯罪世界”，不套用地名。
- 调试标签 random／random-per-hour／random-per-day 分别译作随机值／每小时随机值／每日随机值，`${...}` 变量原样保留。

## 通用事件第22批补充

- Secret Tomb＝隐秘陵墓 (Secret Tomb)；Barbarian King 沿用“蛮王”，奖励物品沿用“蛮王之冠”。
- Fountain of Happiness＝幸福之泉 (Fountain of Happiness)；Destroyed Fountain＝被毁的喷泉 (Destroyed Fountain)，奖励物品沿用“幸福神像”。
- 祷词中的 free people＝自由子民；mother-in-law 按蛮王语境译为岳母，保留戏谑语气。脚步轻快为叙述，不增加速度属性承诺。

## 通用事件第23批补充

- Revenge of Training Dummies＝训练假人的复仇 (Revenge of Training Dummies)；Training Dummy 沿用“训练假人”。
- Shadow Realm＝暗影之境 (Shadow Realm)；Shade 沿用“暗影幽魂”。
- 假人对白用 grain／barley（谷粒／大麦）代替鲜血，保留填充物的笑话，不直接改成流血描写。

## 通用事件第24批补充

- Necromancer's Guild＝死灵法师公会 (Necromancer's Guild)；Secluded Monastery＝隐世修道院 (Secluded Monastery)。
- Rurok＝鲁罗克、Misty＝米丝蒂、Balvar＝巴尔瓦，暂定音译；Fin＝芬、Gilrock＝吉尔洛克、Gil＝吉尔、Lexa＝莱克莎、Krill＝克里尔沿用既有译名或对应简称。
- Vampire＝吸血鬼、Vampiress＝女吸血鬼，沿用单位表。礼拜堂、草药师店铺和魔法学院在此为普通场所称呼，不擅自添加命名地点。
- carrying a torch 的爱慕含义以“心里这把火”承接，保留下一句用火光照脸的讥讽；gift horse 的牙口意象同样保留，以衔接口臭笑话。

## 通用事件第25批补充

- Grey Top Mountain＝灰顶山 (Grey Top Mountain)；Red Castle＝红堡 (Red Castle)；Outer Realm＝外域 (Outer Realm)。以上为本批暂定地名。
- Elementalist 的地点标签＝元素使 (Elementalist)；Gargoyle Guardians＝石像鬼守卫 (Gargoyle Guardians)；Golems Riddle＝魔像谜题 (Golems Riddle)；Mechanical Wardens＝机械守卫 (Mechanical Wardens)；Artificer's Shop＝炼金工匠商店 (Artificer's Shop)。地点标签保留原文拼写及大小写。
- Broken Wing＝折翼；Dhacar＝达卡尔（暂定音译）。通用源文件与当前关卡XML使用 Dhacar；扩展归档另一版本的四个人物标签写作 Lich，不据此覆盖通用源的专名。
- Iron Golem＝钢铁魔像、Clockwork Hydra＝发条多头蛇、Lightning Ball＝闪电球，沿用单位表。Heroism Potion 对应既有 Potion of Heroism，统一为英勇药剂。
- 谜底 FEAR＝恐惧；其他选项 BLOOD／LOVE／LUST＝鲜血／爱／色欲。bested the golems 译作“过了魔像这一关”，兼容解谜和战斗两条路线。
- 奖励中的 Dagger／Hammer of Lighting 沿用闪电匕首／闪电战锤；原文 Lighting 的拼写与道具内部标识不作改动。回合条件为 LESS_EQUAL，提示使用“在第N回合结束前”。

## 通用事件第26批补充

- Blood and Moon＝血与月 (Blood and Moon)；Wolf in Distress＝困境中的狼 (Wolf in Distress)；Silent Forest＝寂静森林 (Silent Forest)。地点保留其资源中的英文拼写，入口 Blood and Moon 不补扩展正式名称中的 The。
- Gunther＝冈瑟（暂定音译）；forester＝护林人；dire wolf＝恐狼，按本段叙述处理，不把冈瑟起初的误认写成已经确认的物种。
- Knight／Footman／Royal Guard／Ranger 沿用骑士／步兵／皇家卫士／游侠；Healing Brew 沿用治疗药液。
- ROAR! 译为“吼——！”。原文 Death to be beast! 按上下文译为“杀死野兽！”，不保留英文笔误。
- 冈瑟和狼人仅参加这段冒险中的战斗，不把阶段性同行译成永久加入；女儿在本阶段是失踪，不提前解释后续去向。

## 通用事件第27批补充

- Bloody Letter＝染血的信 (Bloody Letter)；Kidnappers Trail＝绑匪的踪迹 (Kidnappers Trail)；Trollspire＝巨魔尖峰 (Trollspire)。信中分写且小写的 troll spire 保留为巨魔尖峰 (troll spire)。地点译名暂定。
- Arges＝阿尔戈斯、Brontes＝布隆忒斯、Steropes＝斯忒洛佩斯、Gats＝加茨、Zellan＝泽兰，均为本批暂定人物译名；Gunther／Gilrock／Fin／Balvar 沿用冈瑟／吉尔洛克／芬／巴尔瓦。
- Iceland 沿用冰原 (Iceland)，不是现实国家；temple ruins 为本段未命名的神庙废墟，不添加英文专名。
- Naga Warrior＝娜迦战士，Anti-Magic Drops＝抗魔滴剂。娜迦拖长的 s 音用适量“嘶……”表现，不逐字插入拟声词。
- 独眼巨人以粗直、短促的句子说话，保留“先吞人、隔天才拿到金币”和“拿法师火球烧菜”的笑话，不额外添加方言。加茨在审问中所说 girl 按紧接的妻子追问译为“那女的”；后句 kiddie 才指被抓走的女儿。

## 通用事件第28批补充

- Reunion in Death＝死亡中的重逢 (Reunion in Death)；Shadow Marshes＝暗影沼泽 (Shadow Marshes)，均为暂定地名。正文中的普通陵墓不另造专名。
- Gul-Calh＝古尔卡尔、Shella＝谢拉，暂定人物译名；Angela／Nairi 沿用安吉拉／奈丽。
- Purified Mana＝纯净魔力、Acid Sword＝酸蚀之剑、Holy Church＝圣教会，沿用术语表。protective asylum 在此指庇护，不译作医疗机构。
- 芬的狗狗称呼保留调侃语气；父女告别采用直白、亲近的语气。冈瑟认为自己无法继续履行父亲职责，不写成否认亲生关系。提示中的永久加入与此前只参加支线战斗作区分。

## 通用事件第29批补充

- The Quest for Immortality＝永生之旅 (The Quest for Immortality)，沿用扩展标题；Well of Wishes＝许愿井 (Well of Wishes)；Forgotten Mine＝遗忘矿井 (Forgotten Mine)；Sea Portal＝海上传送门 (Sea Portal)，后三者为暂定地名。Underworld 沿用冥界 (Underworld)。
- Talnes 沿用塔尔尼斯；Marth 暂译玛尔斯。通用原文称 Marth，独立扩展版本的三个人物标签仍为 Lich，不据此覆盖通用专名。
- Fiend＝凶魔、Giant Spider＝巨型蜘蛛、Water Elemental＝水元素、Undead King＝亡灵之王、Dragon Statue＝巨龙雕像、Crab God＝蟹神，沿用单位表。雕像是对象名称，不按地图地名加英文。
- Healing Brew＝治疗药液、Quality Sword＝精制长剑、Ring of Protection＝防护戒指、Silver Bar＝银锭、Magic Torc＝魔法颈环、Amulet of Health＝健康护符，沿用物品表。
- 巨龙雕像的两块材料沿用封印碎片，合成品沿用完整封印；献祭结局另给黑龙封印。不能把仪式钥匙和结局奖励译成同一物品。animation ritual＝活化仪式，指使雕像活动，不是制作动画。
- 本批咒语以拟音保留念错后的变化：Abudus awe＝阿布杜斯，阿维；Eta evorta＝埃塔，埃沃塔；eta evareo＝埃塔，埃瓦雷奥；eta evortoea＝埃塔，埃沃托伊阿；Evi-＝埃维——。这些仅是对白，不改任何脚本标识。
- 塔尔尼斯把蛛网戏称为挂毯、把水元素称为水团先生；保持他的学究口吻、自信与慌乱，不额外添加方言。master's tome＝导师的典籍，按师承语境理解。

## 通用事件第30批补充

- Salty Dog＝咸狗酒馆 (Salty Dog)；Butterport＝巴特港 (Butterport)；King's Sea＝国王海 (King's Sea)；Black Guard Castle＝黑卫士城堡 (Black Guard Castle)，均为暂定地名。地图标签 Black Guard＝黑卫士 (Black Guard)，不擅自补上原文没有的 Castle。
- Ahoy!＝喂，船上的！ (Ahoy!)；Treasure Hunt＝寻宝之旅 (Treasure Hunt)；Eve of Night＝夜幕降临 (Eve of Night)；Merchant's Ship＝商船 (Merchant's Ship)。具名入口保留其原英文形式。
- Captain Red Beard＝红胡子船长；Silas＝赛拉斯、Micah＝米迦、Jameson＝詹姆森，人物译名暂定。独立扩展另一版本统称 Executioner，不覆盖当前通用源的专名及对白顺序。
- Black Guards 沿用黑卫士；Divers 沿用潜海者；Executioner 沿用刽子手。Pirate's Parrot／Serpent Staff／Burning Axe／Pirate's Rum 沿用海盗鹦鹉／蛇之法杖／燃烧战斧／海盗朗姆酒。
- seadog 按海盗自称或嘲讽译为老海狗；grog 按上下文译为酒，不套用奖励道具海盗朗姆酒。刑具的 girls／beauties 保留拟人化的“姑娘／美人”，不误写成真实女性角色。
- 船长谈“脑袋开洞”的笑话在下一句继续承接；siren 指诱惑水手的海妖。娜迦嘶声沿用适量“嘶……”，不额外添加方言。

## 通用事件第31批补充

- Slimes Lair＝史莱姆巢穴 (Slimes Lair)；Smugglers Den＝走私者窝点 (Smugglers Den)，原英文不补撇号。
- 开放世界模板的原始地点名称确为 LevelOpenWorldShop／LevelOpenWorldBattle，分别译作开放世界商店 (LevelOpenWorldShop)／开放世界战斗 (LevelOpenWorldBattle)。按用途解释中文，括号保留原值，不另造英文专名；资源键及关卡标识不变。这是模板标签覆盖，不证明运行时所有动态地名已汉化。

## 亡灵战役人物与地点

- Noea＝诺娅；Sir Gareth＝加雷思爵士。教堂批次暂定音译，后续沿用并复核。诺娅对克里尔用敬称“主人”，同时保留她对往事的调侃口吻。
- Haunted Church＝闹鬼教堂 (Haunted Church)；Ruins＝废墟 (Ruins)，沿用既有据点名。泛指普通废墟时不附英文地名。
- Holy Church 沿用圣教会；Banshee＝报丧女妖，Bone Dragon＝骨龙，Plague Zombie＝瘟疫僵尸；两项教堂奖励沿用混沌护符和寒霜胸针。
- 骨龙对话中的 brother 译作“兄弟”，不凭空指定长幼关系。
- Kingdom Patrol＝王国巡逻队 (Kingdom Patrol)，作为地图节点时保留英文；Orcs' Hills＝兽人丘陵 (Orcs' Hills)，保留原文所有格拼写。Shadowmarshes沿用暗影沼泽 (Shadowmarshes)，Mistmill沿用雾磨镇 (Mistmill)。
- Kingdom Patrol的奖励沿用灵魂之铃；Soldiers沿用士兵。Monk标签译作僧侣，克里尔台词中泛称Priest时用祭司；Wight沿用尸妖。
- “Over my dead body”保留“从我的尸体上踏过去”的说法，以承接幽灵没有身体的笑话；脚踝对话保留原文对往日礼俗的夸张羞耻感，不添加恋情细节。

## 亡灵战役第6批补充

- Rurok沿用鲁罗克；Karli暂译卡莉。Mad Necromancer＝疯狂的死灵法师 (Mad Necromancer)，Stonehenge沿用巨石阵 (Stonehenge)，Orcs' Hills沿用兽人丘陵 (Orcs' Hills)。亡灵战役巨石阵对白与通用据点分开统计。
- Dryad沿用林妖，Forest Folk沿用森林族群，Swamp Mace／Ruby沿用沼泽钉锤／红宝石。诺娅对克里尔用敬称，克里尔在幻象中对主人的服从按原文保留，不补充身份。
- 鲁罗克和克里尔互称IT，按轻蔑口吻译作“这东西／它”，保留物化称呼的呼应。鲁罗克的自语与笑声照原意处理，不增添病名或身世。

## 亡灵战役第7批补充

- Nuz暂译努兹；Chieftain沿用酋长，Ogre沿用食人魔，Greenskins沿用绿皮族。地图节点Greenskins Dispute译为绿皮冲突 (Greenskins Dispute)。
- Bone Armour／Bone Helmet沿用骸骨护甲／骸骨头盔。Iron-man在兽人对骑士的叫喊中译为“铁皮人”，不引申为其他作品中的专名；Human-snack译为“人类小点心”。
- 兽人用粗直口语，不添加地方口音；克里尔邀请朋友“凑热闹”的挖苦和诺娅对他首次认错的调侃均保留。部队恢复提示沿用原文，不扩写召唤机制或承诺保留全部临时亡灵。

## 亡灵战役第8批补充

- Sir Lucan暂译卢坎爵士；King William沿用威廉国王，Holy Church沿用圣教会。Last Stand作为地点标签译为最后的抵抗 (Last Stand)。
- Lich＝巫妖，与Wight＝尸妖区分；Undead King沿用亡灵之王。此前传授知识的人物按上下文称“师父”，吸血鬼对克里尔仍称“主人”，不将两者混同。
- donation按克里尔挖苦教会的语气译为“募捐”；banished在死亡／安葬对白中译为“消灭”，不增添放逐法术效果。原文关于灵魂返回身体及巫妖没有灵魂的叙述分别保留，不自行修补世界观。

## 亡灵战役第9批补充

- Sir Jarvis暂译贾维斯爵士，与Sir Lucan／卢坎爵士按原文分别保留，不因叙事中的回忆擅自合并。Bloody Revenge作为地点译为血腥复仇 (Bloody Revenge)。
- Power Concentrate沿用魔力浓缩液；Footman沿用步兵。Hic译为“嗝”，结巴和自相矛盾的醉话保留，不增添地方口音。
- 普通undead master用亡灵之主，不替换成具名角色亡灵之王；原文明确写As a Lich时仍用巫妖，分支适配疑点另行记录，不混译成尸妖。

## 亡灵战役第10批补充

- Level33地点Undead Legion沿用亡灵军团 (Undead Legion)，不把这个节点的覆盖当作同名开放战役的进度。Frozen Lands译为冰封之地 (Frozen Lands)，保留该处原名，不擅自改写成Iceland／Icelands。
- acolytes按正文译为侍僧，不擅自升级成特定单位名称“黑暗侍僧”。叙事中的腐化、血圈和仪式遵循原文，不补入游戏奖励或新机制。
- 幻象中的allies译为盟友，与受役使的仆从区分；保留诺娅的敬称和克里尔的狂笑，不揭示原文未点名的幻象人物。

## 亡灵战役第11批补充

- Northfay按用户建议译为北菲 (Northfay)；Black Knight作为地图节点用黑骑士 (Black Knight)，角色名与单位名仍用黑骑士。Frozen Lands沿用冰封之地 (Frozen Lands)。
- Ballista沿用弩炮，Magical Hourglass沿用魔法沙漏，Magic Guild译为魔法公会；bastard sword译为手半剑，three bow shots译为约三箭之地。
- Sire在黑骑士讥讽对手时译为“骑士老爷”；保留克里尔的嘲弄、诺娅的敬称，以及幻象前后的态度转变。战利品中的treasures用财宝，界面资金名称仍为资金。
- Level36两项限时任务均使用LESS_EQUAL_20，译为“在第二十回合结束前”，不误写成第二十回合不计入。

## 亡灵战役第12批补充

- Old River按用户建议译为古河 (Old River)；地图节点Old River Crossing译为古河渡口 (Old River Crossing)。渡河叙事明确为封冻河面，不增写渡船或桥梁。
- Amulet of Destruction沿用毁灭护符，Magical Hourglass沿用魔法沙漏；任务目标Knights／Soldiers分别沿用骑士／士兵，不把Soldiers泛化成所有敌军。
- Level42三项任务分别使用LESS_EQUAL_12／16／20，中文用对应回合“结束前”。churchmen在战役叙事里指教会军，不把全军误写成祭司。
- 诺娅的雪景感受和对杀戮的疑问均保留；克里尔斥责中的maggots译为蛆虫，保留人物的轻蔑语气，不替他补写道德辩解。

## 亡灵战役第13批补充

- Frozen Land沿用冰封之地 (Frozen Land)，此处原名为单数，不统一改成此前的Frozen Lands。Undead Legion在对白中指亡灵军团，不附地图地点英文。
- Dark Elves Staff沿用黑暗精灵法杖；Radagast's Isolator沿用拉达加斯特的隔绝药剂，奖励数量保留×2。Capture任务用“俘获八名敌人”，不改写成捕获八个灵魂；其条件为战场计数器达到8。
- young awakened译为年轻的觉醒者，不擅自新增单位种类。诺娅误认两个主人的笑话、劝克里尔晒太阳的关怀，以及幻象后的愤怒均按原文保留。
- 第五次幻象明确署名Undead King，译为亡灵之王；raise him在威胁中译为“再唤起他”，不误写为治疗或让他恢复为活人。

## 亡灵战役第14批补充

- Catacombs作为地图节点译为地下墓穴 (Catacombs)；Silverhall暂译银厅 (Silverhall)，为原文中的古老矮人建筑名，不补写城市或王国设定。
- Necromancer＝死灵法师，Fiend＝凶魔，Seer's Hat＝先知帽，Demon Heart＝恶魔之心，沿用既有术语。对白中泛称Demon时仍用恶魔，不强行替换成具体单位名。
- `Astrachios asach abedumar silet scigin... ...ad modum desiderat cervus ad fantes aquarum!` 沿用咒语拟音方式：阿斯特拉基奥斯、阿萨赫、阿贝杜马尔、西莱特、斯基金；阿德、莫杜姆、德西德拉特、凯尔乌斯、阿德、凡特斯、阿夸鲁姆。不杜撰咒语字面含义，不改脚本。
- task目标为死灵法师种族清零且回合数不大于20，译为“在第二十回合结束前消灭所有死灵法师”。克里尔指责敌人没有荣誉的台词照原意保留，不消除人物言行中的反讽。

## 亡灵战役第15批补充

- 最终节点Undead King译为亡灵之王 (Undead King)；角色署名只用亡灵之王。Silverhall／Human Kingdom／Underworld分别沿用银厅 (Silverhall)／人类王国 (Human Kingdom)／冥界 (Underworld)。泛称hell仍用地狱。
- 通关提示中的游戏商品名Age of Fear: The Undead King保留英文，不改成Total。Note沿用提示；final chapter译为最终章，保留进入后暂不能返回其他关卡的提示。
- old master指克里尔昔日的师父；亡灵之王称他child时译为孩子，保留克里尔的反驳。How is that a quest-为被打断的提问，译为“这还用问——”，不误当任务名称。
- 保留诺娅被称女士的调侃、王后玩笑和克里尔的沉默。关于第一次叫名字的台词照原文译出，源文适配问题见TXT-008，不删除此前U12的称名。

## 亡灵战役第16批补充

- 两个扩展入口沿用永生之旅 (The Quest for Immortality)、咸狗酒馆 (Salty Dog)，以及此前通用资源中相同的开场叙事。商品标题保留Age of Fear: The Quest for Immortality Expansion与Age of Fear: Pirates! Expansion，并附中文扩展名。
- Talnes＝塔尔尼斯，Teddy在克里尔回忆中用泰迪熊，与物品“克里尔的泰迪熊”一致。保留断续回忆与诺娅因玫瑰感到温暖的表达；克里尔用腐尸热气作答，保留笑话，不添加浪漫关系设定。
- Lamp of Blood＝鲜血之灯，Blood Moon＝血月，Deploy turn＝部署回合；invocation在该提示中用祈唤。转化提示完整保留`${selected-unit-name}`，不将生命精华改成灵魂。
- 评价提示是角色直接对玩家说话，Thumbs up译为“点个赞”；保留报丧女妖逐字强调及僵尸断续口吻，不擅自添加评分、奖励或实际提交评价操作。

## 永生之旅独立对白第1批补充

- Talnes＝塔尔尼斯，Krill＝克里尔，Dragon Statue＝巨龙雕像，Note＝提示；`${hero-1-name}` 保留变量。Veteran＝老兵，提示描述单位资历，不泛指经验丰富的玩家。
- 许愿井 (Well of Wishes) 沿用通用资源译名；crossroads、underground fortress 在本段为普通场所描述，不新增具名地点。
- “a word”与克里尔的反驳用“说上一句话／早就不止一句”承接，保留他不耐烦的语气。塔尔尼斯对骑士用敬称，叙述保持学究气与夸张自信；“bigger fish to fry”按习语译为更要紧的事。
- 仪式咒语沿用拟音方式：Venire ventus, senire solus＝维尼雷，文图斯，塞尼雷，索卢斯；Lux perpetua... Elementum recolligo＝卢克斯，佩尔佩图阿……埃莱门图姆，雷科利戈。咒语仅为显示文本，不改脚本。
- `AXX_DragonStatueSeal_whole` 的提示原文称 Black Dragon Seal，中文保留“黑龙封印”；实际合成给的是 `DragonStatueSealWholeItem`（完整封印），并非献祭结局的 `BlackDragonSealItem`。不把两种道具名称合并，原文差异见 `GAME-BUGS.md` TXT-005。

## 永生之旅独立对白第2批补充

- 本批战斗对白的原文角色名明确为 Marth，沿用玛尔斯；不因键名含 Lich 而改为巫妖。Talnes／Water Elemental／Crab God 沿用塔尔尼斯／水元素／蟹神。
- “pay for this”先译为“付出代价”，再以酒馆欠账的“一个子儿都没付”承接笑话；house ale／house ladies 分别为店里的麦酒／姑娘们，不删改成人暗示。
- 原文 motherf... 保留未说完的粗口；水元素的 Bloub 用“咕噜”，紧接的嘲讽重复同一拟声词。蟹钳 Clack 用“咔哒”，蟹神临死的嘶声用“嘶嘶嘶……”。

## 永生之旅独立对白第3批补充

- 回归提示沿用贝尔卡拉（Bel'Kara）、因杜尔夫（Indulf）、莱克莎（Lexa）；Kara作为简称用卡拉。新增暂定人名：Sir Percival＝珀西瓦尔爵士、Gimli＝吉姆利、Dorin＝多林、Erin＝埃林，后续战役翻译时共同复核。
- Banshee／Skeleton／Zombie／Mermaid／Naga Warrior／Sea Diver／Octopod／Rat Assassin 分别沿用报丧女妖／骷髅／僵尸／美人鱼／娜迦战士／潜海者／章鱼／鼠人刺客。
- 这些台词直接对玩家说话，保留工作、家庭、游戏等打破第四面墙的表达；不是战役剧情回顾。矮人醉态用停顿和酒嗝表现，不添加地方口音。娜迦用适量“嘶……”表现嘶声。
- 系列与产品名 Age of Fear、Age of Fear: The Free World、Age of Fear: Total 保留官方英文名；标题不是地名，不另造中文地名。提示正文正常翻译，不把产品名保留误计为英文回退。

## 海盗独立对白第1批补充

- Drunken Sailor＝醉酒水手、Drunkard＝醉汉、Guard＝守卫、Executioner＝刽子手；Captain Red Beard沿用红胡子船长，King William沿用威廉国王，Krill沿用克里尔，英雄名变量原样保留。Lucifer暂译路西法，不据这句对白新增人物身份说明。
- Black Guard Castle沿用黑卫士城堡 (Black Guard Castle)；普通神秘小岛、码头和大陆不擅自命名。Pirates!扩展标题保留双语，原提示中的Age of Fear: The Undead King GOLD保留，不改写为Total。
- 船长的“命根子／心爱宝贝”指船，补明指代以免误解为女性角色；jolly roger＝骷髅旗，brig＝双桅横帆船。guard谈到被偷的corsair按上下文译为战船，不译作被偷走的海盗。
- 醉酒水手和船长采用自然口语，不添加地方口音；克里尔保留蔑视和威胁，心声保留括号。普通财宝不套用界面“资金”。Veteran仍指老兵资历。

## 海盗独立对白第2批补充

- Pikeman＝长枪兵、Elder Gargoyle＝石像鬼长老、Silas＝赛拉斯、Naga Warrior＝娜迦战士，沿用既有术语。原文明确署名Silas的战斗对白保留专名，不替换为刽子手。
- Puf!按拟声译为“呼！”，不另加动作描述；娜迦的Sss保留“嘶！”。Land-walkers按对陆地种族的泛称译为“陆地上的家伙”，不凭空限定为人类。

## 元素使独立对白第1批补充

- Broken Wing＝折翼、Lightning Ball＝闪电球、Iron Golem＝钢铁魔像、Note＝提示，沿用既有译名。Iron Guards在本句为钢铁守卫的称呼，不擅自改为单位显示名。
- 魔像的Int-ruder alert沿用通用关卡译法“入、入侵者警报”，保留机械停顿；ELIMINATE沿用“消灭”。Bzzz用“滋滋”，system integrity compromised译为“系统完整性受损”；不增添具体受损部件或玩法效果。
- Veteran指老兵资历。扩展名称使用《元素使》（The Elementalist）；普通法杖指称不擅自改写为奖励道具名称。

## 血与月独立对白第1批补充

- 沿用冈瑟、谢拉、古尔卡尔、吉尔洛克／吉尔、芬、奈丽、巴尔瓦、阿尔戈斯、布隆忒斯和加茨；角色标签Monk沿用僧侣，对话称呼Holy Father按语境译为神父。
- 谢拉与冈瑟为夫妻，Honey／my dear用“亲爱的”；冈瑟对谢拉的girl按夫妻亲昵称呼处理，不误指女儿。末句救女儿的呼喊保留中断，不续写原文未说完的话。
- ROAR沿用“吼——！”，矮人粗直口语不添加地方口音。doggy／wolfy保留狗狗式调侃，不改动物种或名字；sushi按原文明译寿司。
- 普通marshes仅作沼泽，不擅自补具名地点；本批不新增地名。Necromancy沿用死灵法术，spell在解除控制的语境中译为法术。

## 维克多的实验第1批补充

- Victor＝维克多、Vic＝维克、Victor's Brain＝维克多的大脑、Brain in Jar＝罐中大脑；Franky＝弗兰基、Francis＝弗朗西斯、Dr. Waldman＝瓦尔德曼博士，新增人名暂定。Angela／Zellan沿用安吉拉／泽兰。
- Fairy Forest沿用地图建议名仙灵森林 (Fairy Forest)；Abandoned Facility＝废弃设施 (Abandoned Facility)。房间标牌Library／Workshop／Experiments／Archive分别为图书室／工坊／实验室／档案室，出现标牌名称时保留英文。普通走廊、屋顶不擅自命名。
- 书名在选项和正文保持一致并保留英文：Introspective Conversation Topics＝内省对谈话题；Microbial Analysis＝微生物分析；Orthopaedic Rearticulations＝骨科关节复位；Rhochrematics＝罗克雷玛学（暂定音译，不冒称真实学科）；Studies of Tectosphere Empire＝构造圈领域研究（暂译）；Veni, Vidi, Vici＝我来，我见，我征服。
- 书中医疗和科学片段属于虚构叙事，保留角色的怀疑语气。mind／brain双关用“脑子／长点心”等表达承接；泽兰的构装体、钢铁魔像沿用已有术语。安吉拉的调侃与泽兰的冷静区分处理。
- Frankenstein作为原文使用的扩展别名保留为《弗兰肯斯坦》（Frankenstein），公开简介仍用The Victor's Experiment。密码字母、${puzzle-lock-chars-label}和三个按钮变量不翻译；不把谜底直接添加到提示中。
- 雷霆魔杖、特斯拉手枪及五类僵尸材料沿用物品表。正文泛称胳膊等部位遵照原文，不把脚本物品ID改名。

## 风暴山扩展第1批补充

- The Storm Mountain＝风暴山；地点中的Storm Mountain／Storm Mountains均译“风暴山”，括号分别保留各处原英文。Northern Peak＝北峰 (Northern Peak)；Death Lake＝死亡湖 (Death Lake)，不擅自与地图建议中的Dead Lake／死湖合并。
- Palm Oasis＝棕榈绿洲 (Palm Oasis)；Valkyries’ Settlement＝女武神聚落，资源中的直撇号按原文保留；Ghost Cave＝幽灵洞窟 (Ghost Cave)。地图短标签Message!／Sea Monster／Elders／Harpies!／Storm Witch分别为传讯！／海怪／长老／鹰身女妖来袭！／风暴女巫，并附原英文。
- Lameficent＝拉梅菲森特（暂定音译）；Rurora／Helna／Sidra沿用露萝拉／赫尔娜／希德拉；Sea Diver Messenger＝潜海者信使。Ifrit、Djinn分别沿用伊弗利特、灯神，不混为同一显示名。
- Valkyrie＝女武神；Air Elemental＝风元素；Dwarven Ghost＝矮人幽灵。纯净魔力、炼狱权杖、碎晶之刃、高效解毒剂、英勇药剂、陨铁护甲与陨铁头盔沿用物品表。
- sea monster／seabeast泛指海怪／海兽，幻象揭晓前不提前称作幻影。娜迦的蛋译为“卵”；灯神称神灯为家，安吉拉拿酱汁壶、浇水壶和汤盆挖苦，按语境保留。

## 生者与死者扩展第1批补充

- The Quick and The Dead＝生者与死者；沿用既有扩展标题。Rizza＝莉扎、Buzos＝布佐斯（暂定音译）；原文Level19的Rizzia按同一角色统一为莉扎。
- Indulf Blackheart＝黑心因杜尔夫；Indulf／Lexa沿用因杜尔夫／莱克莎。Rat Thief＝鼠人窃贼，Dwarf Shopkeeper＝矮人店主，Dwarf Guard＝矮人守卫。鼠人的Grand Sages沿用大贤者，不因复数另造职称。
- Sorodon＝索罗顿 (Sorodon)、Salty Dog＝咸狗酒馆 (Salty Dog)，沿用既有译名。地图入口Dark Alley＝暗巷 (Dark Alley)、Voyage!＝出海！ (Voyage!)、Onshore Winds＝向岸风 (Onshore Winds)、Land!＝陆地！ (Land!)；以人物命名的地点使用莉扎 (Rizza)。
- 任务旧名Ring of Ambush的奖励ID为RingOfAmbushItem，当前正文名称为Ring of Rogue，统一使用游荡者戒指。Blink＝闪现；backstab＝背刺；其余海盗装备、魔法罗盘、魔法宝珠及战斗符文斧沿用正文物品表。
- nest指鼠人的聚居地，译“鼠巢”；man-things按口吻译“人类家伙”。鱼称“小鱼”，重复词保留急切语气，不用刻意方言。玫瑰对白保留“姑……雌性”的中途改口，不补原文没有的节日名称或日期。

## 战争机器扩展第1批补充

- War Machine＝战争机器；Brin＝布林、Brin Brass-mane＝布林·铜鬃（暂定人名）。工具包的BB保留原姓名首字母。Bartender＝酒保；Dwarven Engineer＝矮人工程师。
- Brin's Workshop＝布林的工坊 (Brin's Workshop)，叙述中小写workshop的英文形式也按原文保留。Sorodon／Shadowmarsh分别沿用索罗顿／暗影沼泽，并附原英文；以人名、材料或单位命名的地图标签同样附原英文。
- Pure Iron＝纯铁，Ancient Coal＝远古煤炭，Dragon's Skull／Dragon Skull＝龙之颅骨。Clockwork Dragon＝发条巨龙；Ghost Dragon角色标签为幽灵龙，Dracolich单位／任务名为龙巫妖，分别沿用已有显示名。
- Elixir of Switness为源文拼写，按SpeedPotionItem统一为迅捷灵药；Potion of Elemental Protection按ResistancePotionItem统一为元素防护药剂。其余任务奖励沿用物品表。
- I TOLD YOU SO!统一为“我早就说过了！”，保留莱克莎反复挖苦的语气。BB、图片索引、任务状态与跳转标识不翻译；不把剧情中的“一天”“剩余材料”扩写为额外计时或返还规则。

## 风暴山关联主战役反应第1批补充

- Angela、Nazell、Franky分别沿用安吉拉、纳泽尔、弗兰基。安吉拉保留调侃和威胁口吻，纳泽尔保留自重身份的学者语气；不新增地名。
- player明确指玩家，保留打破第四面墙的催促；chop chop按语境译为“快点，快点”。going easy on you译为“手下留情”，不引申为实际伤害减免。弗兰基的new body译为“新身体”，不扩写来源。

## 后续术语整理

1. 回查已覆盖的单位、种族和场景名称，重点审核暂定译名和游戏中的显示长度；保持同族群、升级单位的命名一致。
2. 核对已整理的属性、抗性、免疫、技能、法术与临时状态；在后续效果说明中统一叠加、持续时间和触发条件的用语。
3. 复核物品、套装与制作材料命名；Shitanto／希坦刀、Pyradyne／派拉丁、Elowan／埃洛万及物品中的人物专名仍是暂定译法。
4. 回查既有译文；完成上述基线后，按 `docs/LOCALIZATION-PLAN.md` 推进说明与剧情文本。

同一含义的英文短标签保持相同中文译法；Slow 在速度选项中是“慢”，作为法术是“迟缓术”；Elemental 在种族／特性中是“元素生物”，在物品套装中是“元素”。这些是有上下文依据的区分。花瓶的旧标签“空花瓶”统一为“花瓶”。文本键 GHOST 显示 Incorporeal，译为“无实体”；文本键 INCORPOREAL 实际显示 Phasing，译为“相位化”，两者不可按内部标识混译。Grogan／格罗甘和 Mancubus／曼库魔采用暂定音译；该工作基线不代表逐项人工批准，也不证明界面排版正常。

## 人类战役第1批（2026-11-26）

- Edward＝爱德华；Sir Edward＝爱德华爵士。早期开场尚未受封的叙述不提前加爵士称号，英雄名占位符保持原样。
- Sir Galahad＝加拉哈德爵士、Borin＝博林、Tibald＝提巴尔德、Jacob＝雅各布、Marcos＝马科斯，暂定音译；后续同名角色沿用。chamberlain按宫廷职位译为内廷总管。
- Bonepickle沿用博恩皮克尔，Lucifer沿用路西法；此处路西法为爱德华的坐骑，保留标点反应，不新增对白。King William＝威廉国王、Holy Church＝圣教会。
- Red Castle沿用红堡 (Red Castle)；Goblin Hunter＝地精猎手 (Goblin Hunter)、Worthy Prey＝值得一猎的对手 (Worthy Prey)，用于地图节点。
- Healing Brew沿用治疗药液；Charge沿用冲锋。engaged在冲锋提示中译为与敌人近身交战，不泛化为已经进入整场战斗。

## 人类战役第2批（2026-11-26）

- Ogre Slayer＝食人魔杀手 (Ogre Slayer)，用于地图节点；Slayer特性仍沿用杀手。Ring of Protection＝防护戒指、Ring of Strength＝力量戒指，沿用物品表。
- Underworld沿用冥界 (Underworld)；返回剧情泛称hell译为地狱。宴会对白birds结合前文跳舞姑娘受惊的语境译为姑娘们；这属于该句的语境判断，不修改鸟类单位术语。

## 人类战役第3批（2026-11-26）

- Janistown＝贾尼斯镇 (Janistown)，暂定地名；Wolves Problem＝狼患 (Wolves Problem)，用于地图节点。
- Warg沿用座狼，Quality Armour沿用精制护甲，Jacob沿用雅各布。叙事中的农夫与农民按语境区分，单位类型名称不变。

## 人类战役第4批（2026-11-26）

- Sir Navon＝纳冯爵士、Fendrel＝芬德雷尔、Sir Roland＝罗兰爵士、Brother Marc＝马克修士、Brother Oliver＝奥利弗修士、Master Hadrian＝哈德里安团长，暂定音译／职衔；Sir Lucan沿用卢坎爵士，Indulf／Indulf Blackheart沿用因杜尔夫／黑心因杜尔夫。
- Balin＝巴林、Sorli＝索利、Skulhard＝斯库尔哈德、Kzunar＝克祖纳尔、Bdumar＝布杜马尔、Diekral＝迪克拉尔、Shathan＝沙森，暂定专名；Nairi／Karli／Gilrock沿用奈丽／卡莉／吉尔洛克。
- 按既有建议采用灰岩镇 (Greyrock)、韦斯特林 (Westlyn)、尼特里科 (Nitriko)、银丛镇 (Silverbush)。新增暂定地名为菲堡 (Faycastle)、春苹村 (Springapple)、寒咒镇 (Coldspell)、高堡 (Highcastle)。红堡、古河、巨石阵、矮人堡垒、兽人丘陵、冰封之地、银厅等沿用既有译名。
- Level62的Silverhill暂作银丘 (Silverhill)，与其他章节银厅 (Silverhall)的原文差异单列TXT-010；Oldriver、Frozen Land保留各处原始拼写，不改写为Old River、Frozen Lands。
- Temple Order／Templar Knights按语境用圣殿骑士团／圣殿骑士；Holy Order of Paladins用圣骑士团，Paladin仍为圣骑士。field marshal译为陆军元帅。受封前后的Edward／Sir Edward与变量名保持原资源区分。
- Berserker's Armour、Berserker's Helmet、Earrings of Viper、Hammer of Lightning、Invulnerability Formula、Radagast's Isolator、Sphere of Magic、Power Concentrate、Divine Cross沿用狂战士护甲、狂战士头盔、毒蛇耳环、闪电战锤、无敌配剂、拉达加斯特的隔绝药剂、魔法宝珠、魔力浓缩液、神圣十字架。
- 原文限时任务的before turn N按LESS_EQUAL_N条件译为“第N回合结束前”。修道院祝福提示改用“受祝福的部队”，与脚本的适用单位过滤一致；每日200金币税收提示保留。
- H11_Lich_damage的拉丁句采用独立句子直译，出处与处理见第4批记录。原文纯标点的坐骑反应原样保留；通关提示保留原商品名Age of Fear: The Undead King。

## 恶魔战役第1批术语（2026-11-26）

- Bel'Kara＝贝尔卡拉、简称Kara＝卡拉，沿用现有译名。新增暂定人物名Xar'Yagon＝扎尔雅贡、Yagon＝雅贡、Astaroth＝阿斯塔罗斯；blood lord＝血契之主，指本篇恶魔的主从关系，不是吸血鬼种类名称。
- Conclave沿用秘会，Fiend沿用凶魔；Artificer／Demonologist／Summoner分别沿用炼金工匠／恶魔术士／召唤师。Nesting Doll沿用套娃。
- Human Realm＝人界 (Human Realm)，Void＝虚空 (Void)；Tower of the Void与Tower of Void均译虚空之塔，并在每句保留对应英文拼写。Underworld／underworld沿用冥界并保留原文大小写；泛称hell译地狱。
- 开场咒语包含虚构音节与真名，暂保留原文，不将未知词编译成确定的法术含义；同一咒语在叙事和对白中保持一致。

## 恶魔战役完成批术语（2026-11-26）

- 沿用珀西瓦尔爵士、爱德华爵士、马克神父、泽兰、吉尔洛克、多林、吉姆利、曼库魔、鬼火、尸妖、骸骨投石车。新增暂定：Sir Cornish＝科尼什爵士、Dur'Asiel＝杜尔阿西尔（Asiel＝阿西尔）、Segb＝塞格布、Dwarf Rogue＝矮人游荡者。
- 按地图建议使用沃尔夫霍尔特堡 (Fort Wolfholt／Wolfholt)、尼特里科 (Nitriko)，各句保留实际英文；骨河 (Bone River)、红堡 (Red Castle)、兽人丘陵 (Orcs Hills)沿用已有名称。Shadowmarches与既有Shadowmarshes同译暗影沼泽，英文差异保留；C13原文Underground译地下世界 (Underground)，不擅自改为Underworld。Central Kingdom暂译王国腹地 (Central Kingdom)，Demon Realm＝恶魔界 (Demon Realm)。
- 地图剧情节点Ancient Crypt＝古老墓穴、Undead Siege＝亡灵围城、Barbarian Princess＝野蛮人公主、Friends from Hell＝地狱来客、Village Raid＝村庄遇袭、Chimeras Attack＝奇美拉来袭、Escaped!＝逃出生天！、Swamp Beasts＝沼泽巨兽、Out of Swamps＝走出沼泽、The Queen of Hell＝地狱女王；每个标签均附原始英文。人物名作地图标签时也保留英文。
- Chaos Hydra按当前chaoshydra单位用烈焰多头蛇；Hellblazer用地狱雷炮；Amulet of Life按AmuletOfLifeItem用健康护符；Collar of Command用统御项圈。Healing Brew／Magic Potion分别沿用治疗药液／魔力恢复剂；Fire Stone＝火焰符文石；Vial of Blood＝瓶装鲜血；Scroll of Tutor＝导师卷轴。
- 当前任务奖励采用地狱蜡烛（HellishCandleItem）及蛮力药液与金条（StrengthPotionItem／GoldBarItem），与旧英文标签的差异见TXT-012、TXT-014。虚构鬼火语言保留音节，括号内释义译为中文。

## 绿皮战役第1批术语（2026-11-26）

- Katzok沿用卡佐克；Stuhard Bloody Axe暂译斯图哈尔·血斧。后续同一父亲出现Stuharg、Sturharg拼写，暂统一中文斯图哈尔，原文差异见TXT-015。兽人对白保持短句与名字自称，不额外添加方言；普通叙述正常行文。
- Harvest Festival＝丰收节 (Harvest Festival)、Caravan＝商队 (Caravan)、Dead Night＝亡灵之夜 (Dead Night)，作为地图剧情节点保留英文。铁皮人是兽人对披甲人类的称呼，不替换正常单位名Knight＝骑士；Monk＝僧侣、Peasant＝农民、Pig＝猪、Treasure Chest＝宝箱沿用现有单位表。
- 后续起点Hurl暂译赫尔，需在归乡批次结合完整人物对白继续复核。

## 绿皮战役完成批次术语（2026-11-26）

- Hurl＝赫尔、Razhir＝拉兹希尔、Dathnog＝达斯诺格、Sir Thomas＝托马斯爵士；Taz沿用塔兹，Sir Lucan沿用卢坎爵士。父亲Stuhard／Stuharg／Sturharg仍统一斯图哈尔；Bloody Axe Clan＝血斧氏族、Shadow Clan＝暗影氏族、War Clan＝战争氏族。人名音译暂定，原始键不变。
- Wyverncastle采用用户地点表的威文城堡 (Wyverncastle)；Iceland／Icelands沿用冰原并分别保留英文。Orcs Village沿用兽人村落 (Orcs Village)，Brawl Arena沿用斗殴竞技场 (Brawl Arena)。
- 地图节点：Welcome Home＝归乡、Uncle Hurl＝赫尔叔叔、Dwarven Mines＝矮人矿场、Labyrinth＝迷宫、Mages and Demons＝法师与恶魔、Goblin Assassins＝地精刺客、Swamp Witch＝沼泽女巫、Undead Servants＝亡灵仆从、Chieftain＝酋长、Cultists Camp＝邪教徒营地、Dragon Slayer＝屠龙者；全部附对应原始英文。
- GoldBarItem沿用正文金锭；DragonTeethItem沿用龙牙，区别于DragonSwordItem／巨龙之剑。Armour／Helmet of Haste沿用迅捷护甲／迅捷头盔；Stone Golem＝岩石魔像、Slime＝史莱姆。只修正本批新增文本，不批量覆盖其他批次现有译文。
- 卡佐克、赫尔、拉兹希尔和塔兹的对白保留简短直接、名字自称的特色，叙事仍用自然中文。dead-meat作为兽人蔑称译死肉，不代替正常单位名；iron men沿用铁皮人。

## 森林战役第1批术语（2026-11-26）

- Nairi＝奈丽、Karli＝卡莉、Balvar＝巴尔瓦、Lord Azil＝阿齐尔领主、Sir Galad＝加拉德爵士，沿用现有译名。Ted暂译泰德，Slurpy暂译斯勒皮；相关死亡对白因初始化引用提前翻译，角色加入剧情仍待后续。
- Dryad＝林妖、Drider＝蛛人、Dire Bear＝恐熊、Vampire Hydra＝吸血多头蛇、Footman＝步兵、Barbarian＝野蛮人、Abomination＝憎恶。竞技场Announcer沿用正文角色名播报员；此前马戏团语境的报幕员不作批量替换。
- Pit-Master＝角斗场总管；the Mother在奈丽祈叹中暂译母神，不补造具体神名。Chimera Blood＝奇美拉之血。
- Dryads Forest＝林妖森林 (Dryads Forest)、Arena＝竞技场 (Arena)。战役标题Nature of the Monster沿用怪物的本性；欢迎提示保留原商品／战役英文名称。
- 旁白保留法师第一人称的冷酷、讥讽和自负；奈丽与巴尔瓦的争执保持自然口语。先前兽人的第三人称自称风格不移用于本战役；原文特意用Balvar自称的惊慌句仍保留。

## 森林战役第2批术语（2026-11-26）

- Zellan＝泽兰、Lexa＝莱克莎、Noea＝诺娅沿用既有译名；Lechianina Xaviera暂译莱希安妮娜·泽维拉，为莱克莎自报的全名。Dag＝达格、Iron Bark＝铁皮、Hermione＝赫敏暂定；Iron Bark在此为树人姓名，不是兽人对人类士兵的泛称。
- Cappy＝小菇帽、Mellea＝蜜菇、Clawsy＝爪爪采用昵称式译法，保留蘑菇笑话与角色口吻，不改原始脚本姓名。Mandragoras＝曼德拉草、Mandrake Root＝曼德拉草根；Fungusoid＝菌人、Insectoid＝虫人、Insectoid Hunter＝虫人猎手、Swamp Willow＝沼泽柳。
- Damp Ridge＝潮湿山脊 (Damp Ridge)、Forlorn Swamp＝荒寂沼泽 (Forlorn Swamp)、Great Undercroft＝巨型地窟 (Great Undercroft)、Undercroft＝地窟 (Undercroft)、The College of Gohwart＝戈沃特学院 (The College of Gohwart)。ditch-and-quit暂译“弃地奇”游戏，保留原文戏仿，不替换为另一作品的正式名称。
- 地图标签Escape＝逃脱、Mandragoras Field＝曼德拉草原野、Nature Choice＝自然的抉择、Demonic Tomb＝恶魔陵墓、Insectoid Tunnels＝虫人隧道、Bug Wars＝虫群战争；所有地点标签附原始英文。Undead Altar／Swamp Witch／Dwarven Mines／Underground沿用亡灵祭坛／沼泽女巫／矮人矿场／地下世界。
- Control Nature提示对应当前林妖属性ControlPlantSpell，统一为正文的控制植物；Flame Throwers任务条件实际指dwarfflamethrower，统一为矮人工程师。见TXT-018。Gold Bar／Silver Bar沿用金锭／银锭，Warhorn＝战争号角，Fire Rune Stone＝火焰符文石，Fire Wand＝火焰魔杖，Thorn Bracelet＝荆棘手镯，Battle Mask＝战斗面具。

## 森林战役第3批术语（2026-11-26）

- Undead Crypt＝亡灵墓穴 (Undead Crypt)；Corrupt Wood＝腐化林地 (Corrupt Wood)。地点标签原文为Corrupted Forrest（双r），中文采用腐化森林 (Corrupted Forrest)，保留英文拼写，不替换成别处的Corrupted Forest。
- Dracolich＝龙巫妖、Nature Sorceress＝自然女巫、Skeleton Mage＝骷髅法师、Sacrificial Mask＝献祭面具，沿用正文术语。F15_GhostDragon仍保留技术键，不按键名改动角色标签。
- 墓穴与森林对白保留巴尔瓦、莱克莎之间的挖苦及奈丽的制止口吻；arthritis笑话译为“关……关什么炎？”，与关节炎对应，不保留生硬的英语音节。

## 森林战役完成批次术语（2026-11-26）

- Sobor＝索博尔、Virohedo＝维罗赫多、Earl Antone＝安通伯爵、Akoid＝阿科伊德、Baron David＝戴维男爵、Bouser＝鲍瑟、Bel'Xella＝贝尔·塞拉（简称Xella／塞拉）暂定音译。Loroos＝洛鲁斯、Cherry Bark＝樱桃树皮、Fugsy＝弗格西。Father Jonat沿用乔纳特神父，Blademaster沿用剑术大师。
- Stonehenge＝巨石阵、Blood Moon＝血月、City Gates＝城门、The End＝终章、Pit Fights＝角斗坑之战、The Devil＝恶魔、Black Monolith＝黑色巨碑；地点标签全部附对应原始英文。Tanner's Road＝制革匠街 (Tanner's Road)，Pits＝角斗坑 (Pits)。Three Devils沿用三魔峰 (Three Devils)。
- 扩展入口Elementalist／Blood and Moon分别沿用元素使／血与月；原商品名Age of Fear 3: The Elementalist Expansion和Age of Fear 3: The Blood and Moon Expansion保留英文。Grey Top Mountain沿用灰顶山 (Grey Top Mountain)，Silent Forest沿用寂静森林 (Silent Forest)。
- Ring of Antivenom＝抗毒戒指，Amulet of Destruction＝毁灭护符，Archmage Hood＝大法师兜帽，Shimmer＝微光，Ring of Lighting＝闪电戒指，Invulnerability Potion＝无敌配剂，沿用正文物品标签。War Ogre＝战争食人魔，Mancubus＝曼库魔。
- Nature Spring沿用自然之泉 (Nature Spring)，治疗提示限定每个受伤单位的一处重伤，避免把原文all healed扩大为全部重伤清除，见TXT-019。Pigada Kedavra保留原文咒语。泽兰及其继任者的第一人称旁白按各结局语境分别处理，不改写为同一个叙述者。

## 矮人战役第1批术语（2026-11-26）

- Gilrock＝吉尔洛克、Fin＝芬、Gimli＝吉姆利、Dorin＝多林、Erin＝埃林沿用既有译名；Kelogo暂译凯洛戈。The Legend of Gilrock沿用吉尔洛克传奇。
- Sewers＝下水道 (Sewers)、Old Friend＝老朋友 (Old Friend)、Lost Brooch＝遗失的胸针 (Lost Brooch)。普通酒馆、码头和仓库未给专名时不擅自添加英文地名。
- Waste Golem单位名沿用污秽魔像（game.object.shitgolem.name），不按内部键直译；Giant Rat＝巨鼠，Slime＝史莱姆，Power Strike＝强力打击，Prayer Beads＝念珠。
- 旁白采用矮人向孩子讲往事的口语，以“咱们”“伙计”等表现粗犷语气，不用刻意难懂的方言拼写。吉姆利的醉话保留断句、笑声和打嗝；Twilight的文化梗译作《暮光之城》。不替未在本批确认的叙述者补姓名。

### 矮人战役第2批：全文补齐

- Sel'Zata＝塞尔·扎塔、Eugot＝尤戈特、Gindalf＝金达尔夫、Gurez＝古雷兹、Iosam＝伊奥萨姆、Dori＝多里、Ottela＝奥特拉、King Blare＝布莱尔国王，暂定音译。Dori与已有Dorin／多林保持区分；Balin／巴林、Taz／塔兹、Vladamir／弗拉达米尔、Willsama／威尔萨玛沿用既有译名，不自动修正英文拼写。
- Lord Katras The Mighty＝威武的卡特拉斯领主；High Lord Azil＝大领主阿齐尔。源文桥上称呼不一致，保留并记录TXT-020，不擅自把Katras替换成Azil。House of Vale＝维尔家族，为家族而非地名。
- Greyrook＝格雷鲁克 (Greyrook)、The Dwarven Northerlands＝矮人北境 (The Dwarven Northerlands)、The Northerlands＝北境 (The Northerlands)、The Mountain Kingdom＝山中王国 (The Mountain Kingdom)、Snowcliff＝雪崖 (Snowcliff)、Old Devil＝老魔头火山 (Old Devil)，暂定地名；寂静森林 (Silent Forest) 沿用既有译名。所有地点保留原英文大小写及单复数。
- Night Raid＝夜袭、Crossroads＝十字路口、Harpies Lair＝鹰身女妖巢穴、Forest Fight＝森林之战、Elementals Lake＝元素之湖、Spiders Cave＝蜘蛛洞穴、Dragon's Cave＝龙穴、Bridge Brawl＝桥上斗殴、Entrance Hall＝入口大厅、Treasure Vault＝宝库、Throne Room＝王座厅、Undead Tunnel＝亡灵隧道、Dark Castle＝黑暗城堡、Paladins Order＝圣骑士团；作为地点时均附原文括号。不把Spiders Cave、Harpies Lair或Paladins Order擅自补成带撇号的英文。
- Mechanical Hydra是本段对白对hydramechanical的称呼，沿用当前单位名发条多头蛇；Hydra＝多头蛇、Saint Warhammer＝圣徒战锤、Holy Church＝圣教会、All Seeing Eye＝全视之眼。原文多处简写或旧拼法不改变技术键名。
- Girl-Rock的打趣采用“吉尔妞”；holy／holey warrior的烂笑话采用“圣战士／剩战士”，保留人物拿双关逗趣的语境。Mea Culpa、Vescere bracis meis作为拉丁文口令保留原拼写；虚构含混呓语按发音表现，未知署名???原样保留。

### 钢铁杀手之谜第1批

- Angela／Nazell／Gunther／Father Jonat沿用安吉拉／纳泽尔／冈瑟／乔纳特神父；High Priest＝大祭司，Holy Council暂用神圣议会，Holy Church仍用圣教会。Sister Marissa＝玛丽莎修女，Brother Bartolomeu＝巴托洛梅乌修士，暂定音译。
- Millicent Cathedral暂译米利森特大教堂 (Millicent Cathedral)，Westlyn沿用韦斯特林 (Westlyn)。Cathedral＝大教堂 (Cathedral)、Vampire Crypt＝吸血鬼墓穴 (Vampire Crypt)、Night Assault＝夜袭 (Night Assault)、Hungry Wolves＝饥饿的狼群 (Hungry Wolves)。
- Count Babytooth／Professor Baldsworth／Father Puckerfish分别用乳牙伯爵／秃头教授／撅嘴河豚神父，均为安吉拉的挖苦称呼，不新增人物身份。Holy Sponge用神圣海绵，保留对修士酒量的调侃。
- Royal Guard＝皇家卫士、Silver Pistol＝白银手枪、Swamp Mace＝沼泽钉锤、Sea Diver＝潜海者、Naga＝娜迦，沿用正文术语。叙述中泛指亡灵的ghoul不强行认定为特定食尸鬼单位；课堂提示的Elementals按元素类生物理解。

### 钢铁杀手之谜第2批

- Iron Five暂译钢铁五巨头，指五名犯罪头目组成的势力群体。Grogan Hellhammer＝地狱之锤格罗甘、Nonus＝诺努斯、Saint Cornish＝圣科尼什，暂定译名；Cornish沿用科尼什，不凭同名推断与科尼什爵士的身份关系。Indulf Blackheart沿用黑心因杜尔夫。
- Brass Shield Inn＝黄铜盾旅店 (Brass Shield Inn)、Crystal Forest＝水晶森林 (Crystal Forest)，沿用地图译名并保留原文冠词情况。Claw Mountain＝利爪山 (Claw Mountain)，Claw简称＝利爪山 (Claw)，与地图Claw Mountains／利爪山脉对应，英文保持单复数与简称原样。
- Morbak＝莫尔巴克 (Morbak)、Morbak Gardens＝莫尔巴克墓园 (Morbak Gardens)，后者按贵族墓地语境处理；Millicent＝米利森特 (Millicent)，与大教堂全称区分。Grave Diggers地点标签＝盗墓贼 (Grave Diggers)。Dark Castle沿用黑暗城堡 (Dark Castle)。
- Fire Pistol／Ring of Scholar沿用烈焰手枪／学者戒指；Earth Elemental／Water Elemental沿用土元素／水元素。Nazell Maneuver为安吉拉戏称“纳泽尔绝技”，不是新增技能名称。Holy Man／Saint是未知第五名头目的外号“圣者”／“圣人”，本阶段不据后续剧情提前改成真名。

### 钢铁杀手之谜第3批

- Swamp Chase＝沼泽追踪 (Swamp Chase)、Yazgut's Fort＝亚兹古特的堡垒 (Yazgut's Fort)。Yazgut在地图地点标签中用亚兹古特 (Yazgut)，人物姓名仍为亚兹古特；不得因原文字面相同而把地点括号直接复用到人名。
- Morbak Gardens、Brass Shield Inn、Claw Mountain、Claw Mountains分别沿用莫尔巴克墓园、黄铜盾旅店、利爪山、利爪山脉，地点均附原英文并保留单复数。Hellhammer clan＝地狱之锤氏族，与Grogan Hellhammer／地狱之锤格罗甘对应，暂定。
- Iron Golem、Swamp Beast、Warg、Wight、Goblin Wolf Rider、Naga Warrior、Sea Diver沿用钢铁魔像、沼泽巨兽、座狼、尸妖、地精狼骑兵、娜迦战士、潜海者。Undead Bane／Sprite Stones／Gold Bar沿用亡灵克星／精灵石／金锭。钢铁魔像说话使用简短指令句，吼叫用拟声表达，不增添对白内容。

### 钢铁杀手之谜第4批

- Grogan's Bandits＝格罗甘的强盗 (Grogan's Bandits)、Grogan's Rogues＝格罗甘的打手 (Grogan's Rogues)、Grogan Hellhammer地点标签＝地狱之锤格罗甘 (Grogan Hellhammer)、Grogan's Fortress＝格罗甘的堡垒 (Grogan's Fortress)、Dwarven Blacksmith＝矮人铁匠 (Dwarven Blacksmith)。人物名仍用格罗甘、吉尔洛克、芬、冈瑟。
- Dwarven Rogue／Dwarven Warrior／Dwarf Warrior沿用矮人游荡者／矮人战士／矮人战士。Dwarven Mine是矮人地雷，不是矿场；Dwarf Miner＝矮人矿工。菌人长老、虫人蛮兵、虫人猎手、火焰符文石、迅捷头盔、迅捷护甲、力量战锤、机械之心沿用正文术语。
- big cheese用“大奶酪”保留矿工误解的笑话，随后明确说“管事的人”；Exterminatrix暂译灭虫女王，为安吉拉戏称，非技能名。冈瑟被称beastman时使用野兽朋友，不误译成绿皮兽人。Fin署名、对白Finn和Gil简称统一沿用芬、吉尔，不改原键名。

### 钢铁杀手之谜第5批

- Clodius暂译克洛狄乌斯，Ursus暂译乌尔苏斯；Balbus／Nonus沿用巴尔布斯／诺努斯。Brilliant Balbus是讽刺称呼，译为“聪明绝顶”的巴尔布斯，不新增人物名称。
- Butterport Beach＝巴特港海滩 (Butterport Beach)，Butterport／King's Sea沿用巴特港 (Butterport)／国王海 (King's Sea)。Run!为地图事件标签，采用快跑！ (Run!)，不擅自改成地名。
- Naga Warrior、Sea Diver、Octopod、Harpy、Black Dragon沿用娜迦战士、潜海者、章鱼、鹰身女妖、黑龙。Assassin's Armour／Assassin's Helmet／Invulnerability Formula沿用刺客护甲／刺客头盔／无敌配剂；本段“shooty gun”按独眼巨人的幼稚口吻处理，不替换成未经证实的武器型号。

### 钢铁杀手之谜第6批

- Sir Percival＝珀西瓦尔爵士、Bel'Kara＝贝尔卡拉、Kara＝卡拉、King William＝威廉国王，沿用已有译名。Dal'Atos暂译达尔阿托斯，简称Atos＝阿托斯；Bel'Bexi暂译贝尔贝克茜，简称Bexi＝贝克茜。
- Knight in Distress＝困境中的骑士 (Knight in Distress)；Red Castle／Underworld／Human Kingdom分别沿用红堡 (Red Castle)／冥界 (Underworld)／人类王国 (Human Kingdom)。
- tiefling暂用提夫林，Beelzebubs用别西卜，保留低阶与高阶方言的原文区分，不自行补充种族设定；pit snails暂译地穴蜗牛，firetoss按扔火球游戏表达，均非已核对的正式单位或技能名。Knight's Mace沿用骑士钉锤，Succubus沿用魅魔。
- Sir Brags-a-Lot用吹牛爵士，smell-caster用臭气法师，均为人物戏称。V21_Percival_death保留闭目养神的对白，不因技术键含death而增添阵亡叙述。

### 钢铁杀手之谜第7批

- Forest Treasure＝森林宝藏 (Forest Treasure)；Ent沿用树人，Mandragora用曼德拉草，Mandrake Root沿用曼德拉草根，按原文保留开场与战斗署名差别。Maul of Strength／Ruby沿用力量重锤／红宝石。
- 树人分节发音用少量停顿表现；talking toothpicks与potted plants译为会说话的牙签、盆栽，是安吉拉对敌人的挖苦，不作为单位正式名称。

### 钢铁杀手之谜第8批

- Mordin＝莫尔丁、Lord Cromsbane＝克罗姆斯班阁下、Sokolot＝索科洛特、Dilbo＝迪尔博、Eadulf＝伊杜尔夫，暂定译名。Eadulf是替身的名字，与Indulf／因杜尔夫区分；Dulf／Dulfy是因杜尔夫的戏称，使用杜尔夫／小杜尔夫。Vladamir沿用弗拉达米尔，不改英文拼写。
- Black Knight's Table作为地下赌场场所，译为黑骑士赌厅 (Black Knight's Table)；Crimson Isle暂译绯红岛 (Crimson Isle)。Dark Castle、Millicent Cathedral、Underworld沿用黑暗城堡、米利森特大教堂、冥界，地点附原文括号。不据岛屿线索自动改动CrulIsland等技术键。
- Lord Toasty＝烤火勋爵、Duchess of Shootersdale＝枪鸣谷女公爵，均为武器昵称；Sir Black Bottom＝黑屁股爵士、Suckalot＝奶娃子、Blacky McKnighty＝黑不溜秋的骑士先生，均为调侃，不新增正式人物／地名。Naga eyes保留“娜迦眼”的骰子笑话。
- Death Seeker／Dwarven Engineer／Dwarven Rogue／Magical Hourglass沿用寻死者／矮人工程师／矮人游荡者／魔法沙漏。赌场牌、骰子和杯子玩法分别称纸牌、骰子、猜杯子；通用小游戏资源及脚本英文范围保持原统计。

### 钢铁杀手之谜第9批

- Crul Island沿用地图建议名克鲁尔岛 (Crul Island)；Hamlin Forest采用汉姆林森林 (Hamlin Forest)，英文按本句大写H，不改成地图的hamlin。Boneyard暂译白骨荒原 (Boneyard)。保留前批Crimson Isle／绯红岛的原文名称差异，不自行统一英文或技术键。
- 谢拉、冈瑟、泽兰、莱克莎、巴尔瓦、奈丽、威廉国王和马科斯沿用既有译名。Misses Norwich是针对“不是女巫”的口头戏称，译作“不是女巫”夫人，不另建诺里奇姓氏或地点。
- Juggernaut Golem／Armoured Guardian／Clockwork Hydra沿用毁灭魔像／装甲守护者／发条多头蛇。Dracolich和Ghost Dragon分别保留龙巫妖、幽灵龙；不因同一单位资源而抹去原文用词差异。构装体、蟹神、蟹钳、黑暗精灵法杖、纯净魔力沿用正文。
- 海族建筑沿用蟹人庇护所、水母养殖场、娜迦神殿、章鱼洞穴、风暴岩；本批Crabman Sanctuary与通用菜单Crabmen Sanctuary按各自原文保留单复数。Vampire Hunter Order称吸血鬼猎人组织，不套用没有来源的骑士团称号。
- 安吉拉保留挖苦、枪械笑话和对父亲的亲昵；冈瑟平时关怀克制，战斗反应保留兽性。泽兰的反派独白、巴尔瓦的夸张嗜杀、奈丽的家庭式调侃各自保留。娜迦用适量“嘶”表现发音，不堆叠重复字。
- 五条线索的继续选项按脚本阈值3明确为“五条线索中须至少找到三条”；另一条仍为全部五条。不在选项里提前揭示未给出的剧情身份或路线奖励。

### 鼠人之日第1批

- The Day of the Rat＝鼠人之日；Indulf／Indulf Blackheart／Lexa沿用因杜尔夫／黑心因杜尔夫／莱克莎。Sir Edward／Marcos／King William沿用爱德华爵士／马科斯／威廉国王。Old-bones是嘲讽，用老骨头，不补写巫妖专名。
- Snowcliff／Sorodon沿用雪崖 (Snowcliff)／索罗顿 (Sorodon)。Marauders＝劫掠者 (Marauders)、Business As Usual＝照常开张 (Business As Usual)、Pitchforks!＝干草叉来了！ (Pitchforks!)，均为地图事件标签。
- Dark Acolyte／Black Spider沿用黑暗侍僧／黑蜘蛛；蝾螈只是变形威胁中的动物，不新增技能名称。治安官对应sheriff，民兵对应militia。
- 与人类战役相同的因杜尔夫／爱德华交锋台词沿用已译文本。因杜尔夫的自夸、佣金执念、莱克莎的调情与舞台式内心独白保留原意；剧情关键的年轻头像配置及角色技术名不翻译。

## 鼠人之日第2批术语（2026-12-01）

- White Whisker＝白须；Duke Fauntleroy＝方特勒罗伊公爵；Blackbottom McIntyre＝“黑屁股”麦金泰尔。均为人物称呼，不附地名括号。
- Ratmen Nest＝鼠人巢穴 (Ratmen Nest)，Sorodon＝索罗顿 (Sorodon)，Human Kingdom＝人类王国 (Human Kingdom)，保留英文地名。
- Rat Assassin／Rat Scout／Rat Guardian沿用鼠人刺客／鼠人斥候／鼠人卫士；Warrior Cyclops＝独眼巨人战士，Death Seeker＝寻死者。
- Potion of Heroism＝英勇药剂，Belt of Giant's Strength＝巨力腰带，Gold Bar＝金锭，Antidote／Advanced Antidote＝解毒剂／高效解毒剂，均沿用正文。三个限时任务依据LESS_EQUAL分别写第4、6、8回合结束前。
- 鼠人对人类的man-thing使用“人类玩意儿”，surface-walker／land-walker使用“地上人”；保留重复、短句和敌意，不刻意添加方言。

## 鼠人之日第3批术语（2026-12-01）

- Water Supply＝水源 (Water Supply)，Food Raid＝食物劫掠 (Food Raid)；鼠人巢穴附英文时保留原句的Ratmen nest／Ratmen Nest大小写。
- Dwarven Cook＝矮人厨师，White Whisker沿用白须；lady-thing译为“女人玩意儿”，与man-thing／“人类玩意儿”对应。
- Wishbone＝许愿骨，保留火鸡对白中的文化笑话。Diamond／Essence of Life／Ring of Protection沿用钻石／生命精华／防护戒指；ImprovedLifePotionItem是生命精华的内部名称，不另造显示名。
- Fire Elemental／Dwarven Warrior／Dwarven Engineer沿用火元素／矮人战士／矮人工程师；限时任务分别写第8、6、4回合结束前。

## 鼠人之日第4批术语（2026-12-01）

- Daily Dairy＝每日鲜奶 (Daily Dairy)，Invaders!＝入侵者！ (Invaders!)。Sorodon沿用索罗顿 (Sorodon)，商会称呼中保留地名英文。
- Gaddar＝加达尔；Dwarf Warrior沿用矮人战士。Cow／Bull＝奶牛／公牛，shorty-thing＝小矮子玩意儿，延续鼠人对他族的称呼。
- Magic Ring在本任务指RingOfMagicItem，沿用魔法戒指；Elixir of Swiftness＝迅捷灵药，Cheese＝奶酪。任务截止含第8／6回合，两个SpeedPotionItem写2瓶迅捷灵药。

## 鼠人之日第5批术语（2026-12-01）

- Harpies!沿用鹰身女妖来袭！ (Harpies!)；Harpy／Black Spider沿用鹰身女妖／黑蜘蛛，Sorodon沿用索罗顿 (Sorodon)。
- lady-birdies译作“女人鸟儿”，保留白须对鹰身女妖的特殊称呼；lady-thing继续用“女人玩意儿”。
- Antidote沿用解毒剂；三个奖励命令项写3瓶。任务中的Spiders是种族范围，译为“所有蜘蛛”，不改成“所有黑蜘蛛”；LESS_EQUAL_8写第8回合结束前。

## 鼠人之日第6批术语（2026-12-01）

- Burglars地图标签＝夜盗 (Burglars)；Fauntleroy estate＝方特勒罗伊庄园 (Fauntleroy estate)。Ratmen nest＝鼠人巢穴 (Ratmen nest)，保留原文大小写；Sorodon沿用索罗顿 (Sorodon)。
- Vladamir／Lady Willsama／Duke Fauntleroy沿用弗拉达米尔／威尔萨玛夫人／方特勒罗伊公爵；Vlad昵称为弗拉德。Otto＝奥托、Yancy＝扬西，后者是莱克莎临时编给因杜尔夫的车夫身份。
- Night Eye提示对应既有Night's Eye物品，统一夜之眼；Shadow Oil／Magician Staff／Enslave沿用暗影油／魔术师法杖／奴役。Regular等级用正规军；ImmortalityBraceletItem实际显示名沿用暗石手镯，不按类名新造译名。
- blue blood按贵族血统及吸血鬼品血语境译为贵族鲜血，不写成生理上的蓝色血液。弗拉达米尔保留品酒般的口吻，鼠人仍使用“人类玩意儿”“头儿”等称呼。
- 魔术师法杖任务LESS_EQUAL_7写“在第7回合结束前”，与脚本包含截止回合一致。

## 鼠人之日第7批术语（2026-12-01）

- Dark Castle沿用黑暗城堡 (Dark Castle)，Sorodon沿用索罗顿 (Sorodon)。叙述中的rat's nest为揶揄性的“老鼠窝”，不把普通称呼补成具名地点。
- Sobor／Azil／Zellan沿用索博尔／阿齐尔／泽兰；Vlad昵称沿用弗拉德，Lady Willsama仍为威尔萨玛夫人。Black Stallion为黑色骏马，不新造角色姓名。
- Vampire Hydra／Rat Guardian／Insectoid／Troll／Hydra／Ent沿用吸血多头蛇／鼠人卫士／虫人／巨魔／多头蛇／树人；Charge沿用冲锋，召唤化身沿用Summon Avatar术语。
- pit-fights译为角斗比赛；三类交付按钮不擅自增加复数数量。原对白提及数只生物，但脚本每次手动选择一个单位；各自保留叙事与实际选择范围。
- green-eyed lady指嫉妒，译为“醋坛子”，不当成外貌描述。保留弗拉达米尔的礼貌招揽逐渐变成差遣的语气，以及因杜尔夫和莱克莎的争执。

## 鼠人之日第8批术语（2026-12-01）

- Firewood＝柴火 (Firewood)，Clothes trader＝服装商人 (Clothes trader)，作为地图标签保留原文大小写；Dark Castle沿用黑暗城堡 (Dark Castle)。
- Hazel＝哈泽尔、Gilvak＝吉尔瓦克，为本批暂定人物音译。Lady Willsama沿用威尔萨玛夫人。
- Ent／Saproling／Huntress／Maul of Strength沿用树人／幼树人／女猎手／力量重锤。三个限时标签按脚本写第6、6、5回合结束前；原文Bears标签仍称“所有熊”，实际条件检查cavebear类型。
- cutthroat的服装生意笑话译为“竞争向来要人命”，保留字面死亡与竞争残酷的双关。水管工段落保留“两位大师”的暗示，不擅自补写其他作品的角色名；树人My nuts!译为“我的果子！”。

## 鼠人之日第9批术语（2026-12-01）

- Ransom!地图标签＝赎金！ (Ransom!)；Dark Castle沿用黑暗城堡 (Dark Castle)。King William／Sir Edward／Nairi沿用威廉国王／爱德华爵士／奈丽；boy-knight沿用“小骑士”，不在讥讽对白里改成正式头衔。
- House of Blackhearts＝黑心家族，对应因杜尔夫的Blackheart称号，为家族名而非地点。保留他对血统与小胡子的夸耀，不补写未出现的家族历史。
- Royal Guard／Earth Elemental／Earth Quake／Elementalist Staff沿用皇家卫士／土元素／地震／元素使法杖。Anti-Magic Drops／Magic Crystal／Flame Sword／Templar Knight's Shield沿用抗魔滴剂／魔法水晶／烈焰之剑／圣殿骑士之盾。
- Priests任务按种族范围译为所有祭司，法师任务按mage类型；三个限时标签分别写第8、6、8回合结束前。绑架失败是剧情结果，不等同于两场战斗的失败出口。

## 鼠人之日第10批术语（2026-12-01）

- Ragis＝拉吉斯、Monkee Dee＝蒙基·迪、Aurora＝奥罗拉、Tatouille＝塔图伊、Grey Capone＝格雷·卡彭、Lord Emptypint＝空杯勋爵、Constantine Blackheart＝康斯坦丁·黑心、Duchess Deirdre＝迪尔德丽公爵夫人，为本批暂定人名。保留各英文资源键和不同拼写；White Whisker沿用白须，Grand Master Whisker为对白中的“白须大师”。
- Ashlands＝灰烬荒原 (Ashlands)，King's Sea＝国王海 (King's Sea)，Elven Tower＝精灵塔 (Elven Tower)，Great Lighthouse＝大灯塔 (Great Lighthouse)，Red Castle＝红堡 (Red Castle)，Frozen Lands沿用冰封之地 (Frozen Lands)。The Salty Dog沿用咸狗酒馆；The Black Knight's Table沿用黑骑士赌厅，出现地名时保留各处英文名称及大小写。
- Dark Oracle叙事称呼译为黑暗神谕者；对应单位显示名Fallen Angel仍为堕落天使，不替换核心单位名称。Oracle沿用神谕者；Toxicologist沿用毒药师；据点旧称Plague Cannon沿用实际单位显示名酸液炮；Rat Thrull沿用鼠人奴仆。
- Armourer沿用军械坊；Assassins Lair沿用刺客巢穴；Sage Temple沿用贤者神殿；Toxicologist Workshop沿用毒药师工坊。Night's Eye统一夜之眼、Night Robe统一暗夜长袍，保留暗石手镯的实际显示名。
- 保留原始开门咒语及驱魔拉丁文，不把错误念咒修成正确咒语。二十年是叙事时间，访问次数、日事件与随机数是脚本条件，中文不擅自换算。
- 精灵塔首项任务奖励按脚本完整写作“抗魔盾与魔法水晶”，原英文只列抗魔盾，详见TXT-022。

## 开放战役第1批（2026-12-01）

- Open在战役标题中统一作“开放战役”；小型阵营是Minor factions的玩法分类，不暗示条目数量。公开简介保留16个双语名称。
- Air Elemental＝风元素，Stone Giant＝岩石巨人，Monk＝僧侣，Regrowth＝复生，沿用正文；Rat Brawler／Assassin／Grenadier／Sage分别使用鼠人格斗士／鼠人刺客／鼠人掷弹兵／鼠人贤者。旧称plague cannons依照既有据点术语使用酸液炮。
- King's Sea＝国王海 (King's Sea)、Westwall Mountains＝西墙山脉 (Westwall Mountains)、Crystal Forest＝水晶森林 (Crystal Forest)、World's Knot＝世界之结 (World's Knot)、Western Lands＝西部领地 (Western Lands)、Earth＝地球 (Earth)。人类王国与冥界作为地名时保留原文括号；各处英文大小写分别保留。
- Age of Fear系列商品名保留英文。英雄说明中的旧产品可用性文字按源文件保留，不因Total包含相关内容而擅改购买条件；真实所有权门槛未实测。
- 沙虫队伍“只有一条沙虫”与“不能俘获”按原文说明保留；不把建立资源键等同于验证全部玩法限制。
