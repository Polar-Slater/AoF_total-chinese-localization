# Validation and game testing

Run commands from the project root after building translations. Prepare the font first; see [setup](SETUP.md).

## Minigame script batch 1 (2026-12-01; installed locally)

34 dynamic labels are built separately from original resource coverage. Generate an ignored fixture and run the game engine probe:

```powershell
python inspection/check_minigames.py --game 'C:\path\to\AOFTOTAL' --fixture backups/minigames-check/script-fixtures.xml
& 'C:\path\to\AOFTOTAL\jre\windows64\bin\java.exe' '-Djava.awt.headless=true' -cp 'C:\path\to\AOFTOTAL\aof.jar' inspection/CheckMinigameScripts.java pilot-mod backups/minigames-check/script-fixtures.xml
```

The audit checks current source hashes, unchanged original gameplay commands/conditions and helper initialization. The Java probe covers 2,709 cases in Chinese, English and fallback from an untranslated locale, including all 2,401 four-card hands. It follows CampaignTransferableData's script/literal distinction and SetVariableCommand's underscore conversion. Labels are loaded into in-memory caches with the engine's prefix function; this does not test Workshop discovery or resource precedence. No player configuration or saves are read or modified.

Run CheckPilot with the shared English references and `translation/minigames-en.properties`; its only permitted English runtime supplement is the separately namespaced minigame fallback file. All other runtime files still require locale zh. Latest check: 50 properties / 24,705 entries; four font styles and inventory fixtures pass. See [batch notes](batches/MINIGAME-SCRIPTS-BATCH1.md). This batch is installed after the same checks passed against staging. All 61 installed files match staging; 55 existing files are preserved. See `../inspection/minigames-installation-validation.json`. In-game layout, other-mod conflicts and mid-minigame save/resume remain untested.

## Synchronized baseline before expansion dialogue (2026-11-21)

Local main was fast-forwarded to the merged GitHub baseline containing shared batch 31 and Undead batch 5. All five repository runtime properties files match the installed mod byte-for-byte: main content 4,215, shared events 2,144, shared conversations 1,019 and Undead campaign content 251/732 (34.3%). Rebuilding preserved every runtime file and corrected the combined report from 7,598 to 7,643 entries. Java decoding, 481 campaign fallback entries, all four font styles and the inventory fixture (497/500 pixels) passed. Main/shared fallback is zero.

The user's simplified Workshop description was saved to the repository and installed config after a complete mod backup. Its trimmed UTF-8 length is 2,730 bytes; BBCode and all bilingual campaign names were verified. Installed description text matches the trimmed repository source. Only the description changed in the installed mod; hashes verify preservation of every other file and the remaining config metadata. See `inspection/description-sync-validation.json`. No Steam upload or in-game retest was performed. Historical batch and installation reports below retain the counts recorded at their original milestones.

Current Victor level references are selected by `setup_local.py` into `source/aof4-zombiefranky-dlc/current/zombiefrankydlc-en.properties`. Re-run setup with the local game path if this ignored reference is missing. The selected 114 entries exactly match both the current campaign properties and expansion XML; the bundled 99-entry expansion file is retained separately for comparison.

Current Storm Mountain references are selected into `source/aof4-newseapeople-dlc/current/newseapeopledlc-en.properties`. These 536 entries use canonical campaign paragraph formatting and are checked against the expansion XML. Nine internal XML fields absent from canonical properties are excluded explicitly, not counted as untranslated player-facing entries.

The Quick and The Dead reference is selected into `source/aof5-quickfemaleassassin-dlc/current/quickfemaleassassindlc-en.properties`: 293 current Ratmen campaign entries checked against expansion XML, with six internal fields explicitly excluded. Re-run setup if this ignored reference is missing.

War Machine uses `source/aof5-machinewar-dlc/current/machinewardlc-en.properties`, selected by setup from 323 current Ratmen campaign entries and checked against XML. Five internal fields absent from canonical properties are explicitly excluded.

## Completed expansion installation (2026-11-21)

At the user's request, all completed resources for eight expansions were installed: 12 new runtime properties files containing 2,377 content entries (2,401 including metadata). The installed mod now has 17 properties files and 10,044 runtime entries, matching the repository byte-for-byte. Main, shared and Undead runtime files were preserved without changes.

A fresh full backup of the entire installed folder was hash-verified. Staging began from that current backup, preserving the user's existing config rather than an older synchronization snapshot. Only the description text in config.xml was replaced; all other config bytes, owner, fonts, licenses and selected preview were preserved. The 3,161-byte UTF-8 description matches the trimmed repository description. All installed file hashes match staging.

Before installation, the staged package passed Java decoding, four font styles, all supplied fallback references (481 Undead entries; zero expansion fallback), and the inventory fixture at 497/500 pixels with the 590×467 panel. The identical installed hashes establish that these are the checked files, not a new in-game test. See `inspection/expansions-installation-validation.json`. No Steam upload or GitHub push was performed. Historical batch records below intentionally retain their earlier installation status.

## Automated checks

```powershell
.\.venv\Scripts\python.exe build_translation.py
& 'C:\path\to\AOFTOTAL\jre\windows64\bin\java.exe' '-Djava.awt.headless=true' inspection/CheckPilot.java pilot-mod source/aof/messages-en.properties source/aof-data/shared-en.properties source/aof-data/shared-conversations-en.properties source/aof-undead/undeadcampaign-en.properties source/aof-undead/undeadcampaign-conversations-en.properties source/aof-alchemist-dlc/alchemistdlc-conversations-en.properties source/aof-pirates-dlc/piratesdlc-conversations-en.properties source/aof3-elementalist-dlc/elementalistdlc-conversations-en.properties source/aof3-werewolf-dlc/werewolfdlc-conversations-en.properties source/aof4-zombiefranky-dlc/zombiefrankydlc-conversations-en.properties source/aof4-zombiefranky-dlc/current/zombiefrankydlc-en.properties source/aof4-newseapeople-dlc/newseapeopledlc-conversations-en.properties source/aof4-newseapeople-dlc/current/newseapeopledlc-en.properties source/aof5-quickfemaleassassin-dlc/quickfemaleassassindlc-conversations-en.properties source/aof5-quickfemaleassassin-dlc/current/quickfemaleassassindlc-en.properties source/aof5-machinewar-dlc/machinewardlc-conversations-en.properties source/aof5-machinewar-dlc/current/machinewardlc-en.properties
& 'C:\path\to\AOFTOTAL\jre\windows64\bin\java.exe' '-Djava.awt.headless=true' inspection/CheckInventoryLayout.java pilot-mod
.\.venv\Scripts\python.exe inspection/check_shared_events.py --game 'C:\path\to\AOFTOTAL'
.\.venv\Scripts\python.exe inspection/check_expansion_dialogues.py --game 'C:\path\to\AOFTOTAL'
git diff --check
```

Use `workshop-package` instead of `pilot-mod` to check a staged package. The Java check verifies properties decoding and font coverage for translated text, supplied English fallback resources and engine symbols in four font styles.

## In-game review

After local installation, launch through Steam and select **Options → Screen → Language → Chinese (Simplified) - Test**. Check story pages, dialogue, choices and long tooltips for missing glyphs, clipping and awkward wording.

The version through shared batch 5 had a successful smoke test. Shared batches 6–31, Undead batches 1–5, The Quest for Immortality dialogue batches 1–3, Pirates! dialogue batches 1–2 and The Elementalist / The Blood and Moon dialogue batch 1, plus The Victor's Experiment, The Storm Mountain, The Quick and The Dead and War Machine batch 1, have automated validation but await in-game review. Translation may continue while game testing is deferred. The repository and installed mod now both contain 10,044 runtime entries. The 12 expansion files and latest description were installed on 2026-11-21; the existing 251 Undead campaign and 3,163 shared content entries are unchanged. See the current expansion installation record below. Installation and batch records below describe historical states unless explicitly marked current.

The shared collaborator recorded the following installation before this merge: at the user’s request, shared batches through 17 and the latest description are now synced to the local Workshop folder. This sync changed the two shared properties files and `config.xml`; a full mod backup and SHA-256 checks verified installation and preservation of every other file, including main messages, the existing 45-key Undead opening batch, fonts and preview. The installed package contains 6,472 runtime entries and 2,198 shared content keys. The description stored in XML is 4,911 UTF-8 bytes after newline normalization and trimming, and matched that revision of the description source under the same normalization. The merged development resources contain newer campaign text; this merge does not update the installed package. No Steam upload or new game test was performed. Earlier batch notes and validation reports retain their historical pre-installation state.

## Earlier local installation: Undead batches 2–4

The subsequent authorized sync installed Undead batches 2–4 alongside shared batches through 17. It updated only the two campaign properties files and the description in config.xml. The installed mod now contains 6,633 runtime entries, including 206 campaign and 2,198 shared content entries. The description is 4,970 UTF-8 bytes after normalization and trimming. A full backup and SHA-256 comparisons verified the changed files against staging and preserved all other installed files. The staged Java check passed for all runtime entries, 1,491 English fallback entries and four font styles. No Steam upload or new in-game test was performed.

The description was subsequently shortened to remove spoilers (3,247 UTF-8 bytes). The supplied Google Fonts static Noto Sans SC Regular font and its OFL license/notice were installed after another full backup; the unused SimHei font was removed. Hash checks verified preservation of all unrelated installed files, and the Java/font checks above passed against the installed folder itself. These local updates have not been uploaded to Steam or reviewed in game.

## Inventory layout fix

The reported narrow inventory columns were reproduced in a headless Swing layout fixture: the original font requires 502 pixels in a 500-pixel container. A button-only font with compact line metrics needs 497 pixels and retains the 590×467 item panel. `CheckInventoryLayout.java` accepts an optional original font path to reproduce the failing case as well. This check supplements glyph coverage; it does not replace in-game review.

The fix was installed locally after a full backup and hash verification, changing only the button-font property, adding `aof-han-ui.ttf`, and updating the font notice. All existing translations, the body font, metadata and other mod files were preserved, including campaign files newer than the current checkout. Restart and inspect the inventory; that in-game confirmation remains pending. See [details](batches/INVENTORY-LAYOUT-FIX.md).

## Known issues

- The original Shaman's Hut `on-select-42` menu targets hero 107, while its unequip command targets hero 17. Translation preserves the source placeholders; the script mismatch is recorded in shared batch 16 and remains unfixed.
- Large numbers still follow the engine's English-style grouping and spacing.
- Cups/cards/roulette script labels now have installed localization overrides from minigame batch 1; not tested in game. Other script-generated text still needs auditing.
- Some shared locations call campaign dialogue that is not translated yet.
- The earlier `UXX_Please_review_us` loading warning remains undiagnosed.

Automated checks do not prove that every screen fits or every branch works in game. Record what was actually tested in the relevant [batch note](README.md).

## Shared batch 18 validation (2026-11-17)

The local build now contains 2,222 shared content entries and 6,657 runtime entries in total. The batch adds 24 keys for the Jungle Pyramid and Mages Bazaar; all existing editable translations and runtime key values are preserved, and main/campaign runtime files are byte-identical to the pre-batch backup. XML checks cover 304 conversation groups and 94 follow-up levels, with 30 separate campaign conversation references outside shared scope. Java decoding and all four font styles passed, including 1,467 English fallback entries. See [batch 18](batches/SHARED-EVENTS-BATCH18.md) and `inspection/shared-batch18-validation.json`. This batch and its updated description have not been installed or uploaded. In-game event review remains deferred.

## Shared batch 19 validation (2026-11-17)

The local build contains 2,253 shared content entries and 6,688 runtime entries. The batch adds 31 keys for the circus dancer and shared Sandworm encounter, leaving 17 shared conversation keys untranslated. XML checks cover 306 conversation groups and 99 follow-up levels; the external campaign reference count remains 30. Java decoding and four font styles passed, including 1,436 English fallback entries. Existing editable translations and runtime values are preserved; main and campaign runtime files are byte-identical to the pre-batch backup. See [batch 19](batches/SHARED-EVENTS-BATCH19.md) and `inspection/shared-batch19-validation.json`. Batches 18–19 and their description updates have not been installed or uploaded. The shared Sandworm encounter does not resolve the separate open-campaign resource gap recorded in `GAME-BUGS.md`.

## Shared batch 20 validation (2026-11-17)

The local build contains 2,287 shared content entries and 6,722 runtime entries. World Knot adds 34 keys across three conversation groups and four text-bearing levels, with three textless shops included in dependency checks. XML validation covers 309 conversation groups and 106 follow-up levels; 30 external campaign conversation references remain separately tracked. Java decoding and four font styles passed, including 1,402 English fallback entries. All old editable translations and runtime values are preserved; main/campaign runtime files remain byte-identical to the pre-batch backup. See [batch 20](batches/SHARED-EVENTS-BATCH20.md) and `inspection/shared-batch20-validation.json`. Batches 18–20 have not been installed; game review remains deferred.

## Shared conversation completion, batch 21 (2026-11-17)

All 1,019 shared conversation content keys are now translated; the build requires exact source-key coverage for this file. The final 9 dialogue entries and 14 associated choice entries bring shared content to 2,310/3,163, leaving 853 shared event keys untranslated. XML validation covers 317 conversation groups, 281 conversation-linked choices and 116 follow-up levels. Java decoded 6,745 runtime entries and checked four font styles, including 1,379 remaining English fallback entries across the supplied resources; shared conversation fallback is zero. Existing translations and main/campaign runtime files are preserved. See [batch 21](batches/SHARED-EVENTS-BATCH21.md) and `inspection/shared-batch21-validation.json`. This milestone excludes separate campaign dialogue, script-generated English and in-game visual verification. Batches 18–21 have not been installed or uploaded.

## Installed shared batches 18–21 (2026-11-17)

The authorized local sync installed 112 new shared entries and the updated shared progress/date in the description. Installed shared content is now 2,310, with all 1,019 shared conversation entries translated. The installed campaign remains at 251 content entries and its description retains 251/732; these newer translations were preserved rather than replaced by the repository’s 206-entry baseline. Main messages, fonts, preview and non-description metadata are unchanged. A complete backup and SHA-256 verification passed. The staged package decoded 6,790 runtime entries and covered 1,334 English fallback entries in all four font styles; the inventory layout fixture passed. Installed files match staging. See `inspection/shared21-installation-validation.json`. No Steam upload or in-game retest was performed. Earlier batch reports retain their pre-installation status.

## Shared batch 22 validation (2026-11-17)

The local build contains 2,353 shared content entries and 6,788 runtime entries. The Barbarian King tomb and Fountain of Happiness add 43 shared event keys across seven levels. Shared conversations remain fully translated; 810 shared event keys remain. XML checks cover 317 conversation groups and 123 follow-up levels. External campaign dialogue references increase to 31 with `DXX_FountainOfHappiness_rebuild`, which is outside this batch. Java decoding and all four font styles passed, including 1,336 fallback entries. Earlier editable translations are unchanged; main, shared-conversation and campaign runtime files are byte-identical to the pre-batch backup. See [batch 22](batches/SHARED-EVENTS-BATCH22.md) and `inspection/shared-batch22-validation.json`. The installed mod remains through shared batch 21; this batch has not been installed or uploaded.

## Shared batch 23 validation (2026-11-17)

The local build contains 2,375 shared content entries and 6,810 runtime entries. Training Dummy revenge and Shadow Realm add 22 shared event keys; 788 event keys remain. XML checks cover 317 conversation groups and 128 follow-up levels. External campaign conversation references increase to 33 with the Dwarven and Forest Shadow Realm entry dialogues. Java decoding and four font styles passed, including 1,314 English fallback entries; shared conversation fallback remains zero. Existing editable translations and runtime values are preserved, and main/shared-conversation/campaign runtime files are byte-identical to the pre-batch backup. See [batch 23](batches/SHARED-EVENTS-BATCH23.md) and `inspection/shared-batch23-validation.json`. Batches 22–23 have not been installed; no new in-game review or upload.

## Shared batch 24 validation (2026-11-17)

The local build contains 2,482 shared content entries and 6,917 runtime entries. The Necromancer guild and secluded monastery add 107 event keys across nine text-bearing levels and two textless shop dependencies. XML checks cover 139 follow-up levels; external campaign references remain 33. Java decoding and four font styles passed, including 1,207 English fallback entries. Existing editable translations and runtime values are preserved; main/shared-conversation/campaign runtime files remain byte-identical. See [batch 24](batches/SHARED-EVENTS-BATCH24.md), `inspection/shared-batch24-validation.json`, and `GAME-BUGS.md` TXT-004 for the prayer/shop narrative mismatch. Batches 22–24 have not been installed; game review remains deferred.

## Shared batch 25 validation (2026-11-17)

The local build contains 2,549 shared content entries and 6,984 runtime entries. Elementalist shared levels and the Artificer's Shop add 67 keys across 17 text-bearing levels and four textless shop dependencies. XML checks cover 160 follow-up levels and report 36 external campaign/expansion conversation references; three EXX groups remain outside this batch. Java decoding and four font styles passed, including 1,140 English fallback entries. Existing editable translations and runtime values are preserved; main/shared-conversation/campaign runtime files remain byte-identical. The inventory fixture still fits at 497/500 pixels. See [batch 25](batches/SHARED-EVENTS-BATCH25.md) and `inspection/shared-batch25-validation.json` for the duplicate-source comparison and branch/reward checks. Batches 22–25 have not been installed; game review remains deferred.

## Shared batch 26 validation (2026-11-17)

The local build contains 2,603 shared content entries and 7,038 runtime entries. The Blood and Moon opening and Wolf in Distress stages, including their defeat page, add 54 keys across eight text-bearing levels and one shop dependency. XML checks cover 169 follow-up levels and report 39 external campaign/expansion conversation references; three newly encountered W groups remain outside this batch. Java decoding and four font styles passed, including 1,086 English fallback entries. Existing editable translations and runtime values are preserved; main/shared-conversation/campaign runtime files remain byte-identical. The inventory fixture fits at 497/500 pixels. See [batch 26](batches/SHARED-EVENTS-BATCH26.md) and `inspection/shared-batch26-validation.json` for source comparisons, party restoration, rewards and defeat routes. LevelWerewolf08 is the next untranslated world-map stage. Batches 22–26 have not been installed; game review remains deferred.

## Shared batch 27 validation (2026-11-17)

The local build contains 2,704 shared content entries and 7,139 runtime entries. Bloody Letter and Kidnappers Trail add 101 keys across nine text-bearing levels and two shop dependencies, including both campaign-specific battle variants. XML checks cover 180 follow-up levels and report 43 external campaign/expansion conversation references; four newly encountered WXX groups remain outside this batch. Java decoding and four font styles passed, including 985 English fallback entries. Existing editable translations and runtime values are preserved; main/shared-conversation/campaign runtime files remain byte-identical. The inventory fixture fits at 497/500 pixels. See [batch 27](batches/SHARED-EVENTS-BATCH27.md) and `inspection/shared-batch27-validation.json` for source comparisons, rewards, party restoration and the shared Naga victory/defeat story route. LevelWerewolf18 is the next untranslated world-map stage. Batches 22–27 have not been installed; game review remains deferred.

## Shared batch 28 validation (2026-11-17)

The local build contains 2,800 shared content entries and 7,235 runtime entries. The final Werewolf battle variants, aftermath and recruitment choices add 96 keys across five text-bearing levels and one shop dependency. All 251 LevelWerewolf keys in shared-en.properties are covered; seven separately stored expansion conversation groups remain untranslated. XML checks cover 186 follow-up levels and still report 43 external campaign/expansion conversation references. Java decoding and four font styles passed, including 889 English fallback entries. Existing editable translations and runtime values are preserved; main/shared-conversation/campaign runtime files remain byte-identical. The inventory fixture fits at 497/500 pixels. See [batch 28](batches/SHARED-EVENTS-BATCH28.md) and `inspection/shared-batch28-validation.json` for source comparisons, rewards and recruitment routes. Batches 22–28 have not been installed; game review remains deferred.

## Shared batch 29 validation (2026-11-17)

The local build contains 2,981 shared content entries and 7,416 runtime entries. All 181 LevelAlchemist keys in shared-en.properties are now translated, including the well, mine, sea portal, rescue/sacrifice endings and defeat page. XML checks cover 211 follow-up levels and report 57 external campaign/expansion conversation references; 14 AXX groups remain untranslated. The external ritual conversation's two trigger references were checked directly against the translated hidden-level buttons. Java decoding and four font styles passed, including 708 English fallback entries. Existing editable translations and runtime values are preserved; main/shared-conversation/campaign runtime files remain byte-identical. The inventory fixture fits at 497/500 pixels. See [batch 29](batches/SHARED-EVENTS-BATCH29.md) and `inspection/shared-batch29-validation.json` for source-version differences, coin/item consumption, mine progress, seal conditions and ending outcomes. Batches 22–29 have not been installed; game review remains deferred.

## Shared batch 30 validation (2026-11-17)

The local build contains 3,159 shared content entries and 7,594 runtime entries. All 178 LevelPirates keys in shared-en.properties are translated, including the tavern, capture/escape, treasure hunt, night raid and Executioner side quest. XML checks cover 235 follow-up levels and report 71 external campaign/expansion conversation references; 14 PXX groups remain untranslated. The external Executioner conversation's two trigger references were checked directly against the translated hidden-level buttons. Java decoding and four font styles passed, including 530 English fallback entries; four shared location labels remain. Existing editable translations and runtime values are preserved; main/shared-conversation/campaign runtime files remain byte-identical. The inventory fixture fits at 497/500 pixels. See [batch 30](batches/SHARED-EVENTS-BATCH30.md), `inspection/shared-batch30-validation.json`, and `GAME-BUGS.md` BUG-003 for the confirmed static mismatch between the night raid's Divers objective and Elementals condition. Reward behavior has not been reproduced in game. Batches 22–30 have not been installed; game review remains deferred.

## Shared batch 31 validation (2026-11-17)

The final four location labels bring shared events to 2,144/2,144 and shared conversations to 1,019/1,019: 3,163 content entries across the two fully covered files. The build now requires complete source key sets for both shared resources. Java decoded 7,598 runtime entries; main and both shared files have zero English fallback, while the supplied campaign references still have 526 fallback entries. Existing editable translations and runtime values are preserved; main/shared-conversation/campaign runtime files remain byte-identical. XML checks cover 239 follow-up levels and report 73 external campaign/expansion conversation references, including the two newly checked Smugglers Den introductions. Four font styles and the inventory fixture passed (497/500 pixels). See [batch 31](batches/SHARED-EVENTS-BATCH31.md) and `inspection/shared-batch31-validation.json`. Complete shared resource coverage does not establish complete game localization or in-game layout correctness. Batches 22–31 have not been installed; game review remains deferred.

## Installed shared content through batch 31 (2026-11-17)

The authorized sync installed 936 shared event entries and updated the local description. Before installation, actual shared coverage was 2,227 entries (1,208 events and 1,019 conversations), 83 fewer than the existing description reported. Only the shared event file differed from the previous installation manifest; the cause is unknown. Coverage is now 3,163/3,163. All existing shared values and the newer 251 campaign entries are preserved; the installed campaign description still reports 251/732. Only the shared event resource and description changed. The complete backup and installed directory match their SHA-256 inventories; fonts, licenses, preview and non-description metadata remain unchanged. Staging and installed-package Java checks decoded 7,643 entries, with zero main/shared fallback and 481 campaign fallback entries. All four font styles and the inventory fixture passed (497/500 pixels). The installed description is 3,396 UTF-8 bytes. See `inspection/shared31-installation-validation.json`. Earlier batch reports describe their pre-installation state. No Steam upload, Git push or in-game retest was performed.

## The Quest for Immortality dialogue batch 1 (2026-11-21)

All 14 declared AXX groups are translated: 175/275 content entries in the independent conversation file. XML validation preserves five image-only indices and verifies both ritual choices against their translated shared outcomes. The remaining 100 entries comprise nine battle-reaction groups (34 keys) and seven return-to-game groups (66 keys). The build and shared XML checks pass. Java decoded 7,820 runtime entries, checked all four font styles and 581 fallback entries; the inventory fixture passed at 497/500 pixels. Earlier editable translations and all five existing runtime properties files are byte-identical to the pre-batch snapshot. See `batches/ALCHEMIST-DIALOGUE-BATCH1.md` and `inspection/alchemist-dialogue-batch1-validation.json`. No installation, push, Steam upload or in-game test was performed for this batch.

## The Quest for Immortality dialogue batch 2 (2026-11-21)

Nine battle-reaction groups add 34 content entries, bringing the independent file to 209/275 (76.0%). Seven return-to-game groups (66 entries) remain untranslated. XML checks cover all 23 translated groups; five compressed battle boards contain the nine declared serialized dialogue names. This static reference check does not establish runtime trigger behavior. Java decoded 7,854 entries and checked all four font styles and 547 fallback entries. The inventory fixture passed at 497/500 pixels. All prior expansion values, 73 other editable properties files and five other runtime properties files are preserved. The repository description updates only this file's progress; the installed mod is unchanged. See `batches/ALCHEMIST-DIALOGUE-BATCH2.md` and `inspection/alchemist-dialogue-batch2-validation.json`. No installation, push, upload or in-game test was performed.

## The Quest for Immortality dialogue batch 3 (2026-11-21)

Seven return-to-game groups add 66 entries, completing the file at 275/275 (30 groups). Six greetings (58 entries) match XML in aof.jar; the AOFFREE group's eight entries have no matching XML found in the installed archives, so only their English properties text is verified. The aggregate report explicitly distinguishes 29 XML-checked groups (267 entries) from this source-only group. Build checks require complete source keys. Java decoded 7,920 runtime entries, with zero expansion fallback and 481 remaining campaign fallback entries; all four font styles and the inventory fixture (497/500 pixels) passed. Prior 209 expansion values, 73 other source files and five other runtime files are preserved. See `batches/ALCHEMIST-DIALOGUE-BATCH3.md` and `inspection/alchemist-dialogue-batch3-validation.json`. The mod remains unmodified; no installation, push, upload or in-game test was performed.

## Pirates! dialogue batch 1 (2026-11-21)

All 14 PXX story groups add 229 entries (229/239, 95.8%). Four battle-reaction groups with 10 entries remain. XML checks verify 14 dialogue definitions, 14 campaign calls and both Executioner choices; the reviewed command lists distinguish ending the interaction from setting quest state and entering battle. Java decoded 8,151 entries; four font styles, 491 fallback entries (481 Undead and 10 Pirates!) and the inventory fixture (497/500 pixels) passed. All 74 previous editable properties files and six runtime files remain byte-identical. The description reports file coverage only. See `batches/PIRATES-DIALOGUE-BATCH1.md` and `inspection/pirates-dialogue-batch1-validation.json`. No installation, push, upload or in-game test was performed.

## Pirates! dialogue batch 2 (2026-11-21)

Four battle-reaction groups add 10 entries, completing piratesdlc-conversations at 239/239 (18 groups). All XML fields and exact serialized dialogue names in four battle boards pass validation; no runtime trigger behavior is claimed. Java decoded 8,161 entries, with zero Pirates! fallback and 481 remaining Undead fallback entries across the supplied references. Four font styles and the inventory fixture (497/500 pixels) passed. All prior 229 Pirates! values, 74 other editable properties files and six other runtime files are preserved. The description updates only the file coverage. See `batches/PIRATES-DIALOGUE-BATCH2.md` and `inspection/pirates-dialogue-batch2-validation.json`. No installation, push, upload or in-game test was performed.

## The Elementalist dialogue batch 1 (2026-11-21)

All five independent groups add 18 content entries, completing the file at 18/18. XML checks verify all five groups, five campaign calls across the three EXX groups, and two exact serialized dialogue names in one battle board. Riddle success/failure paths were checked against the original level XML and existing shared translations. Java decoded 8,181 runtime entries with zero Elementalist fallback; the 481 fallback entries in supplied references belong to the Undead campaign. Four font styles and the inventory fixture (497/500 pixels) passed. All 75 prior editable properties files and seven runtime files remain byte-identical. See `batches/ELEMENTALIST-DIALOGUE-BATCH1.md` and `inspection/elementalist-dialogue-batch1-validation.json`. No installation, push, upload or in-game test was performed.

## The Blood and Moon dialogue batch 1 (2026-11-21)

All 21 independent groups add 130 content entries (130/130): seven campaign-linked groups with 76 entries and 14 battle-reaction groups with 54. XML validation covers all fields, seven campaign calls and 14 exact serialized dialogue names in five battle boards. No runtime trigger behavior is claimed. Java decoded 8,313 entries, with zero werewolfdlc-conversations fallback and 481 Undead fallback entries across supplied references. Four font styles and the inventory fixture (497/500 pixels) passed. All 76 prior editable properties files and eight runtime files remain byte-identical. See `batches/WEREWOLF-DIALOGUE-BATCH1.md` and `inspection/werewolf-dialogue-batch1-validation.json`. No installation, push, upload or in-game test was performed.

## The Victor's Experiment batch 1 (2026-11-21)

Translated 238/238 conversation entries (27 groups) and 114/114 current level entries. All 14 levels' text fields match current XML; 34 dialogue calls, 25 conversation choice references and one battle-board name reference pass validation. Current levels come from the matching Vampire Hunter campaign resource, with 45 added keys, 30 retired keys and one changed task label compared with the old expansion properties. The puzzle alphabet/automatic space, five distinct material requirements/removals, recruitment and current turn-five Wand of Thunder task were reviewed without changing scripts. Java decoded 8,669 entries with zero fallback in both new resources; 481 Undead fallback entries remain across supplied references. Four font styles and the inventory fixture (497/500 pixels) passed. All 77 earlier editable properties files and nine runtime files remain byte-identical. See `batches/VICTOR-EXPANSION-BATCH1.md` and `inspection/victor-expansion-batch1-validation.json`. No installation, push, upload or in-game test was performed.

## Storm Mountain expansion batch 1 validation (2026-11-21)

Added 654 content entries: 536 current level entries and 118 independent dialogue entries in 21 groups. Canonical campaign text and XML agree after preserving canonical paragraph formatting and explicitly excluding nine internal fields. All dialogue XML, three campaign calls, 17 serialized board names, two level choices and ten battle tasks were checked. N06_Angela_damage has no verified trigger reference; four VXX campaign reaction groups remain outside this batch. Prior 79 editable and 11 runtime properties files are byte-identical to the pre-batch snapshot. Java checked 9,327 runtime entries, 481 remaining Undead fallback entries, four font styles and the 497/500-pixel inventory fixture. The installed mod is unchanged. See [batch notes](batches/STORM-EXPANSION-BATCH1.md) and `inspection/storm-expansion-batch1-validation.json`. No installation, push, upload or game test was performed.

## The Quick and The Dead expansion batch 1 validation (2026-11-21)

Added 334 content entries: 293 current level entries and 41 dialogue entries across four groups. Current canonical text matches XML after six explicit internal-field exclusions. All four dialogue XML files, five calls, four choices, two dialogue trigger references and ten battle tasks were checked. The rose dialogue's trigger remains unverified. The sapphire label follows three scripted items, while original English says two; no game script changed. Previous 81 editable and 13 runtime properties files are byte-identical. Java checked 9,665 runtime entries, 481 remaining Undead fallback entries, four font styles and the 497/500-pixel inventory fixture. This task did not write the installed mod. Its five runtime files still match the earlier sync; config.xml differs from that historical snapshot and has been preserved. See [batch notes](batches/QUICK-EXPANSION-BATCH1.md) and `inspection/quick-expansion-batch1-validation.json`. No installation, push, upload or game test was performed.

## War Machine expansion batch 1 validation (2026-11-21)

Added 375 content entries: 323 current level entries and 52 independent dialogue entries in six groups. Canonical campaign text matches XML after five explicit internal-field exclusions. All six dialogue XML files and calls, four choices, material conditions and twelve battle tasks were checked. The antidote label follows two scripted items instead of the original three; tool-route completion is absent from the material hand-in condition and remains a runtime investigation item. Previous 83 editable and 15 runtime properties files are byte-identical. Java checked 10,044 runtime entries, 481 remaining Undead fallback entries, four font styles and the 497/500-pixel inventory fixture. The installed folder matches the start-of-batch snapshot, including its existing config. See [batch notes](batches/MACHINE-EXPANSION-BATCH1.md) and `inspection/machine-expansion-batch1-validation.json`. No installation, push, upload or game test was performed.

## Campaign table description update (2026-11-21)

At the user’s request, open campaigns and expansion progress now use two-column BBCode tables, matching the existing story-campaign table. All bilingual names and progress values are preserved. The 3,773-byte UTF-8 description was saved to the repository and installed locally after a fresh full backup. BBCode and table structure passed checks; the installed description matches the repository. All other installed files and config bytes outside the description are unchanged. No Steam upload or rendered Workshop review was performed. This supersedes the earlier 3,161-byte description size, not the translation coverage. See `inspection/description-tables-validation.json`.

## Storm Mountain campaign reaction dependencies (2026-11-26)

Four complete groups add 18 content entries to the main-campaign dialogue file (18/1,775). Run `python inspection/check_campaign_dependencies.py --game <game-directory>` to verify the original English archive, four dialogue XML files and 32 battle initialization commands across eight levels. Add `source/aof4-vampirehunter/vampirehuntercampaign-conversations-en.properties` to the CheckPilot reference arguments for this resource.

The build contains 18 runtime files and 10,064 entries. Java checks passed for all four font styles and engine symbols; the newly supplied main-campaign dialogue reference contributes 1,757 untranslated fallback entries, alongside the existing 481 Undead fallback entries. The higher fallback total reflects broader checking, not lost translations. Inventory fixtures remain 497/500 pixels with a 590×467 panel. All 85 previous editable properties files and 17 runtime files are byte-identical to the pre-batch snapshot. Existing expansion XML checks also pass.

The repository description reflects the new dialogue coverage; the installed mod and its description remain at the previous batch. See `batches/STORM-CAMPAIGN-REACTIONS-BATCH1.md` and `inspection/storm-campaign-reactions-batch1-validation.json`. No installation, commit, push, Steam upload or in-game test was performed for this batch.

## Campaign reaction installation (2026-11-26, historical)

At the user's request, the four-group, 18-entry campaign reaction file and the revised table description were installed after a fresh full-folder backup. The installed mod now has 18 runtime files and 10,064 entries including metadata, all byte-identical to the repository build. The previous 17 runtime files, fonts, licenses, selected preview and every config byte outside the description were preserved. The description matches the trimmed repository source and contains 3,803 UTF-8 bytes (the source file includes one final newline).

Staged Java validation passed for 10,064 entries, all four font styles, engine symbols and 2,238 fallback entries across the supplied campaign references. All three inventory fixtures passed at 497/500 pixels with a 590×467 panel. After installation, whole-folder hashes matched the checked staging inventory. See `inspection/storm-reactions-installation-validation.json`. Earlier batch reports retain their pre-installation status. No GitHub push, Steam upload or in-game test was performed.

## Undead campaign batch 6 (2026-11-26, repository only)

The Mad Necromancer, linked Stonehenge visit and standard defeat page add 82 content entries, bringing Undead coverage to 333/732 (141 level entries and 192 conversation entries). Run `python inspection/check_undead_batch6.py --game <game-directory>` to check original archive bytes, complete XML fields, five dialogue groups, the image-only vision index, three serialized board references, shop routing and reward conditions. Dynamic defeat targeting remains unchanged and runtime behavior is untested.

Java decoded 10,146 entries and checked 2,156 fallback entries across the supplied campaign references: 203 Undead level entries, 196 Undead dialogue entries and 1,757 Vampire Hunter dialogue entries. Four font styles, engine symbols and all three inventory fixtures passed (497/500 pixels; 590×467 panel). Existing 251 Undead translations are preserved, as are 84 other editable properties and 16 other runtime properties files. See `inspection/undead-batch6-validation.json` and `batches/UNDEAD-CAMPAIGN-BATCH6.md`.

This batch and its revised repository description are not installed. The installed Undead resource remains at 251/732 and the installed build at 10,064 runtime entries. No commit, push, Steam upload or in-game test was performed for batch 6.

## Undead campaign batch 7 (2026-11-26, repository only)

Greenskins Dispute, four complete dialogue groups and the LevelSecret01–03 survival branch add 60 entries, bringing Undead coverage to 393/732 (175 level entries; 218 dialogue entries). Run `python inspection/check_undead_batch7.py --game <game-directory>` for source-archive, XML, image-only index, battle-board references, rewards, routing and unit-cache command checks. U07_Chieftain_damage remains an unverified trigger dependency (REP-006); its eight translated entries match its XML definition.

Java decoded 10,206 entries and checked 2,096 English fallback entries across the supplied references (169 Undead levels, 170 Undead dialogue, 1,757 Vampire Hunter dialogue). Four font styles and all three inventory fixtures passed (497/500 pixels; panel 590×467). Prior 333 campaign translations and all 84 other editable / 16 other runtime properties files are preserved. Reports: `inspection/undead-batch7-validation.json`, `inspection/undead-batch7-xml-validation.json`.

Batches 6–7 and the revised repository description are not installed; the mod remains at 251 Undead entries and 10,064 runtime entries including metadata. No commit, push, Steam upload or in-game test was performed for this batch.

## Undead campaign batch 8 (2026-11-26, repository only)

Last Stand and its linked awakening sequence add 28 entries, bringing Undead coverage to 421/732 (187 level entries; 234 dialogue entries). Level24 goes directly to Level26; Level25 has no independent text. Run `python inspection/check_undead_batch8.py --game <game-directory>` to verify original English archives, 28 XML fields, three dialogue groups, two image-only indices, two serialized board references and complete routes. Both outcomes of the Observer battle lead to the same transformation sequence. The original ask-for-review command remains unchanged; its historical warning is not resolved by this batch.

Java decoded 10,234 entries and checked 2,068 English fallback entries across the supplied references (157 Undead levels, 154 Undead dialogue, 1,757 Vampire Hunter dialogue). All four font styles and three inventory fixtures passed (497/500 pixels; panel 590×467). Previous 393 campaign translations and all 84 other editable / 16 other runtime properties files are preserved. Reports: `inspection/undead-batch8-validation.json` and `inspection/undead-batch8-xml-validation.json`.

Batches 6–8 and the revised repository description are not installed; the mod remains at 251 Undead entries and 10,064 runtime entries including metadata. No commit, push, Steam upload or in-game test was performed for this batch.

## Undead campaign batch 9 (2026-11-26, repository only)

Level30–32 and both U09 groups add 24 entries, reaching 445/732 (199 level entries; 246 dialogue entries). Level30b shop has no independent text. Run `python inspection/check_undead_batch9.py --game <game-directory>` for archive bytes, XML fields, complete groups, the image-only index, three serialized references to two groups, turn-12 reward and direct route validation. REP-007 records a possible mismatch between the fixed lich narrative and the alternate wight route; source names and scripts are preserved, runtime behavior remains untested.

Java decoded 10,258 entries and checked 2,044 English fallback entries across the supplied references (145 Undead levels, 142 Undead dialogue, 1,757 Vampire Hunter dialogue). Four font styles, engine symbols and three inventory fixtures passed (497/500 pixels; panel 590×467). Previous 421 campaign translations and all 84 other editable / 16 other runtime properties files are preserved. Reports: `inspection/undead-batch9-validation.json` and `inspection/undead-batch9-xml-validation.json`.

Batches 6–9 and the revised repository description are not installed; the mod remains at 251 Undead entries and 10,064 runtime entries including metadata. No commit, push, Steam upload or in-game test was performed for this batch.

## Undead campaign batch 10 (2026-11-26, repository only)

Level33 and the complete UXX_Vision_3a group add eight content entries, reaching 453/732 (201 level entries; 252 dialogue entries). Run `python inspection/check_undead_batch10.py --game <game-directory>` for original archive bytes, exact XML fields, the image-only index, conditional vision call, Level35a unlock and world-map return. No dialogue commands, choices or battle rewards are introduced.

Java decoded 10,266 entries and checked 2,036 English fallback entries across the supplied references (143 Undead levels, 136 Undead dialogue, 1,757 Vampire Hunter dialogue). Four font styles, engine symbols and three inventory fixtures passed (497/500 pixels; panel 590×467). Previous 445 campaign translations and 84 other editable / 16 other runtime properties files are preserved. Reports: `inspection/undead-batch10-validation.json` and `inspection/undead-batch10-xml-validation.json`.

Batches 6–10 and the revised repository description are not installed; installed Undead coverage remains 251 and the installed build contains 10,064 runtime entries including metadata. No commit, push, Steam upload or in-game test was performed for this batch.

## Undead campaign batch 11 (2026-11-26, repository only)

Level35a, Level36, Level37, Level37b and Level39 plus four U10 reaction groups and UXX_Vision_4 add 49 entries, reaching 502/732 (224 level entries; 278 dialogue entries). Run `python inspection/check_undead_batch11.py --game <game-directory>` for archive byte comparison, XML fields, the vision image-only index, eight dialogue-name references across two boards, shop transitions, inclusive turn-20 task conditions, rewards, conditional vision and optional recruitment. Level35b and Level38 have no independent text; Level36.text and Level37b.text are internal XML summaries absent from the English resource and are excluded.

Java decoded 10,315 entries and checked 1,987 English fallback entries across the supplied references (120 Undead levels, 110 Undead dialogue, 1,757 Vampire Hunter dialogue). Four font styles, engine symbols and all three inventory fixtures passed (497/500 pixels; panel 590×467). Previous 453 campaign translations and 84 other editable / 16 other runtime properties files are preserved. Reports: `inspection/undead-batch11-validation.json` and `inspection/undead-batch11-xml-validation.json`.

Batches 6–11 and the revised repository description are not installed; installed Undead coverage remains 251 and the installed build contains 10,064 runtime entries including metadata. No commit, push, Steam upload or in-game test was performed for this batch. Automated checks do not establish runtime triggers or rendered layouts.

## Undead campaign batch 12 (2026-11-26, repository only)

Level41–43 and both U11 reaction groups add 28 entries, reaching 530/732 (240 level entries; 290 dialogue entries). Run `python inspection/check_undead_batch12.py --game <game-directory>` for archive byte comparison, complete XML fields, nine dialogue-name references in U11_Old_River_Crossing, Level41b shop transitions, three inclusive task deadlines and rewards, dynamic defeat target and world-map return. Level41b has no independent text; Level42.text is an internal XML summary absent from the English properties and is excluded. No image-only dialogue indices occur in this batch.

Java decoded 10,343 entries and checked 1,959 English fallback entries across the supplied references (104 Undead levels, 98 Undead dialogue, 1,757 Vampire Hunter dialogue). Four font styles, engine symbols and all three inventory fixtures passed (497/500 pixels; panel 590×467). Previous 502 campaign translations and 84 other editable / 16 other runtime properties files are preserved. Reports: `inspection/undead-batch12-validation.json` and `inspection/undead-batch12-xml-validation.json`.

Batches 6–12 and the revised repository description are not installed; installed Undead coverage remains 251 and the installed build contains 10,064 runtime entries including metadata. No commit, push, Steam upload or in-game test was performed for this batch. Automated checks do not establish runtime triggers or rendered layouts.

## Undead campaign batch 13 (2026-11-26, repository only)

Level45–47, U12_SkeletonRider_damage and UXX_Vision_5 add 35 entries, reaching 565/732 (259 level entries; 306 dialogue entries). Run `python inspection/check_undead_batch13.py --game <game-directory>` for archive byte comparison, complete XML fields, three dialogue-name references in U12_Frozen_Land, capture-counter strings, Level45b transitions, two task conditions and rewards, dynamic defeat target, conditional vision, Level49 unlock and world-map return. Level45b has no independent text; Level46.text is an internal XML summary absent from English properties and is excluded. Vision index 0 is image-only and is preserved.

Java decoded 10,378 entries and checked 1,924 English fallback entries across the supplied references (85 Undead levels, 82 Undead dialogue, 1,757 Vampire Hunter dialogue). Four font styles, engine symbols and all three inventory fixtures passed (497/500 pixels; panel 590×467). Previous 530 campaign translations and 84 other editable / 16 other runtime properties files are preserved. Reports: `inspection/undead-batch13-validation.json` and `inspection/undead-batch13-xml-validation.json`.

Batches 6–13 and the revised repository description are not installed; installed Undead coverage remains 251 and the installed build contains 10,064 runtime entries including metadata. No commit, push, Steam upload or in-game test was performed for this batch. Serialized counter strings are static evidence, not verification of runtime counting behavior; automated checks do not establish rendered layouts.

## Undead campaign batch 14 (2026-11-26, repository only)

Level49–51 and U13_Necromancer_death add 18 entries, reaching 583/732 (271 level entries; 312 dialogue entries). Run `python inspection/check_undead_batch14.py --game <game-directory>` for archive byte comparison, complete XML fields, one dialogue-name reference in U13_Bloody_Catacombs, Level49b transitions, the inclusive turn-20 task reward, conditional Demon Heart reward, permanent-wound removal, dynamic defeat target, Level52b unlock and world-map return. Level49b has no independent text; Level50.text is an internal XML summary absent from English properties and is excluded. This batch has no image-only dialogue indices or choices.

Java decoded 10,396 entries and checked 1,906 English fallback entries across the supplied references (73 Undead levels, 76 Undead dialogue, 1,757 Vampire Hunter dialogue). Four font styles, engine symbols and all three inventory fixtures passed (497/500 pixels; panel 590×467). Previous 565 campaign translations and 84 other editable / 16 other runtime properties files are preserved. Reports: `inspection/undead-batch14-validation.json` and `inspection/undead-batch14-xml-validation.json`.

Batches 6–14 and the revised repository description are not installed; installed Undead coverage remains 251 and the installed build contains 10,064 runtime entries including metadata. No commit, push, Steam upload or in-game test was performed for this batch. Automated checks do not establish runtime trigger behavior or rendered layouts.

## Undead campaign batch 15 (2026-11-26, repository only)

Level52b and Level53–56 plus all four U14 dialogue groups add 91 entries, reaching 674/732 (322 level entries; 352 dialogue entries). Run `python inspection/check_undead_batch15.py --game <game-directory>` for original archive bytes, complete fields including choice descriptions, both entry choices, seven board references, three ignore-dead flags, two image-only indices, the no-reward objective, dynamic defeat target and exact ending commands. Level52c has no independent text; Level53.text is an internal XML summary absent from English properties and is excluded. ask-for-review is preserved; its historical warning remains undiagnosed.

Java decoded 10,487 entries and checked 1,815 English fallback entries across supplied references (22 Undead levels, 36 Undead dialogue, 1,757 Vampire Hunter dialogue). Four font styles, engine symbols and all three inventory fixtures passed (497/500 pixels; panel 590×467). Previous 583 campaign translations and 84 other editable / 16 other runtime properties files are preserved. Reports: `inspection/undead-batch15-validation.json` and `inspection/undead-batch15-xml-validation.json`.

Batches 6–15 and the revised repository description are not installed; installed Undead coverage remains 251 and the installed build contains 10,064 runtime entries including metadata. No commit, push, Steam upload or in-game test was performed. Static checks do not establish runtime triggers, review-prompt behavior, postgame access or rendered layouts. Source dialogue inconsistency TXT-008 is recorded without changing the story.

## Undead campaign batch 16: resource completion (2026-11-26, repository only)

The two expansion store gateways and six miscellaneous dialogue groups add 58 entries, reaching 732/732 (344 level entries; 388 dialogue entries). Run `python inspection/check_undead_batch16.py --game <game-directory>` for archive bytes, complete XML fields, four store/return choices, unlock conditions, three image-only indices, four shared-base calls and core class name references for teddy/rose. Both editable Undead resources exactly cover the original English key sets. Review keys retain lowercase p; the historical loading warning remains undiagnosed. No store pages were opened and no review was submitted.

Java decoded 10,545 runtime entries. Both Undead references have zero missing entries; the 1,757 remaining fallback checks belong entirely to the supplied Vampire Hunter dialogue reference. Four font styles, engine symbols and all three inventory fixtures passed (497/500 pixels; panel 590×467). Previous 674 campaign translations and 84 other editable / 16 other runtime properties files are preserved. Reports: `inspection/undead-batch16-validation.json` and `inspection/undead-batch16-xml-validation.json`.

Batches 6–16 and the revised repository description are not installed; installed Undead coverage remains 251 and the installed build contains 10,064 runtime entries including metadata. No commit, push, Steam upload or in-game test was performed. Full file coverage does not establish dynamic-text coverage, resource loading precedence, all trigger behavior or visual correctness, including long store labels. Shared and expansion counts are unchanged.

## Completed Undead installation (2026-11-26, current)

At the user's request, Undead batches 6–16 and the latest table description were installed locally. A fresh full-folder rollback backup was hash-verified before staging. Exactly three existing files changed: the two Undead runtime resources and config.xml's description. All bytes outside the description element were preserved, including ownership and preview metadata; all 23 other files remain unchanged.

The checked staging copy passed Java decoding for 10,545 entries, four font styles, engine symbols, and three inventory fixtures at 497/500 pixels with a 590×467 panel. Both Undead English references have zero missing entries; the supplied Vampire Hunter dialogue reference accounts for the other 1,757 fallback checks. Following installation, all 26 mod files matched the verified stage, and all 18 runtime properties files matched the repository byte-for-byte. Installed Undead coverage is 732/732, including 481 newly installed content entries. The installed description matches the trimmed repository source at 3,802 UTF-8 bytes.

See `inspection/undead-completion-installation-validation.json`. Fonts, licenses, preview and unrelated runtime resources were preserved. Earlier translation and installation reports remain historical records. This synchronization did not commit or push to GitHub, upload to Steam, or run the game. Automated validation does not establish in-game layout or resolve previously recorded trigger and review-dialogue issues.

## Simplified expansion progress description (2026-11-26, historical description)

At the user's request, the eight expansion progress cells now display only `100%`. Bilingual names and all other description sections are unchanged. The repository and installed description match at 3,460 UTF-8 bytes. The prior config was backed up; non-description metadata and all other 25 mod files were preserved. Detailed resource counts and runtime validation remain unchanged. See `inspection/expansion-description-simple-validation.json`; no Steam upload occurred.

## Campaign percentage-only description (2026-11-26, installed description)

All 16 progress cells across the story and expansion tables contain only percentages, with unstarted campaigns shown as 0%. The eight story cells changed; bilingual names, expansion rows and other sections are preserved. The source and installed description match at 3,340 UTF-8 bytes. The previous config was backed up and ownership, non-description config bytes and all other 25 mod files were preserved. This display preference is recorded in AGENTS.md; internal coverage counts remain unchanged. No Steam upload occurred.

## Human campaign batch 1 (2026-11-26, not installed)

`python inspection/check_human_batch1.py --game <game-directory>` checks the two original English references byte-for-byte against aof-human.zip, seven complete translated level groups, the text-free Level02 shop, title/description, both tutorial options, rewards, win/loss transitions, ten dialogue XML groups, seven HXX initialization commands and five serialized board references. The validator rebuilds the translation and checks complete source key groups, placeholder multiplicity, HTML order and runtime namespaces. No game script was edited.

104 new content entries bring Human coverage to 104/842 (12.4%): 44/456 level entries and 60/386 dialogue entries. Level00.text and Level04.text are explicitly excluded internal summaries absent from English properties. Level04 task 2 is retained as a source-only English label, without claiming a current task/reward implementation (RES-006); the Healing Brew deadline follows the script's inclusive turn-six condition (TXT-009). Level04's image-only index and six ignore-focus flags remain intact. See `human-batch1-xml-validation.json` in inspection and the batch note for boundaries and pending destinations.

Java decoded 10,653 entries in 20 runtime files. The translated text, four font styles and engine symbols passed. The supplied Human references have 412 level and 326 dialogue fallback entries; Undead has zero; the supplied Vampire Hunter dialogue reference has 1,757. Total fallback checks: 2,495. All three inventory fixtures passed at 497/500 pixels and a 590×467 item panel. All prior 86 editable and 18 runtime properties files match the pre-batch snapshot byte-for-byte. `git diff --check` passed.

The repository description is 3,343 UTF-8 bytes; only the Human campaign's percentage changes to 12.4%. All campaign progress cells remain percentage-only and bilingual names are preserved. New resources and description have not been installed; the installed baseline remains 18 runtime files / 10,545 entries and a 3,340-byte description. No GitHub commit/push, Steam upload or in-game test was performed. Automated checks do not establish live UI layout or actual triggering of every reaction.

## Human campaign batch 2 (2026-11-26, not installed)

Run `python inspection/check_human_batch2.py --game <game-directory>`. It rebuilds and checks original archive bytes, all 37 new fields across eight levels and two dialogue groups, the three battle boards and six serialized conversation-name references, exact rewards/exit commands, seven existing HXX dependencies, existing SXX_Defeat_difficulty, three task conditions, one image-only index and both dialogue flags. Three internal battle summaries absent from English properties are explicitly excluded. Source-only and route limitations are recorded in the XML validation report and batch note.

Human coverage is 141/842 (16.7%): 67/456 level entries and 74/386 dialogue entries. The prior 104 translations are unchanged; all 86 other editable and 18 other runtime properties files retain their SHA-256 hashes. Java decoded 10,690 entries in 20 resources. Four font styles and engine symbols passed; 2,458 English fallback entries were checked (Human 389 level + 312 dialogue, Vampire Hunter 1,757, Undead zero). All three inventory fixtures passed at 497/500 pixels and a 590×467 panel. `git diff --check` passed.

The public description changes only the Human campaign percentage from 12.4% to 16.7%, remaining 3,343 UTF-8 bytes. Both Human batches and description remain uninstalled; the installed baseline is 18 files / 10,545 entries with the prior 3,340-byte description. No commit/push, Steam upload or in-game test occurred. Automated checks do not establish runtime trigger behavior or actual layout.

## Human campaign batch 3 (2026-11-26, not installed)

`python inspection/check_human_batch3.py --game <game-directory>` rebuilds the translation and checks original archive bytes, complete fields for Level09a/10/11 and H03_Warg_death, the text-free Level09b shop, optional location, both task conditions/rewards, recruitment and exit commands, seven existing HXX dependencies, both ignore-focus flags and the H03 board reference. Level10.text is an internal summary absent from English properties and is excluded. All 19 new content fields match XML; the inclusive turn-ten deadline follows the script (TXT-009).

Coverage is 160/842 (19.0%), with 82/456 level entries and 78/386 dialogue entries. Previous 141 Human translations are unchanged; 86 other editable and 18 other runtime properties files retain their SHA-256 hashes. Java decoded 10,709 entries in 20 resources, with all four font styles and engine symbols passing. English fallback checks total 2,439: Human 374 level + 308 dialogue, Vampire Hunter 1,757, Undead zero. All three inventory fixtures passed at 497/500 pixels and a 590×467 panel. `git diff --check` passed.

The repository description changes only Human progress to 19.0%, retaining 16 percentage-only campaign cells and bilingual names, at 3,343 UTF-8 bytes. The three Human batches and description remain uninstalled; the installed baseline stays at 18 resources / 10,545 entries and a 3,340-byte description. No commit/push, Steam upload or in-game test occurred. Dynamic defeat targets, reward triggers and actual layout remain unverified at runtime.

## Human campaign completion (2026-11-26, not installed)

Run `python inspection/check_human_complete.py --game <game-directory>`. The script rebuilds, verifies both English references against the original archive, requires exact source/translation key sets, and checks all 97 campaign XML nodes (73 with source content and 24 text-free shops), 51 dialogue groups, 19 boards, ten choices and 34 tasks. All explicit dialogue dependencies are translated. The audit records 59 serialized Human group-name strings, seven image-only indices, 46 ignore-focus/ignore-dead flags and seven shared-base call sites. All 23 LESS_EQUAL deadline labels include the scripted turn. Critical cursed-sword choices, final-chapter lock, identical win/loss story transitions, promotion and ending commands are independently checked.

Coverage is 842/842 (100%): 456 level and 386 dialogue entries. The final batch adds 682, preserving all previous 160 Human content keys; 86 other editable and 18 other runtime properties files remain byte-identical. Twenty internal XML battle summaries are excluded. The one source-only Level04 treasure-task label remains declared separately. Review dialogue has no verified explicit reference; source spelling differences, blessing eligibility and runtime limits are recorded in `human-complete-xml-validation.json` and the batch note.

Java decoded 11,391 entries in 20 runtime resources. Both Human and both Undead source references have zero missing-key fallback; all 1,757 remaining fallback checks came from the supplied Vampire Hunter dialogue reference. Four font styles and engine symbols pass. Three inventory fixtures pass at 497/500 pixels with a 590×467 item panel. `git diff --check` passes. Automated checks do not establish actual screen layout, dynamic review invocation or every trigger's runtime behavior.

The repository description now shows Human 100% and remains percentage-only with bilingual campaign names, at 3,342 UTF-8 bytes. Human resources and the latest description are uninstalled; the installed baseline remains 18 runtime files / 10,545 entries and a 3,340-byte description (Human 0%). No commit, GitHub push, Steam upload or in-game test was performed.

## Human campaign completion installation — 2026-11-26

Installed both completed Human resources (842 content entries) and the 3,342-byte description showing Human 100%. A fresh full 26-file rollback backup was verified before copying. All 28 installed files match validated staging; all 20 runtime files match the repository (11,391 entries including metadata). The other 25 original files, owner, preview, fonts, licenses and every non-description config byte are unchanged.

On staging, CheckPilot decoded all entries and verified four font styles and engine symbols; Human and Undead fallback counts were zero. The 1,757 other fallback checks belong to the supplied Vampire Hunter dialogue reference. CheckInventoryLayout passed three fixtures at 497/500 pixels and panel size 590×467. These checks do not establish in-game layout or trigger behavior. Historical batch records above describe their pre-installation state; this record supersedes their installed totals. No commit, push, Steam upload or game test occurred. See `../inspection/human-completion-installation-validation.json`.

## Chaos campaign batch 1 — 2026-11-26

`inspection/check_chaos_batch1.py --game <game-directory>` verifies exact archive references, 14 full level groups, five dialogue groups, four choices, four battle boards and associated outcome commands. The four internal battle summaries absent from English properties are explicitly excluded. Five serialized dialogue-name occurrences and the C03_Berserker_damage initialization are checked; the shared defeat conversation is already translated. Dynamic defeat destinations and runtime trigger behavior remain unverified.

Build and Java checks pass for 22 runtime files / 11,478 entries including metadata. The new campaign has 83/889 content entries (63 level and 20 dialogue); 806 remaining English fallback entries were font-checked. Original fictional incantations are intentionally retained, including one whole text key. Four font styles and engine symbols pass, as do three inventory fixtures at 497/500 pixels and panel size 590×467. All 88 pre-existing editable properties and 20 runtime properties are byte-identical to the pre-batch snapshot; `git diff --check` passes.

The 3,344-byte description shows only 9.3% for this campaign and retains bilingual names. The two new runtime files and description are uninstalled; the local mod remains the Human-complete build (20 resources / 11,391 entries and a 3,342-byte description). No commit, push, Steam upload or in-game test occurred. See `../inspection/chaos-batch1-validation.json`.

## Chaos campaign completion — 2026-11-26

`inspection/check_chaos_complete.py --game <game-directory>` verifies both complete source key sets (487 level and 402 dialogue entries), 108 XML nodes, 53 dialogue groups, 24 boards / 72 serialized dialogue-name occurrences, 15 choices and 35 tasks. All 30 inclusive deadlines, 10 image-only indices, four dialogue flags, 25 excluded internal battle summaries, the source/XML reward discrepancy and the extra village reward are recorded. Three hidden battles and 21 shops have no independent source content; no source-only keys remain. Shared sacrifice/city calls and core rose references are checked. C19_Fiend_death and CXX_Please_review_us remain without verified explicit calls.

Java decodes 12,284 entries from 22 runtime files; the six supplied Chaos, Human and Undead references all have zero missing-key fallback. Four font styles and engine symbols pass. Three inventory fixtures pass at 497/500 pixels and 590×467 panels. Original 83 Chaos entries remain identical, as do all other 88 editable and 20 runtime properties. `git diff --check` passes.

The 3,344-byte repository description shows Chaos 100%. Both Chaos batches and the latest description remain uninstalled; the local mod stays at the Human-complete baseline (20 files / 11,391 entries and a 3,342-byte description). No commit, push, Steam upload or in-game test occurred. Entry coverage does not establish dynamic English coverage, resource precedence, runtime rewards or actual layout. See `../inspection/chaos-completion-validation.json`.

## Greenskins campaign batch 1 — 2026-11-26

`inspection/check_greenskins_batch1.py --game <game-directory>` validates original archive references, 11 full content-level groups, four text-free shops, one text-free chess battle, 11 dialogue groups, both tutorial choices and complete selected-node commands. Four boards contain 17 serialized dialogue-name occurrences. Initialization references and the already translated shared defeat dialogue are checked. Four internal battle summaries are excluded; no source-only fields or image-only indices occur in this batch. Both chess outcomes return to the opening, while other losses use a dynamic defeat destination; runtime behavior remains untested.

Java decodes 12,390 entries in 24 runtime files, checking all four font styles, engine symbols and the remaining 522 Greenskins English fallback entries (327 level, 195 dialogue). Three inventory fixtures pass at 497/500 pixels and 590×467 panels. All previous 90 editable properties and 22 runtime properties remain byte-identical; `git diff --check` passes.

The 3,347-byte description displays Greenskins 16.3% in the percentage-only table. This batch, the completed Chaos resources and the latest description remain uninstalled; the installed Human-complete baseline is still 20 files / 11,391 entries with a 3,342-byte description. No commit, push, upload or game test occurred. See `../inspection/greenskins-batch1-validation.json`.

## Greenskins campaign completion — 2026-11-26

Batch 2 adds 522 entries (327 level; 195 dialogue), completing 624/624. Run `python inspection/check_greenskins_complete.py --game <game-directory>` to check both source files against the archive, all 104 XML nodes, 45 dialogue groups, 24 excluded internal summaries, 23 boards / 60 serialized names, 31 choices, 30 tasks, five image-only indices and three flags. All 24 inclusive deadlines and three script-based label corrections are checked. Three slave-market choice references and two arena call sites are verified in the shared base without double-counting shared content. Four groups lack verified active explicit references; one is commented out (REP-012).

Build and Java checks pass: 24 runtime files / 12,912 decoded entries, zero missing Greenskins source keys, four font styles and engine symbols covered. Three inventory fixtures remain 497/500 pixels with 590×467 item panels. The initial 102 content entries retain their exact values, and all other 90 editable plus 22 runtime properties retain their bytes. `git diff --check` passes. These checks do not establish in-game layout or trigger behavior.

The concise 3,347-byte description uses bilingual campaign tables with percentage-only progress cells and now shows The Horde at 100%. This completion and the Chaos completion remain uninstalled; the local mod is still the Human-complete 20-file / 11,391-entry baseline with the previously installed description. No commit, push, Steam upload or game test occurred. See `../inspection/greenskins-completion-validation.json` and `batches/GREENSKINS-CAMPAIGN-BATCH2.md`.

## Forest campaign batch 1 — 2026-11-26

The opening batch adds 165/2,086 entries: 113 level entries and 52 dialogue entries across 11 groups. `python inspection/check_forest_batch1.py --game <game-directory>` validates source archive bytes, 13 XML nodes, six choices, four boards / 10 serialized dialogue-name strings, one image-only index, eight ignore-focus flags and all linked commands. Four internal battle summaries are excluded. Skip-introduction LevelPlains01 and later sewer/arena content remain outside the batch; sequential panic assignments are recorded as REP-013 without claiming runtime failure.

Build and Java checks pass: 26 runtime files / 13,081 entries, four font styles and engine symbols covered, including 1,921 remaining Forest English fallback entries. Three inventory fixtures retain 497/500-pixel height and 590×467 panels. All prior 92 editable properties and 24 runtime properties remain byte-identical. `git diff --check` passes. The 3,349-byte bilingual table description now shows Forest 7.9% in its percentage-only progress cell. No mod installation, commit, GitHub push, Steam upload or in-game test was performed. See `../inspection/forest-batch1-validation.json` and `batches/FOREST-CAMPAIGN-BATCH1.md`.

## Forest campaign batch 2 — 2026-11-26

Adds 887 entries (517 level entries and 370 dialogue entries), reaching 1,052/2,086 (50.4%). `python inspection/check_forest_batch2.py --game <game-directory>` verifies both original source files against the archive, 74 XML nodes (58 content groups), 59 complete dialogue groups, 15 choices, 29 tasks, 26 inclusive deadlines, 22 boards / 143 serialized dialogue-name strings, one image-only index and 11 flags. Twenty-three internal XML fields are explicitly excluded. All included dialogue groups have a verified script or board-name reference; this does not verify runtime firing. Four unlocked destinations remain outside coverage and are reported explicitly.

Build, Java Properties decoding, all four font styles, engine symbols and 1,034 remaining English fallback entries pass. The three inventory fixtures retain 497/500-pixel height and 590×467 panels. Existing 165 Forest translations are value-identical; the other 92 editable and 24 runtime properties are byte-identical. Repository totals: 26 runtime files / 13,968 entries including metadata. The description is 3,350 UTF-8 bytes with Forest 50.4%, bilingual names, percentage-only campaign tables and no new spoilers. `git diff --check` passes. No local installation, commit, push, upload or in-game test; the installed mod remains the Human-complete baseline. See `../inspection/forest-batch2-validation.json` and `batches/FOREST-CAMPAIGN-BATCH2.md`.

## Forest campaign batch 3 — 2026-11-26

Adds 156 entries (104 level entries; 52 dialogue entries in four groups), reaching 1,208/2,086 (57.9%). `python inspection/check_forest_batch3.py --game <game-directory>` checks the cumulative 83 XML nodes, 65 content groups, 63 dialogue groups, 15 choices, 31 tasks / 28 inclusive deadlines, 24 boards / 150 serialized dialogue-name strings, one image-only index and 11 flags. This batch adds nine XML nodes, including two text-free shops, and two boards / seven name strings. Crypt cache restoration on both outcomes, its retreat page, the nature-sorceress upgrade, forest loss ending and two task rewards are explicitly checked. Twenty-five internal fields are excluded cumulatively. Later unlocked destinations remain outside coverage and are reported.

Build and Java checks pass: 26 runtime files / 14,124 entries, all four font styles, engine symbols and 878 remaining Forest fallback entries. Three inventory fixtures retain 497/500-pixel height and 590×467 panels. All prior 1,052 Forest entries are value-identical; other 92 editable and 24 runtime properties are byte-identical. `git diff --check` passes. Description remains 3,350 bytes, with Forest 57.9% in the percentage-only campaign table. No installation, commit, push, upload or in-game test. See `../inspection/forest-batch3-validation.json` and `batches/FOREST-CAMPAIGN-BATCH3.md`.

## Forest campaign completion — 2026-11-26

The last 878 entries (532 level entries; 346 dialogue entries) complete both Forest resources: 2,086/2,086 content entries, including 1,266 level and 820 dialogue entries / 104 groups. `python inspection/check_forest_complete.py --game <game-directory>` checks archive bytes, all 126 XML nodes (102 content groups), 25 choices, 44 tasks / 41 inclusive deadlines, 36 boards / 197 serialized dialogue-name strings, eight image-only indices and 26 flags. Thirty-seven internal fields are excluded; no source-only or XML/source mismatches remain. Thirty-one existing shared-base fields and 12 choices (including two debug choices) are checked without adding them to campaign totals. Captive-mage routing, both endings, arena captive route and expansion store/return choices are checked. Seven supplemental groups have shared-XML or production-class evidence; FXX_Please_review_us remains unverified by explicit name (REP-014). Nature Spring wording follows its one-wound command (TXT-019).

Build and Java checks pass: 26 runtime files / 15,002 entries including metadata, four font styles and engine symbols, zero remaining Forest fallback keys. Three inventory fixtures retain 497/500-pixel height and 590×467 panels. Prior 1,208 Forest translations are value-identical; other 92 editable and 24 runtime properties are byte-identical. `git diff --check` passes. The 3,349-byte description shows Forest 100%, preserving bilingual campaign tables and percentage-only progress. No mod installation, commit, push, upload or in-game test. See `../inspection/forest-completion-validation.json`, `../inspection/forest-complete-xml-validation.json` and `batches/FOREST-CAMPAIGN-BATCH4.md`.

## Dwarves campaign batch 1 — 2026-11-26

Adds 248/1,652 content entries (15.0%): 188/981 level entries and 60/671 dialogue entries in nine groups. `python inspection/check_dwarves_batch1.py --game <game-directory>` checks both references against archive bytes, 22 XML nodes (21 content groups and one text-free shop), five choices, two tasks, six boards / 38 serialized dialogue-name strings, one image-only index and 15 flags. Six internal battle summaries are excluded. All selected dialogue groups have script or board references. The brooch quest's unlock is verified in LevelTavern07, outside translated story scope. The generic defeat resource is included, but the dynamic defeat variable and actual tutorial death behavior remain runtime-unverified.

Build, Java Properties decoding, all four font styles and engine symbols pass, including 1,404 English fallback entries. Three inventory fixtures retain 497/500-pixel height and 590×467 panels. All prior 94 editable and 26 runtime properties are byte-identical. Repository totals: 28 runtime files / 15,254 entries including metadata. The 3,352-byte description shows Gilrock 15.0% in its percentage-only campaign table. `git diff --check` passes. No installation, commit, push, upload or in-game test. See `../inspection/dwarves-batch1-validation.json`, `../inspection/dwarves-batch1-xml-validation.json` and `batches/DWARVES-CAMPAIGN-BATCH1.md`.

## Dwarves campaign complete — 2026-11-26

Batch 2 adds the remaining 1,404 entries (793 level; 611 dialogue), reaching 1,652/1,652 (100%): 981 level entries and 671 entries across 79 dialogue groups. `python inspection/check_dwarves_complete.py --game <game-directory>` matches both references to archive bytes and verifies all 142 XML nodes / 116 content groups, 23 choices, 59 tasks, 42 inclusive deadlines, 37 main-story boards / 162 serialized names, ten image-only indices and 27 flags. Thirty-eight internal fields are explicitly excluded. Shared-base checks cover 43 existing fields, 14 choices, the tax dialogue's two trigger references, payment/refusal outcomes and the separate tax board; these add no shared entries.

The audit checks final-duel rescue caches, both ending routes, mutation conditions and hidden-branch outcomes. It records source-name differences (TXT-020), two groups without verified explicit external references (REP-015), and duplicated experience commands (REP-016). All 38 boards in the campaign archive and active XML / production class literals in the three relevant archives were checked for the unresolved names. Static inspection does not prove runtime reachability or resolve dynamic defeat variables and review-name construction.

Build, CheckPilot and CheckInventoryLayout pass: 28 runtime files / 16,658 Java Properties entries, zero remaining Dwarves fallback keys, all four font styles and engine symbols, and three inventory fixtures at required height 497/500 with panels 590×467. Prior 248 Dwarves entries are value-identical; other 94 editable and 26 runtime properties are byte-identical. The concise description is 3,351 UTF-8 bytes and shows Gilrock 100% in its percentage-only bilingual table. `git diff --check` passes. See `../inspection/dwarves-completion-validation.json`, `../inspection/dwarves-complete-xml-validation.json` and `batches/DWARVES-CAMPAIGN-BATCH2.md`.

No installation, commit, push, upload or in-game test was performed. The installed mod remains the Human-complete baseline: 20 runtime files / 11,391 entries. Historical batch 1 reports retain their original partial-coverage snapshot.

## Vampire Hunter campaign batch 1 — 2026-11-26

Adds 388 entries and preserves the prior 18 reactions: 406/3,972 main-campaign entries (10.2%), comprising 314/2,197 levels and 92/1,775 dialogue entries. The 2,847-entry raw level reference includes 650 separately counted expansion entries. The coverage declaration and build now validate and exclude those keys from main-campaign denominators without duplicating or altering expansion resources.

`python inspection/check_vampirehunter_batch1.py --game <game-directory>` checks archive bytes, all selected fields in 19 nodes and 18 dialogue groups, five choices (including three debug choices), two inclusive task deadlines and rewards, four boards / 23 serialized names, one image-only index, six flags and 16 existing shared-base fields. Both tutorial routes, the fixed coast outcome, silver-pistol equipment, Nazell recruitment, guard departure and base unlock are checked. Dynamic defeat values and actual runtime triggers remain unverified. Campaign dependency and eight expansion checks also pass.

CheckPilot decodes 29 runtime files / 17,048 entries and verifies four font styles and engine symbols. The raw level filename check includes 650 keys already translated in separate expansion files; a local derived reference excluding exactly those verified keys gives the actual main-campaign remainder: 1,883 level plus 1,683 dialogue entries (3,566). Original references stay untouched. All three inventory fixtures remain 497/500 pixels with 590×467 panels. Other 95 editable and 27 runtime properties remain byte-identical; the previous 18 reactions remain value-identical. The percentage-only description is 3,352 UTF-8 bytes. Diff and new-file whitespace checks pass.

See `../inspection/vampirehunter-batch1-validation.json`, `../inspection/vampirehunter-batch1-xml-validation.json` and `batches/VAMPIREHUNTER-CAMPAIGN-BATCH1.md`. No local installation, Git commit/push, Steam upload or in-game test was performed; installed state remains the Human-complete baseline.

## Vampire Hunter batch 2: grave robbers and tavern investigation (2026-11-26)

Adds 329 entries (57 level, 272 dialogue), reaching 735/3,972 main-campaign entries (18.5%): 371/2,197 levels and 364/1,775 dialogue entries across 40 groups. Existing expansion exclusions and namespace ownership remain unchanged.

`python inspection/check_vampirehunter_batch2.py --game <game-directory>` checks eight XML nodes (one text-free shop), 26 complete dialogue groups including four previously translated reactions, 18 choices, seven dialogue trigger references, one task and five serialized dialogue-name occurrences in one board. Three image indices and one flag are preserved. The internal `LevelGraveRobbers02.text` field is absent from the English properties and explicitly excluded. Task timing, pistol bids, drink-count outcomes, shop gifts and conditional warning/capture commands are checked. Later destination stories remain outside this batch. Batch 1 and the Storm-linked campaign dependency checks also pass.

CheckPilot decodes 29 files / 17,377 entries, verifies all four font styles and engine symbols, and checks 3,237 remaining main-campaign fallback keys using the existing local main-only reference (1,826 level and 1,411 dialogue keys). All three inventory fixtures retain 497/500-pixel height and 590×467 panels. The previous 406 translations are value-identical; other 95 editable and 27 runtime properties are byte-identical. The percentage-only campaign table description is 3,352 UTF-8 bytes. Diff and new-file whitespace checks pass.

See `../inspection/vampirehunter-batch2-validation.json`, `../inspection/vampirehunter-batch2-xml-validation.json` and `batches/VAMPIREHUNTER-CAMPAIGN-BATCH2.md`. No installation, Git commit/push, Steam upload or in-game testing was performed. Local installed state remains the Human-complete baseline.

## Vampire Hunter batch 3: Yazgut storyline (2026-11-26)

Adds 298 entries (176 level, 122 dialogue), reaching 1,033/3,972 main-campaign entries (26.0%): 547/2,197 levels and 486/1,775 dialogue entries across 56 groups. The separately counted 650 expansion entries and all prior translations remain intact.

`python inspection/check_vampirehunter_batch3.py --game <game-directory>` checks archive bytes, 13 XML nodes, 20 dialogue groups including four existing reactions, two choices, six tasks and four boards / 23 serialized names. Four internal battle text fields absent from the English properties are explicitly excluded; two image indices and six flags are preserved. All four task deadlines are inclusive. Exit/investigation routes, conditional explanation versus unconditional clue recording, defeat destinations and the preserved review command are audited. The blacksmith destination remains outside this batch; runtime behavior is untested.

CheckPilot decodes 29 files / 17,675 entries and verifies all four font styles and engine symbols. The existing local main-only reference gives 2,939 remaining fallback entries (1,650 level, 1,289 dialogue). All three inventory fixtures retain 497/500-pixel height and 590×467 panels. Previous 735 translations remain value-identical, and other 95 editable plus 27 runtime properties remain byte-identical. New entries preserve exact HTML tag order, placeholders and engine line-break markers. The description remains 3,352 UTF-8 bytes, with percentage-only campaign-table progress cells. Diff and new-file whitespace checks pass.

See `../inspection/vampirehunter-batch3-validation.json`, `../inspection/vampirehunter-batch3-xml-validation.json` and `batches/VAMPIREHUNTER-CAMPAIGN-BATCH3.md`. No local installation, Git commit/push, Steam upload or in-game test was performed; installation remains the Human-complete baseline.

## Campaigns through Yazgut installation — 2026-11-26

Installed all repository translations through Vampire Hunter batch 3, including completed Chaos, Greenskins, Forest and Dwarves resources. Nine runtime files were added and one existing dialogue file updated, adding 6,266 content entries over the Human-complete installation. All 29 installed runtime files / 17,675 entries including metadata match the repository. Vampire Hunter is 1,033/3,972 (26.0%).

A fresh full 28-file rollback backup was hash-verified before installation. All 37 installed files match staging, with 26 existing files unchanged; the owner check passed and all non-description config bytes, fonts, licenses, selected preview and historical validation log were preserved. The installed description exactly matches the trimmed repository text: 3,351 UTF-8 bytes (3,352 with the repository final newline), with percentage-only campaign progress cells.

CheckPilot decoded staging and checked all four font styles and engine symbols. Newly completed Chaos, Greenskins, Forest and Dwarves references have zero fallback keys; the Vampire Hunter main-only references retain 2,939 untranslated keys. All three inventory fixtures passed at 497/500 pixels, panel 590×467. Final whole-folder hashes establish that the installed files are identical to validated staging. No in-game test, Steam upload, commit or GitHub push occurred. This installation supersedes prior installed totals; historical batch notes keep their original state. See `../inspection/campaigns-through-yazgut-installation-validation.json`.

## Vampire Hunter batch 4: Grogan and Gilrock workshop (2026-11-26)

Adds 541 entries (325 level, 216 dialogue), reaching 1,574/3,972 main-campaign entries (39.6%): 872/2,197 levels and 702/1,775 dialogue entries across 87 groups. Prior expansion exclusions and namespace ownership remain unchanged.

`python inspection/check_vampirehunter_batch4.py --game <game-directory>` checks archive bytes, 24 XML nodes, 38 dialogue groups including seven existing groups / 34 entries, four choices, ten tasks and seven boards / 56 serialized names. Seven internal battle text fields absent from English properties are excluded; nine flags are preserved, with no image-only indices or dialogue trigger references. Every timed task includes its named turn. Fortress item/clue, search limits, injury commands, exits and blacksmith cache restoration / identical victory-defeat exits are audited. Runtime injury selection and task evaluation remain untested.

CheckPilot decodes 29 files / 18,216 entries and verifies four font styles and engine symbols. The existing main-only reference yields 2,398 fallback keys (1,325 level and 1,073 dialogue). All three inventory fixtures retain 497/500-pixel height and 590×467 panels. Previous 1,033 entries are value-identical; other 95 editable and 27 runtime properties are byte-identical. New entries preserve HTML tag order, placeholders and engine line breaks. The percentage-only campaign description is 3,352 UTF-8 bytes. Diff and new-file whitespace checks pass.

See `../inspection/vampirehunter-batch4-validation.json`, `../inspection/vampirehunter-batch4-xml-validation.json` and `batches/VAMPIREHUNTER-CAMPAIGN-BATCH4.md`. This batch was not installed, committed, pushed, uploaded or tested in game. The installed baseline remains Yazgut batch 3: 29 runtime files / 17,675 entries, Vampire Hunter 26.0%, trimmed description 3,351 bytes.

## Grogan batch 4 installation — 2026-11-26

Installed the two updated Vampire Hunter resources (541 new content entries) and description showing 39.6%. All 29 runtime files / 18,216 entries match the repository. A fresh full 37-file backup was hash-verified; all 37 installed files match staging, with 34 existing files unchanged. Owner, fonts, licenses, preview, historical game validation log and all non-description config bytes were preserved. Installed description matches trimmed repository text: 3,351 UTF-8 bytes.

Staged CheckPilot decoded all entries and verified four font styles, engine symbols and 2,398 remaining Vampire Hunter main-only fallback keys (1,325 level, 1,073 dialogue). All three inventory fixtures passed at 497/500 pixels and panel 590×467. The final hash comparison confirms installation matches validated staging. No in-game test, commit, GitHub push or Steam upload occurred. This supersedes the Yazgut installation totals; historical batch notes are unchanged. See `../inspection/grogan-batch4-installation-validation.json`.

## Vampire Hunter batch 5: Balbus capture and pursuit (2026-12-01)

Adds 265 entries (185 level, 80 dialogue), reaching 1,839/3,972 main-campaign entries (46.3%): 1,057/2,197 levels and 782/1,775 dialogue entries across 99 groups. The separate 650 expansion entries remain excluded.

`python inspection/check_vampirehunter_batch5.py --game <game-directory>` checks original archive bytes, 13 nodes (including the existing capture gateway and text-free equipment shop), 18 linked groups plus three existing tavern prelude groups, four choices, four inclusive task deadlines, two dialogue trigger references and three boards / 14 serialized names. Two image-only indices and six dialogue flags are preserved. Three internal battle summaries are excluded. Capture prerequisites, unequip commands and prompt, victory/defeat routes, rescue choices and clue-state commands are checked. The dragon loss reuses the gang defeat narrative (REP-017); runtime behavior remains untested.

The campaign dependency checker also passes. CheckPilot decodes 29 runtime files / 18,481 entries, verifies all four font styles and engine symbols, and checks 2,133 main-only fallback keys (1,140 level, 993 dialogue). All three inventory fixtures retain 497/500 pixels and 590×467 panels. Prior 1,574 translations are value-identical; 95 other editable properties and 27 other runtime properties are byte-identical. New entries preserve exact HTML tag order, placeholders and engine breaks. The percentage-only campaign description is 3,352 UTF-8 bytes; diff and new-file whitespace checks pass.

See `../inspection/vampirehunter-batch5-validation.json`, `../inspection/vampirehunter-batch5-xml-validation.json` and `batches/VAMPIREHUNTER-CAMPAIGN-BATCH5.md`. No local installation, Git commit/push, Steam upload or in-game test was performed. Local installation remains Grogan batch 4: 29 runtime files / 18,216 entries, Vampire Hunter 39.6%, trimmed description 3,351 bytes.

## Vampire Hunter batch 6: Knight in Distress and Red Castle (2026-12-01)

Adds 205 entries (171 level, 34 dialogue), reaching 2,044/3,972 main-campaign entries (51.5%): 1,228/2,197 levels and 816/1,775 dialogue entries across 104 groups. Separate expansion coverage remains unchanged.

`python inspection/check_vampirehunter_batch6.py --game <game-directory>` checks archive bytes, six complete XML nodes, eight dialogue groups (five new; three existing groups / 12 entries), two inclusive task conditions and one board / five serialized names. One internal battle summary is excluded; three ignore-dead flags are retained. No image-only indices, choice triggers or dialogue trigger references occur in scope. The Grogan entrance and later church lock references are checked without adding future church text to coverage. Victory removes Percival and continues the invitation; the death-named dialogue describes resting. The dinner's gold offer is dialogue only, with a clue-state update at the actual exit. Runtime behavior remains untested.

The campaign dependency check passes. CheckPilot decodes 29 files / 18,686 entries and verifies four font styles and engine symbols. The main-only references retain 1,928 fallback keys (969 level and 959 dialogue). All three inventory fixtures pass at 497/500 pixels, with 590×467 panels. Prior 1,839 translations are value-identical; 95 other editable and 27 other runtime properties are byte-identical. New entries preserve HTML tag order, placeholders and engine breaks. The description is 3,352 UTF-8 bytes with percentage-only campaign cells; diff and new-file whitespace checks pass.

See `../inspection/vampirehunter-batch6-validation.json`, `../inspection/vampirehunter-batch6-xml-validation.json` and `batches/VAMPIREHUNTER-CAMPAIGN-BATCH6.md`. No installation, Git commit/push, Steam upload or in-game test was performed. Batches 5–6 are pending local installation; the installed baseline remains Grogan batch 4 (29 runtime files / 18,216 entries, 39.6%, trimmed description 3,351 bytes).

## Vampire Hunter batch 7: Forest Treasure (2026-12-01)

Adds 47 entries (31 level, 16 dialogue), reaching 2,091/3,972 main-campaign entries (52.6%): 1,259/2,197 levels and 832/1,775 dialogue entries across 106 groups. Separate expansion coverage is unchanged.

`python inspection/check_vampirehunter_batch7.py --game <game-directory>` checks original archive bytes, two complete XML nodes, seven dialogue groups (two new, four existing reactions / 18 entries and the existing tavern prelude / 20 entries), two inclusive task conditions and one board / 18 serialized names. One internal battle summary is excluded; one ignore-dead flag is retained. No image-only indices or dialogue trigger references occur. The tavern's 100-gold condition, deduction, counter increment and counter-three unlock are checked, alongside the later church lock reference. Victory awards experience and returns directly to the map. Chest contents, task evaluation and dynamic defeat routing remain untested.

The campaign dependency check passes. CheckPilot decodes 29 files / 18,733 entries and verifies four font styles and engine symbols; main-only references retain 1,881 fallback keys (938 level, 943 dialogue). Three inventory fixtures pass at 497/500 pixels and 590×467 panels. Previous 2,044 translations are value-identical; 95 other editable and 27 other runtime properties are byte-identical. New entries preserve HTML tag order, placeholders and engine breaks. The percentage-only campaign description is 3,352 UTF-8 bytes. Diff and new-file whitespace checks pass.

See `../inspection/vampirehunter-batch7-validation.json`, `../inspection/vampirehunter-batch7-xml-validation.json` and `batches/VAMPIREHUNTER-CAMPAIGN-BATCH7.md`. No installation, commit/push, upload or in-game test occurred. Batches 5–7 await installation; the local mod remains at Grogan batch 4 (39.6%, 29 runtime files / 18,216 entries, trimmed description 3,351 bytes).

## Vampire Hunter batch 8: Dark Castle Casino and Indulf (2026-12-01)

Adds 555 entries (204 level, 351 dialogue), reaching 2,646/3,972 main-campaign entries (66.6%): 1,463/2,197 levels and 1,183/1,775 dialogue entries across 129 groups. The separate 650 expansion entries remain excluded.

`python inspection/check_vampirehunter_batch8.py --game <game-directory>` checks archive bytes, 15 XML nodes (including one battle without editable text), 30 dialogue groups (23 new, six existing / 28 entries and the existing tavern prelude / 16 entries), 21 choices, one inclusive task, three dialogue trigger references and three boards / 12 serialized names. Three internal battle summaries are excluded; six image indices and four flags are retained. Three shared game entrances and nine shared choice references match XML and existing translations, outside campaign totals.

The audit checks story prerequisites, the three convergent entrance choices, 200-gold payment versus guards, brawl cache restoration and both outcomes, investigation limits, shared-game return nodes, state-based suite access, night-attack cache commands, the Iron_Killer team-count task and aftermath. Fixed winnings prose and the contradictory death count (TXT-021) retain source meaning. RandomItem,2 selection, gambling control flow, cache behavior and recruitment remain runtime-untested. The Red Crab follow-up is outside this batch.

The campaign dependency check passes. CheckPilot decodes 29 files / 19,288 entries and verifies all four font styles and engine symbols; main-only references retain 1,326 fallback keys (734 level, 592 dialogue). Three inventory fixtures pass at 497/500 pixels and 590×467 panels. Previous 2,091 translations are value-identical; 95 other editable and 27 other runtime properties are byte-identical. New entries preserve HTML tag order, placeholders and engine breaks. The percentage-only campaign description is 3,352 UTF-8 bytes; diff and new-file whitespace checks pass.

See `../inspection/vampirehunter-batch8-validation.json`, `../inspection/vampirehunter-batch8-xml-validation.json` and `batches/VAMPIREHUNTER-CAMPAIGN-BATCH8.md`. No installation, commit/push, upload or in-game test occurred. Batches 5–8 await installation; the local mod remains at Grogan batch 4 (39.6%, 29 runtime files / 18,216 entries, trimmed description 3,351 bytes).

## Vampire Hunter completion, batch 9 (2026-12-01)

Adds the final 1,326 entries (734 level, 592 dialogue / 63 new groups), reaching 3,972/3,972 main-campaign entries: 2,197 levels and 1,775 dialogue entries / 192 groups. The previous 2,646 values are preserved. Current expansion keys (114 Victor + 536 Storm) remain separate and are checked against their expansion XML again.

`python inspection/check_vampirehunter_complete.py --game <game-directory>` checks source archive bytes, 153 main-campaign XML nodes (148 with content), all 192 dialogue XML files, 62 main choices, 36 tasks (33 inclusive deadlines), ten dialogue trigger references, 25 image indices, 53 flags and 34 boards / 206 serialized names. Thirty internal battle summaries are excluded. The sea-people base contributes 55 checked shared fields and 24 checked choices, without increasing campaign totals. Two legacy expansion store stubs and their four choices are recorded separately, including 18 source-absent fields (RES-007).

Specific assertions cover temporary forest companions and their removal, Nazell's cache/return commands, the church battle and final-chapter lock, the five clue counters and thresholds of three/five, three ending selections, the Zellan/Juggernaut transition, both final battles and rewards, post-ending unlocks, the heroes-only crypt fight and restoration commands, and the three conditional crime-empire completion counters. These assertions do not establish cache behavior, script execution ordering or runtime recruitment. Four unverified group references remain documented in REP-018; their keys and XML are preserved.

The campaign dependency check passes. CheckPilot decodes 29 runtime files / 20,614 entries, with zero fallback entries in both supplied main-campaign references; the level reference excludes exactly the 650 separately translated expansion entries. Both fonts cover translated text and engine symbols in plain/bold/italic/bold-italic. Three inventory fixtures pass at 497/500 pixels with 590×467 panels. Other 95 editable properties and 27 runtime properties are byte-identical. New entries preserve HTML tag order, placeholders and engine break markers. The public description remains spoiler-free, with bilingual tables and percentage-only campaign cells, at 3,351 UTF-8 bytes. Diff and new-file whitespace checks pass.

See `../inspection/vampirehunter-completion-validation.json`, `../inspection/vampirehunter-complete-xml-validation.json` and `batches/VAMPIREHUNTER-CAMPAIGN-BATCH9.md`. No installation, commit/push, upload or in-game test occurred. Batches 5–9 await installation; the local mod remains at Grogan batch 4 (39.6%, 29 runtime files / 18,216 entries and a trimmed 3,351-byte description).

## Vampire Hunter completion installation — 2026-12-01

Installed batches 5–9: 2,398 additional content entries and the 100% description. All 29 runtime files / 20,614 entries match the repository. A fresh full 37-file rollback backup was hash-verified. All 37 installed files match validated staging; only two campaign resources and the description changed, leaving 34 previous files unchanged. Owner, font binaries/licenses, selected preview, map, historical game log and all non-description config bytes were preserved.

The staged package passed Java Properties decoding, all four font styles and engine symbols, zero fallback keys across both supplied Vampire Hunter main-only references, and all three inventory fixtures (497/500 pixels, 590×467 panel). Installed description matches the trimmed repository file, at 3,350 UTF-8 bytes versus 3,351 with the repository newline. Campaign cells remain percentage-only. No Steam upload, GitHub push or in-game test occurred. Historical batch notes remain unchanged; this installation supersedes the Grogan batch 4 baseline. See `../inspection/vampirehunter-completion-installation-validation.json`.

## Ratmen batch 1 — 2026-12-01

The opening batch adds 305 entries: 241/2,420 main-level entries and 64/1,290 dialogue entries in 10 groups, reaching 8.2%. The 3,036-entry raw level reference includes 616 separately translated Quick/Machine expansion keys. Coverage and build validation keep those keys separate under the original ratmencampaign namespace.

`python inspection/check_ratmen_batch1.py --game <game-directory>` verifies both archive reference hashes, 15 nodes, 10 dialogue XML files, six choices, four boards / 12 serialized group names and one image-only index. Four internal battle summaries are excluded. There are no battle task labels in this batch. The audit checks different normal/skip routes, hidden debug game calls, prescribed win/loss convergence, army and Lexa setup, original PlotArmor and reaction assignments, tutorial cleanup, the Sorodon invitation and failure handling. The destination Sorodon levels remain untranslated and outside this batch. These are static checks, not proof of runtime behavior.

The build and campaign dependency check pass. CheckPilot decodes 31 runtime files / 20,923 entries and checks 3,405 remaining English fallback entries (2,179 level and 1,226 dialogue) with main-only references. Four font styles, engine symbols and all three inventory fixtures pass (497/500 pixels, panel 590×467). All 97 prior editable properties and 29 prior runtime properties are byte-identical. The percentage-only public description is 3,353 UTF-8 bytes. Diff and new-file whitespace checks pass.

See `../inspection/ratmen-batch1-validation.json`, `../inspection/ratmen-batch1-xml-validation.json` and `batches/RATMEN-CAMPAIGN-BATCH1.md`. No installation, push, upload or in-game test occurred. Local mod remains the Vampire Hunter completion installation: 29 runtime files / 20,614 entries and a 3,350-byte description.

## 鼠人第2批静态验证（2026-12-01）

新增693条，累计998/3,710（26.9%）。构建及`inspection/check_ratmen_batch2.py --game <game-directory>`检查38个节点（含两个无正文商店）、24个完整对白组、60项选择、三项任务、四张战场15处精确序列化名称、三个图片索引、四项对白选项引用和13条现有共享基地入口字段；战役依赖检查通过。详见`../inspection/ratmen-batch2-xml-validation.json`。

CheckPilot使用排除616条单列扩展的主战役英文参考，检查剩余正文1,755条、对白957条回退；31份运行时文件共21,616条，ASCII转义及Java解码通过，四种字体样式覆盖译文和引擎符号。三个物品仓库夹具仍为497/500像素、面板590×467。

既有305条鼠人译文逐值保留，97份其他可编辑properties与29份其他运行时properties逐字节保留；占位符、HTML、=BR=及空白检查通过。简介3,354字节，进度列只含百分比。本批未安装或进行游戏内测试；迷宫首岔路返回变量差异登记REP-019，静态检查不证明实际返回位置或奖励触发。见`../inspection/ratmen-batch2-validation.json`。

## 鼠人第3批静态验证（2026-12-01）

新增152条，累计1,150/3,710（31.0%）。构建、`inspection/check_ratmen_batch3.py --game <game-directory>`和战役依赖检查通过：八个节点、十份对白XML（八组新译、两组既有依赖）、四项任务、两张战场五处序列化组名。三项限时条件包含指定回合，两条失败出口保持动态变量。无额外选项、图片索引或特殊对白旗标；两个内部战斗摘要排除。报告见`../inspection/ratmen-batch3-xml-validation.json`。

CheckPilot对排除616条扩展关卡的主战役参考检查2,560条英文回退（正文1,655、对白905）；31份运行时资源共21,768条，Java解码、ASCII转义、四种字体和引擎符号通过。三个物品仓库夹具均为497/500像素、面板590×467。此前998条鼠人译文逐值保留，其他97份可编辑properties和29份运行时properties逐字节不变；空白、占位符、HTML和=BR=检查通过。

简介3,354字节、鼠人31.0%，战役进度列仅含百分比。尚未安装或游戏内测试；基地防御与奶场只是已核对解锁目标，不计作任务内容已译。见`../inspection/ratmen-batch3-validation.json`。

## 鼠人第4批静态验证（2026-12-01）

新增138条，累计1,288/3,710（34.7%）。构建、`inspection/check_ratmen_batch4.py --game <game-directory>`与战役依赖检查通过：八个节点、七份对白XML（三组新增、四组既有）、三项任务、一个图片索引和两张战场七处序列化名称。核对奶场部队缓存、必做奶酪任务、动态失败出口和按player-base-level恢复对应基地；两个内部战斗摘要排除。见`../inspection/ratmen-batch4-xml-validation.json`。

CheckPilot使用排除616条扩展的主战役参考，检查2,422条英文回退（正文1,529、对白893）。31份运行时资源共21,906条，ASCII转义、Java解码、四种字体及引擎符号通过；三个物品仓库夹具均为497/500像素、面板590×467。此前1,150条鼠人译文逐值保留，其他97份可编辑properties与29份运行时properties逐字节不变。占位符、HTML、=BR=与空白检查通过。

简介3,354字节，鼠人34.7%，战役进度列只含百分比。本批未安装或游戏内测试；脚本证据不证明缓存、奖励和潜行行为的实际运行效果。见`../inspection/ratmen-batch4-validation.json`。

## 鼠人第5批静态验证（2026-12-01）

新增70条，累计1,358/3,710（36.6%）。构建、`inspection/check_ratmen_batch5.py --game <game-directory>`与战役依赖检查通过：四个节点、六份对白XML（两组新增、四组既有）、两项任务和一张战场两处序列化组名。核对结盟开放入口、动态失败出口及结果页固定奖励；一条内部摘要排除，无图片索引或额外选项。见`../inspection/ratmen-batch5-xml-validation.json`。

CheckPilot使用排除616条扩展的主战役参考，检查2,352条英文回退（正文1,467、对白885）；31份运行时资源共21,976条。ASCII转义、Java解码、四种字体及引擎符号通过；三个物品仓库夹具均为497/500像素、面板590×467。此前1,288条鼠人译文逐值保留，其他97份可编辑properties和29份运行时properties逐字节不变，HTML、占位符、=BR=和空白检查通过。

简介3,354字节，鼠人36.6%，战役进度列只含百分比。本批未安装或游戏内测试；静态命令不证明实际奖励发放或排版。见`../inspection/ratmen-batch5-validation.json`。

## 鼠人第6批静态验证（2026-12-01）

新增256条，累计1,614/3,710（43.5%）。构建、`inspection/check_ratmen_batch6.py --game <game-directory>`及战役依赖检查通过：14个节点、12份对白XML（八组新增、四组既有）、两个选择、四项任务和三张战场五处序列化组名。四个非资源字段排除，保留两个图片索引；调试商店和隐藏桥接节点无源键，不添加到正文覆盖名单。公爵SetVariableOnControl属性、捕获／死亡结果、缓存恢复、临时英雄移除和随机邀请条件已核对。见`../inspection/ratmen-batch6-xml-validation.json`。

CheckPilot使用排除616条扩展的主战役参考，检查2,096条英文回退（正文1,251、对白845）；31份运行时资源共22,232条。ASCII转义、Java解码、四种字体及引擎符号通过；三个物品仓库夹具均为497/500像素、面板590×467。此前1,358条鼠人译文逐值保留，其他97份可编辑properties和29份运行时properties逐字节不变，HTML、占位符、=BR=和空白检查通过。

简介3,354字节，鼠人43.5%，战役进度列只含百分比。本批未安装或游戏内测试；静态命令不证明实际俘虏、奖励发放或排版，邀请信插图中的文字也不属于properties覆盖。见`../inspection/ratmen-batch6-validation.json`。

## 鼠人第7批静态验证（2026-12-01）

新增254条，累计1,868/3,710（50.4%）。构建、`inspection/check_ratmen_batch7.py --game <game-directory>`及战役依赖检查通过：18个节点、两份独立对白XML、24个选项和三次选兵回调，保留两个图片索引，无战场或源外字段。两间商店无独立正文键。七个后续任务目的地存在，但不作为本批译文覆盖。见`../inspection/ratmen-batch7-xml-validation.json`。

依赖检查会重建运行时文件，应等待其结束再运行Java检查，避免读取写入中的资源。构建完成后的CheckPilot通过：31份资源／22,486条，主战役英文回退1,842条（正文1,001、对白841），四种字体、Java解码、ASCII与引擎符号均正常。三个物品仓库夹具均为497/500像素、面板590×467。

此前1,614条鼠人译文逐值保留，其他97份可编辑properties、29份运行时properties逐字节不变。HTML、占位符、=BR=及空白检查通过。简介3,354字节，鼠人50.4%，战役列只含百分比。本批未安装或游戏内测试，静态检查不证明实际交付、坐骑升级效果或排版。见`../inspection/ratmen-batch7-validation.json`。

## 鼠人第8批静态验证（2026-12-01）

新增137条，累计2,005/3,710（54.0%）。构建、`inspection/check_ratmen_batch8.py --game <game-directory>`和战役依赖检查通过：八个节点、八份对白XML、四项任务、两张战场四处组名、一处ignore-dead旗标；两条内部摘要排除，无图片索引。源文件与归档逐字节一致。见`../inspection/ratmen-batch8-xml-validation.json`。

依赖检查结束后运行Java：31份资源／22,623条，主战役英文回退1,705条（正文914、对白791），四种字体、ASCII解码和引擎符号通过。三个物品仓库夹具均为497/500像素、面板590×467。此前1,868条鼠人译文逐值保留，其他97份可编辑properties及29份运行时properties逐字节不变；HTML、占位符、=BR=和空白检查通过。简介3,354字节，鼠人54.0%，进度列只含百分比。本批未安装或游戏内测试。见`../inspection/ratmen-batch8-validation.json`。

## 鼠人第9批静态验证（2026-12-01）

新增110条，累计2,115/3,710（57.0%）。构建、`inspection/check_ratmen_batch9.py --game <game-directory>`和战役依赖检查通过：七个节点、九份对白XML、四项任务、两张战场七处组名；两个内部摘要排除，保留两个图片索引。两份源文件与归档逐字节一致。第二战场包含EarthQuakeGlobal，但此扫描不证明提示所述的结束时机；烈焰之剑标签保留原文“胜利”，条件实际为battle-over与回合阈值。见`../inspection/ratmen-batch9-xml-validation.json`。

依赖检查结束后运行Java：31份资源／22,733条，主战役英文回退1,595条（正文842、对白753），四种字体、ASCII解码和引擎符号通过。三个物品仓库夹具均为497/500像素、面板590×467。此前2,005条鼠人译文逐值保留，其他97份可编辑properties及29份运行时properties逐字节不变；HTML、占位符、=BR=和空白检查通过。简介3,354字节，鼠人57.0%，进度列只含百分比。本批未安装或游戏内测试。见`../inspection/ratmen-batch9-validation.json`。

## 鼠人战役完整资源验证（2026-12-01）

第10批新增1,595条，累计3,710/3,710（100%）。`inspection/check_ratmen_complete.py --game <game-directory>`核对完整177个节点、155份对白XML、103项选择、49项任务和33张战场97处名称引用。35条内部字段排除（33条战斗摘要、两个隐藏技术标签），保留28个图片索引和一个对白旗标。37个限时任务均包含指定回合；共享据点84条文本和33项选择、四组对白的trigger-ref均核对。Quick/Machine共616条当前扩展关卡保持独立，英文与XML一致。见`../inspection/ratmen-complete-xml-validation.json`。

构建及战役依赖检查完成后，Java解码31份资源／24,328条；鼠人两份主战役参考的英文回退均为0。四种字体与引擎符号通过，三个物品仓库夹具均为497/500像素、面板590×467。旧2,115条逐值保留，其他97份可编辑properties与29份运行时properties逐字节不变。HTML顺序、占位符、=BR=及空白校验通过，见`../inspection/ratmen-batch10-validation.json`。

简介3,353字节，八个剧情战役的进度列均为100%；仍保留双语名称和纯百分比表格。REP-020的八组明确调用未验证，TXT-022只修正文案，没有改脚本。叙事二十年、赌场收益与支线返回均按XML静态核对，不据此声称实际触发或排版正常。未安装、上传或执行游戏内测试。

## Ratmen completion installation — 2026-12-01

Installed all ten Ratmen batches: 3,710 content entries in two new runtime files and the updated 100% description. A fresh full 37-file rollback backup was hash-verified. All 39 installed files match staging and all 31 runtime resources / 24,328 entries match the repository. Only config.xml changed among existing files; its non-description bytes remain identical. All 36 other previous files, including fonts, licenses, preview and map, are unchanged. Owner identity matches the previous verified installation.

The staged files passed Java Properties decoding, four font styles and engine symbols, zero fallback entries against both Ratmen main-only references, and three inventory fixtures at 497/500 pixels with a 590×467 item panel. The installed description equals the trimmed repository text: 3,352 UTF-8 bytes, versus 3,353 with its final newline. Campaign progress cells remain percentage-only. No Steam upload, GitHub push or in-game test occurred. See `../inspection/ratmen-completion-installation-validation.json`.

## Open campaigns batch 1 — 2026-12-01

`inspection/check_open_campaigns.py --game <game-directory>` checks all 16 scopes, 267 level entries, four deduplicated dialogue entries, 46 nodes, 52 choices, 14 excluded hidden technical labels and every duplicate source copy. Current XML and bundled properties differ in two dialogue phrasings; the alternate Undead description has an extra CHAPTER I. Differences are explicit in `inspection/open-campaigns-validation.json`.

`setup_local.py --game <game-directory>` reproduces the Sandworm XML-derived reference. Run `CheckOpenCampaignKeys.java` with the engine jar on the classpath and the package root argument: it initializes an empty in-memory feature configuration and verifies all 12 keys using the engine key functions without starting the game or accessing player saves. It does not verify resource discovery or precedence.

Build and dependency checks pass. Java Properties reads 48 runtime files / 24,633 entries; all 17 open-resource references have zero English fallback. Four font styles, engine symbols and three inventory fixtures pass (497/500 pixels, 590×467 panel). Previous properties are hash-checked against the batch snapshot. The 3,501-byte description retains percentage-only bilingual campaign tables. This batch is not installed; in-game review remains deferred. See `../inspection/open-campaigns-batch1-validation.json`.

## 同步验证：开放战役第1批（2026-12-01）

新增17份开放战役资源，共271条内容，并更新简介。完整备份39份文件，安装后56份文件全部与暂存哈希一致；其他38份既有文件保持不变。48份运行时文件／24,633条与仓库一致，安装简介3,500字节（仓库含末尾换行为3,501字节）。字体、许可证、预览、地图及简介之外的配置保留。Java解码、四种字体、零开放战役回退和三个物品仓库夹具通过。未上传Steam、推送GitHub或进行游戏内测试；沙虫实际加载与排版仍未实测。见`../inspection/open-campaigns-installation-validation.json`。
