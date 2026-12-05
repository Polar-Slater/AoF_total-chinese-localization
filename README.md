# Age of Fear: Total — 简体中文汉化

Work in progress · Translation v0.1.0 · Game v11.0.5 · Locale `zh`

Simplified Chinese translations for the interface, gameplay text, events and campaign stories. Untranslated text falls back to English.

## Progress

Repository update, 2026-12-01: 34 script-generated labels for cups, cards and roulette are localized in a separate minigame batch. The build generates three display-only XML overrides from hash-checked local game resources, plus Chinese labels and English fallback. All 2,709 display cases pass the actual script engine in Chinese, English and a third-locale fallback check. Installed locally on 2026-12-01 after a verified full 56-file backup: all 61 mod files match staging, including 50 properties / 24,705 entries and three XML overrides. All 55 unrelated existing files and the description/configuration are preserved. See `inspection/minigames-installation-validation.json`. No Steam upload, GitHub push or in-game test occurred. See `docs/batches/MINIGAME-SCRIPTS-BATCH1.md`.

Previous installation baseline, 2026-12-01 through open-campaign batch 1: all 48 runtime files / 24,633 entries matched that build. This installation adds 271 content entries across 17 new resources for all 16 open campaigns and the deduplicated review dialogue. A fresh full 39-file rollback backup and all 56 installed files were hash-verified; 38 previous files remain unchanged. The installed description is 3,500 UTF-8 bytes (repository: 3,501 including final newline); campaign tables retain bilingual names and percentage-only progress. Fonts, licenses, preview, map and non-description configuration were preserved. See `inspection/open-campaigns-installation-validation.json`. No Steam upload, GitHub push or in-game test occurred. Resource coverage does not establish whole-game coverage, runtime discovery or layout correctness.

| Resource | Translated | Coverage |
| --- | ---: | ---: |
| 界面与正文 | 4,215 / 4,215 | 100% |
| 通用事件 | 2,144 / 2,144 | 100% |
| 通用对话 | 1,019 / 1,019 | 100% |
| 亡灵战役：死灵法师的崛起 | 732 / 732 | 100% |
| 人类战役：爱德华爵士传 | 842 / 842 | 100% |
| 恶魔战役：恶魔的恋人 | 889 / 889 | 100% |
| 绿皮战役：部落 | 624 / 624 | 100% |
| 森林战役：怪物的本性 | 2,086 / 2,086 | 100% |
| 矮人战役：吉尔洛克传奇 | 1,652 / 1,652 | 100% |
| 永生之旅：独立对话文件 | 275 / 275 | 100% |
| 海盗！：独立对话文件 | 239 / 239 | 100% |
| 元素使：独立对话文件 | 18 / 18 | 100% |
| 血与月：独立对话文件 | 130 / 130 | 100% |
| 维克多的实验：当前关卡正文 | 114 / 114 | 100% |
| 维克多的实验：独立对话文件 | 238 / 238 | 100% |
| 风暴山：当前关卡正文 | 536 / 536 | 100% |
| 风暴山：独立对话文件 | 118 / 118 | 100% |
| 生者与死者：当前关卡正文 | 293 / 293 | 100% |
| 生者与死者：独立对话文件 | 41 / 41 | 100% |
| 战争机器：当前关卡正文 | 323 / 323 | 100% |
| 战争机器：独立对话文件 | 52 / 52 | 100% |
| 吸血鬼猎人战役：钢铁杀手之谜（不含单列扩展） | 3,972 / 3,972 | 100% |
| 鼠人战役：鼠人之日（不含单列扩展） | 3,710 / 3,710 | 100% |
| 16个开放战役：介绍、英雄选择与失败文本 | 267 / 267 | 100% |
| 开放战役共用评价对白（去重） | 4 / 4 | 100% |

The completed Undead resources and the then-current table description were installed locally on 2026-11-26 after a fresh full-folder backup. Undead batches 6–16 add 481 content entries, bringing installed coverage to 732/732. That installation contained 18 runtime files (10,545 entries including metadata) and a 3,340-byte description, now superseded by the Human installation below; fonts, licenses, preview and non-description metadata were preserved. See `inspection/undead-completion-installation-validation.json`. No Steam upload or in-game test was performed.

All completed expansion resources and the previous description were installed locally on 2026-11-21 after a full backup and hash verification. That installation contained 17 runtime files and 10,044 entries including metadata, before the campaign-reaction update above. No Steam upload was performed; in-game review remains deferred.

Undead campaign resources are now fully translated: 344/344 level entries and 388/388 dialogue entries. This includes the main story, expansion store gateways and miscellaneous dialogue. Runtime review and the historical review-dialogue loading warning remain pending.

Counts exclude metadata and measure entries, not words. One entry may contain a full story page. The two shared properties files are fully covered; separate campaign/expansion dialogue and script-generated English remain outside these totals.

The Quest for Immortality's conversation resource is fully translated: 14 AXX groups, nine battle-reaction groups and seven return-to-game groups, totaling 275 content entries. Six return greetings are defined in the core game; the Free World group's eight entries have no matching XML in the installed archives, so their runtime use remains unverified. This resource is installed locally; file coverage does not establish whole-expansion completion.

Pirates! now has all 18 dialogue groups translated (239/239 entries), including 14 story groups and four battle-reaction groups. Its runtime resource is installed locally; complete file coverage does not establish whole-expansion completion.

The Elementalist's five dialogue groups are fully translated (18/18 entries), including both battle reactions. The resource is installed locally.

The Blood and Moon's 21 independent dialogue groups are fully translated (130/130 entries), including both campaign variants and all battle reactions. This resource is installed locally; game testing remains deferred.

The Victor's Experiment adds 238 independent conversation entries and 114 current level entries. Its old expansion properties are outdated; current level text comes from the matching Vampire Hunter campaign resource and is checked against the expansion XML. These expansion entries are counted separately from main-campaign progress. The build is installed locally.

The Storm Mountain adds 536 current level entries and all 118 independent conversation entries (21 groups). Current campaign text is verified against the expansion XML; one ghost-cave reaction has a definition but no verified trigger reference. Four linked main-campaign VXX groups are now translated separately (18 entries); they remain outside this expansion file coverage. These resources are installed locally.

The Quick and The Dead adds 293 current level entries and all 41 independent dialogue entries (four groups). Both files are XML-checked, including the payment and recruitment choices. The rose-giving dialogue has no verified trigger reference. These resources are installed locally.

War Machine adds 323 current level entries and all 52 independent dialogue entries (six groups). Current campaign text, quest choices, material dependencies and rewards are checked against the expansion XML. These resources are installed locally; automated checks do not establish in-game behavior.

通用事件 / 通用对话 and campaign stories are separate workstreams. Each collaborator edits their assigned resources and preserves the other section. See the [work plan](docs/LOCALIZATION-PLAN.md).

The Tale of Sir Edward resources are fully translated through Human batch 4: 842/842 content entries (100%), comprising 456 level entries and 386 dialogue entries in 51 groups. The final batch adds 682 entries and covers all remaining main-story, optional, ending and supplementary text. Full XML coverage, 19 boards, choices, task conditions and base calls were checked; runtime behavior remains untested. At Human completion, the repository had 20 runtime files (11,391 entries including metadata). Both Human files and the updated 3,342-byte description were installed locally on 2026-11-26 after a verified full backup. All 28 mod files match staging; the 20 runtime files match the repository. Fonts, licenses, preview and non-description configuration were preserved. See `inspection/human-completion-installation-validation.json`. No Steam upload or in-game test was performed. See `docs/batches/HUMAN-CAMPAIGN-BATCH4.md`.

The Demon's Lover resources are complete through Chaos batch 2: 889/889 content entries (100%), comprising 487 level entries and 402 dialogue entries across 53 groups. The final batch adds 806 entries, including all remaining story, choices, endings and supplementary dialogue. All 108 XML nodes, 24 boards, 15 choices and 35 tasks were checked; the original fictional language is retained. Two reward-label differences follow the current script and are recorded internally. At Chaos completion, the repository contained 22 runtime files / 12,284 entries including metadata. Installed locally on 2026-11-26 through the Yazgut batch: all 29 runtime files / 17,675 entries matched that build; the Vampire Hunter completion installation supersedes this baseline; the installed description is 3,351 UTF-8 bytes (repository file: 3,352 including its final newline). See `inspection/campaigns-through-yazgut-installation-validation.json`. See `docs/batches/CHAOS-CAMPAIGN-BATCH2.md`.

The Horde is complete through Greenskins batch 2: 624/624 entries (383 level entries; 241 dialogue entries across 45 groups). The remaining 522 entries cover all story, choice, outcome and supplementary dialogue resources. The full audit checks 104 XML nodes, 23 boards, 31 choices, 30 tasks and three shared-base choices. Three task labels follow the actual script rewards/deadline; four dialogue groups have no verified active explicit reference. At Greenskins completion, the repository had 24 runtime files / 12,912 entries including metadata and a 3,347-byte description. Current totals are in the Forest update below. Installed locally on 2026-11-26 through the Yazgut batch: all 29 runtime files / 17,675 entries matched that build; the Vampire Hunter completion installation supersedes this baseline; the installed description is 3,351 UTF-8 bytes (repository file: 3,352 including its final newline). See `inspection/campaigns-through-yazgut-installation-validation.json`. See `docs/batches/GREENSKINS-CAMPAIGN-BATCH2.md`.

## Get started

Requires Windows, Python 3.10+ and a local copy of the game. Run from the project folder, replacing the example game path:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe setup_local.py --game 'C:\path\to\AOFTOTAL'
.\.venv\Scripts\python.exe build_translation.py
```

Edit Chinese text in `translation/`, then rebuild. See [setup and packaging](docs/SETUP.md) for fonts and local packages, and [testing](docs/TESTING.md) for validation.

## Project layout

| Location | Contents |
| --- | --- |
| `translation/` | Editable Chinese text and coverage declarations |
| `pilot-mod/` | Generated game resources; do not edit directly |
| `workshop-assets/` | Workshop description and preview |
| `inspection/` | Validation tools and reports |
| `docs/` | Setup, testing, work plan and glossary |
| `docs/batches/` | Translation batch history |
| `source/` | Local English references, original font download and guide; excluded from Git |
| `backups/` | Latest full rollback backup and active-work recovery snapshot; excluded from Git |
| `workshop-package/` | Disposable package generated when needed; excluded from Git |

Build and packaging scripts stay in the root folder. Use `setup_local.py` for setup and `prepare_workshop.py` when an installable package is needed. Edit `translation/`; `pilot-mod/` contains the runtime build and packaging inputs.

## Contributing

Follow the [glossary](docs/TERMINOLOGY.md), coordinate translation scope, and preserve keys, placeholders and HTML. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [AGENTS.md](AGENTS.md) before editing. Changes are recorded in [CHANGELOG.md](CHANGELOG.md); detailed notes are indexed in [docs/README.md](docs/README.md).

Automated validation passes for the current campaign batch; in-game layout review is pending. Packaging does not install or upload the mod.

Game files and fonts are not included. Third-party materials retain their owners' rights; font redistribution requires its license. No license for project contributions has been selected yet.

Nature of the Monster is complete through Forest batch 4: 2,086/2,086 entries (100%), comprising 1,266 level entries and 820 dialogue entries in 104 groups. The last 878 entries complete later story, optional branches, both endings, expansion gateways and supplemental dialogue. Full audit checks 126 XML nodes (102 content groups, 22 text-free shops, one text-free battle and one hidden world-map node), 25 choices, 44 tasks and 36 boards / 197 serialized dialogue-name strings; 37 internal fields are excluded. Shared-base text remains in shared totals. At Forest completion, the repository contained 26 runtime files / 15,002 entries including metadata and a 3,349-byte description; current totals are in the Dwarves update below. Installed locally on 2026-11-26 through the Yazgut batch: all 29 runtime files / 17,675 entries matched that build; the Vampire Hunter completion installation supersedes this baseline; the installed description is 3,351 UTF-8 bytes (repository file: 3,352 including its final newline). See `inspection/campaigns-through-yazgut-installation-validation.json`. See `docs/batches/FOREST-CAMPAIGN-BATCH4.md`. No Forest source keys remain; subsequent campaign work follows user assignment.

The Legend of Gilrock is complete through Dwarves batch 2: 1,652/1,652 entries (100%), comprising 981 level entries and 671 dialogue entries in 79 groups. The final 1,404 entries cover all remaining story, choices, endings, hidden branches and supplemental dialogue. The audit checks 142 XML nodes (116 content groups), 23 choices, 59 tasks, 37 main-story boards / 162 serialized dialogue-name strings, and shared-base dependencies including the tax choices. Thirty-eight internal fields are excluded; D07_Couch_damage and DXX_Please_review_us have no verified explicit external name reference (REP-015). At Dwarves completion, the repository contained 28 runtime files / 16,658 entries including metadata and a 3,351-byte description; current totals are in the Vampire Hunter entry below. Installed locally on 2026-11-26 through the Yazgut batch: all 29 runtime files / 17,675 entries matched that build; the Vampire Hunter completion installation supersedes this baseline; the installed description is 3,351 UTF-8 bytes (repository file: 3,352 including its final newline). See `inspection/campaigns-through-yazgut-installation-validation.json`. No source keys remain in the two Dwarves files; further work follows user assignment. See `docs/batches/DWARVES-CAMPAIGN-BATCH2.md`.

Mystery of the Iron Killer is complete through Vampire Hunter batch 9: 3,972/3,972 main-campaign entries (100%), comprising 2,197 level entries and 1,775 dialogue entries across 192 groups. The final batch adds 1,326 entries (734 level, 592 dialogue / 63 new groups), preserving the previous 2,646 entries. The full audit checks 153 main-campaign XML nodes, 62 choices, 36 tasks, 34 boards / 206 serialized dialogue-name strings, 25 image-only indices and 53 dialogue flags. Thirty internal battle summaries are excluded. The 650 current expansion entries remain separately counted and XML-verified; two legacy store stubs have 18 source-absent fields (RES-007), without changing current expansion keys. Four groups lack verified explicit references (REP-018); preserve all keys and the uppercase P in VXX_Please_review_us. All 33 timed tasks follow inclusive script deadlines. See `docs/batches/VAMPIREHUNTER-CAMPAIGN-BATCH9.md`. Repository totals: 29 runtime files / 20,614 entries including metadata; description 3,351 UTF-8 bytes. Batches 5–9 were installed on 2026-12-01 after a verified full backup. All 37 mod files match staging and all 29 runtime resources match the repository; installed description 3,350 bytes. See `inspection/vampirehunter-completion-installation-validation.json`. No main-campaign source keys remain; subsequent work follows user assignment.

The Day of the Rat starts with Ratmen batch 1: 305/3,710 main-campaign entries (8.2%), comprising 241/2,420 level entries and 64/1,290 dialogue entries across 10 groups. The batch covers the Snowcliff opening, militia encounter, Lexa's introduction, both village battles, escape and Sorodon invitation, plus the failure page. Fifteen XML nodes, six choices, four boards / 12 serialized dialogue-name strings and one image-only index were checked; four internal battle summaries are excluded. The 616 Quick/Machine expansion level entries remain separate under ratmencampaign, without duplicate keys. Normal and skipped introductions have different destinations; neither later Sorodon destination is included in this batch. Keep the fixed win/loss story exits and original R02_Lexa_turn assignment to Indulf. Repository totals: 31 runtime files / 20,923 entries including metadata; description 3,353 UTF-8 bytes. Ratmen batch 1 is not installed; local installation remains Vampire Hunter completion (29 files / 20,614 entries, installed description 3,350 bytes). Next: Sorodon city events and linked dialogue. See `docs/batches/RATMEN-CAMPAIGN-BATCH1.md`.

The Day of the Rat reaches batch 2: 998/3,710 main-campaign entries (26.9%), comprising 665/2,420 level entries and 333/1,290 dialogue entries across 34 groups. The batch adds 693 entries for Sorodon city, the sewer maze, first Ratmen encounter and alliance. Thirty-eight XML nodes (36 with content), 24 dialogue groups, 60 choices, three tasks, four boards / 15 serialized name strings and 13 existing shared-base fields were checked. The first sewer junction uses a different return variable from its random battle (REP-019); runtime behavior remains untested. Earlier translations and the 616 separately counted expansion level entries are preserved. Repository totals: 31 runtime files / 21,616 entries including metadata; description 3,354 UTF-8 bytes. Ratmen batches 1–2 are not installed. Next: water supply and restaurant missions. See `docs/batches/RATMEN-CAMPAIGN-BATCH2.md`.

Ratmen batch 3 adds 152 entries for the water-supply and restaurant missions: 100 level entries and 52 dialogue entries in eight new groups. Current coverage is 1,150/3,710 (31.0%): 765/2,420 level entries and 385/1,290 dialogue entries across 42 groups. Eight nodes, ten dialogue groups (including two existing dependencies), four tasks and two boards / five serialized dialogue-name strings were checked. All previous 998 entries are preserved. Repository totals: 31 runtime files / 21,768 entries including metadata; description 3,354 UTF-8 bytes. Ratmen batches 1–3 are not installed. Next: sewer defense and dairy raid. See `docs/batches/RATMEN-CAMPAIGN-BATCH3.md`.

Ratmen batch 4 adds 138 entries for sewer defense and dairy raid: 126 level entries and 12 dialogue entries in three new groups. Current coverage is 1,288/3,710 (34.7%): 891/2,420 level entries and 397/1,290 dialogue entries across 45 groups. Eight nodes, seven dialogue groups (including four existing dependencies), three tasks, one image index and two boards / seven serialized name strings were checked. Previous 1,150 entries remain unchanged. Repository totals: 31 runtime files / 21,906 entries including metadata; description 3,354 UTF-8 bytes. Ratmen batches 1–4 are not installed. Next: harpy nest, then burglary storyline. See `docs/batches/RATMEN-CAMPAIGN-BATCH4.md`.

Ratmen batch 5 adds 70 entries for the harpy nest: 62 level entries and eight dialogue entries in two new groups. Current coverage is 1,358/3,710 (36.6%): 953/2,420 level entries and 405/1,290 dialogue entries across 47 groups. Four nodes, six dialogue groups (four existing dependencies), two tasks and one board / two serialized names were checked. Prior 1,288 entries remain unchanged. Repository totals: 31 runtime files / 21,976 entries including metadata; description 3,354 UTF-8 bytes. Ratmen batches 1–5 are not installed. Next: burglary storyline beginning at LevelSorodonBurglary01a. See `docs/batches/RATMEN-CAMPAIGN-BATCH5.md`.

Ratmen batch 6 adds 256 entries for the burglary storyline, both Duke outcomes and the Dark Castle invitation: 216 level entries and 40 dialogue entries in eight new groups. Current coverage is 1,614/3,710 (43.5%): 1,169/2,420 level entries and 445/1,290 dialogue entries across 55 groups. Fourteen nodes (12 with source content), 12 dialogue groups, two choices, four tasks and three boards / five serialized names were checked. Prior 1,358 entries remain unchanged. Repository totals: 31 runtime files / 22,232 entries including metadata; description 3,354 UTF-8 bytes. Ratmen batches 1–6 are not installed. Next: Dark Castle arrival at LevelDarkCastle01a. See `docs/batches/RATMEN-CAMPAIGN-BATCH6.md`.

Ratmen batch 7 adds 254 entries for Dark Castle arrival, cooperation negotiations, hub interactions and the three capture commissions: 250 level entries and four dialogue entries in two new groups. Current coverage is 1,868/3,710 (50.4%): 1,419/2,420 level entries and 449/1,290 dialogue entries across 57 groups. Eighteen nodes (16 with source content), two dialogue XML files, 24 choices, three selection callbacks and two image-only indices were checked. Prior 1,614 entries remain unchanged. Seven separate mission destinations are checked as links but remain outside this batch. Repository totals: 31 runtime files / 22,486 entries including metadata; description 3,354 UTF-8 bytes. Ratmen batches 1–7 are not installed. Next: forest thinning and clothes trader missions. See `docs/batches/RATMEN-CAMPAIGN-BATCH7.md`.

Ratmen batch 8 adds 137 entries for the forest thinning and clothes trader missions: 87 level entries and 50 dialogue entries in seven new groups. Current coverage is 2,005/3,710 (54.0%): 1,506/2,420 level entries and 499/1,290 dialogue entries across 64 groups. Eight nodes, eight dialogue groups (one existing dependency), four tasks and two boards / four serialized names were checked. Prior 1,868 entries remain unchanged. Repository totals: 31 runtime files / 22,623 entries including metadata; description 3,354 UTF-8 bytes. Ratmen batches 1–8 are not installed. Next: King's ransom mission. See `docs/batches/RATMEN-CAMPAIGN-BATCH8.md`.

Ratmen batch 9 adds 110 entries for the King's ransom mission and related dialogue: 72 level entries and 38 dialogue entries in six new groups. Current coverage is 2,115/3,710 (57.0%): 1,578/2,420 level entries and 537/1,290 dialogue entries across 70 groups. Seven nodes, nine dialogue groups (three existing dependencies), four tasks and two boards / seven serialized names were checked. Prior 2,005 entries remain unchanged. Repository totals: 31 runtime files / 22,733 entries including metadata; description 3,354 UTF-8 bytes. Ratmen batches 1–9 are not installed. Next: Dwarven fortress poisoning mission. See `docs/batches/RATMEN-CAMPAIGN-BATCH9.md`.

Ratmen batch 10 completes the remaining 1,595 entries: 842 level entries and 753 dialogue entries in 85 new groups. Coverage is now 3,710/3,710 (100%), comprising 2,420 level entries and 1,290 dialogue entries in 155 groups; the prior 2,115 entries remain unchanged. The complete audit checks 177 main XML nodes, 103 choices, 49 tasks, 33 boards / 97 serialized dialogue names, 28 image-only indices and one dialogue flag. Quick/Machine's 616 level entries remain separate. Eight groups have no verified explicit reference (REP-020); an omitted Magic Crystal in the Elven Tower reward label is restored in Chinese (TXT-022). Repository totals: 31 runtime files / 24,328 entries including metadata; description 3,353 UTF-8 bytes. Ratmen batches 1–10 were installed on 2026-12-01; all 39 files match verified staging and all 31 runtime resources match the repository. See `inspection/ratmen-completion-installation-validation.json`. No main Ratmen source entries remain; subsequent work follows user assignment. See `docs/batches/RATMEN-CAMPAIGN-BATCH10.md`.

Open campaigns batch 1 completes all sixteen sets of introduction, hero-selection and defeat text: 267/267 level entries plus four unique OXX review-dialogue entries, emitted once despite six identical source copies. Sandworm's 12 entries are derived from its current XML; engine key functions confirm all 12 keys. The audit checks 46 nodes and 52 choices and excludes 14 hidden technical labels. Duplicate-source and XML wording differences are recorded under RES-008; RES-001 now has a reproducible translation resource, with in-game discovery still untested. Repository totals: 48 runtime files / 24,633 entries including metadata; description 3,501 UTF-8 bytes. All previous translation/runtime properties remain unchanged. This batch was installed on 2026-12-01 after a verified full backup; 56 files match staging and 48 runtime resources match the repository. It has not been published. See `inspection/open-campaigns-installation-validation.json`. See `docs/batches/OPEN-CAMPAIGNS-BATCH1.md`.
