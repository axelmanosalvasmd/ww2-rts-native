- Test two Linux guest clients with no Rust archive on loiko-linux. Both used the clipboard to join the packaged World Conquest host and returned to the lobby. All three processes exited normally. The host accepted 255 snapshots and neither guest reported a resync.

- Open the private join screen directly with `-TCGuest`. Read preview data from the bundled maps, create the guest seat folder on first connection and keep local hosting unavailable in guest mode. Extend Session.PrivateInvite and MatchOptions.Preview. Disable the unused Android file server plugin so the editor no longer writes a key into tracked settings.

- Verify three-player Linux play on loiko-linux. The third player won a full Conquest match at 1,200 points. All three clients accepted 2,390 snapshots each with no refusals or resync requests. After the AI advanced a live World save, three connections restored it at 59 minutes 37 seconds of game time and saw the allied win at 39 of 64 regions. All 323 rendered Unreal tests passed, 9 with warnings. Three separate PCs remain untested.

- Keep the second line of a wrapped notice from painting over the first. Use the measured text height for each row and a single width for the panel. Extend HUD33.NoticeExclusion to check wrapped Spanish messages at two UI scales.

- Include a Linux applications menu shortcut with the game's gold chevrons. Install or remove it for one user from the unpacked game folder. Keep the build command and its local paths in the build log.

- Keep all three players on one score row in private Conquest, including 2 vs 1. Reserve space for each team's victory points and for disconnect notices. Extend the HUD layout test to cover late scores in a narrow window.

- Translate the World size heading and hover text in Spanish campaign lobbies. These two labels were still in English after switching languages.

- Fix graphics notices getting cut off behind the resource panel when the match menu is open. Wrap the text in the remaining space and give it a dark backing over bright terrain.

- Keep growing resource balances clear of all three player scores and leave the centre of short windows open for construction. Stop distant bases and resources from taking over screen corners. Extend the score and world label tests to cover these cases.

- Keep the three-player score visible with Engineers selected in a small window. Fit the World HUD to the available space, page the construction list and extend HUD.WorldBuildings to check all 11 buttons in English and Spanish at 888 × 500 and at 150% in larger windows.

- Stop rebuilding the hidden battlefield during the World Conquest report. The Massive ending was constructing 524,288 terrain cells behind the results screen. Continue receiving the final updates and region counts for every seat.

- Keep HQ and town labels off paused and disconnected notices. Extend MatchControls.RoomBanners to check both notice rectangles, including wrapped messages.

- Test shared discovery in a three-player Massive campaign. Both allies see their two home regions and the opponent starts with one. In a separate near-win save the 128-region reveal shrank from 71,006,309 to 3,857,891 bytes with the same contents.
- Keep loaded campaigns paused at the saved tick until the host resumes. Fix a race that allowed a final capture before the players received their start. Compress large World terrain updates after fog filtering so a fully revealed map fits the Rust decoder. Extend Session.PrivateInvite and the three-player ending test to cover size checks, restore order and the regional result.
- Give World Conquest a victory, defeat or draw screen and an English or Spanish report with team regions and individual statistics. Hide map markers during base preparation and the ending. Escape or Back to lobby closes the report.
- Add a packaged World Conquest test that resumes three players one capture from the target. Taking region 39 of 64 gives the third player victory, gives both opponents defeat and returns everyone to the same lobby.

- Show every commander when the host generates a map or restores a save. Draw nearby terrain and objects first. Cover the first two World frames while the terrain and fog appear.
- Give the HUD and report the same dark green panels, gold accents and legible button states as the lobby. Fit all 11 construction choices, prices and available shortcuts on one or two rows at standard scale. Show town names once. Keep the last page of recruitment reachable when the panel narrows. Add HUD.WorldBuildings and update HUD.ButtonInput and LetterFeedback to check the new pressed colour.

- Open World Conquest at each commander's base so the opening camera never flies across a blank continent. Keep three commanders and team totals visible above the construction panel. Add a regression for both team arrangements at 1066 × 600 and translate the campaign scores and region labels into Spanish.

- Add private Conquest and World Conquest to the Linux menu in English and Spanish. Default to three human commanders, with a two-player option. Share one invite on a trusted LAN or private VPN. Choose factions and play free-for-all or 2 vs 1. Wait for a full roster and two teams. Refuse extra players and allow a disconnected player to rejoin. Fix mixed-case room names, saved names overridden on launch and right-click cycling. The host can copy the invite mid-match.
- Add solo World Conquest with AI, Huge (64 regions) and Massive (128). Bundle the unchanged pinned JavaScript server and runtime for World and three-player Conquest while Rust retains the local modes and two-player Conquest. Separate campaign saves by player count, hide saves from guests, and restore distinct returning guests to their saved seats across new invites. Add Unreal admission tests and packaged server tests for roster limits, teams, reconnect, hidden views and save recovery.
- Group in-game controls and settings, widen the volume slider and track saves from the match menu. Fix a headless World crash when Unreal attempted to build railway meshes. A rendered solo run on loiko-linux adopted 1,375 snapshots with zero refusals and produced both manual and automatic saves. Three Islands is withheld from three-player Conquest pending a renderer fix.

- Replace the local debug lobby with a scaled skirmish menu, a larger tactical map, highlighted actions, Tutorial and Quit buttons, paged saves and a separate match report. Translate the saved mode and include seconds in save times. Hide unusable invites and spectator links. Keep map labels off the tutorial instructions. The launcher now opens this menu by default. Use `play.sh conquest` to start immediately.
- On loiko-linux the installed package passed 39 checksums and six mode launches with 617 snapshots accepted and none rejected. An AI Conquest win at tick 5453 returned to the lobby. A fresh launch restored a paused save at tick 9. All 320 rendered Unreal tests passed, 9 with warnings. The external Great Bridge recording was unavailable. The uncapped Intel editor startup crash is unresolved.

- Linux: bundle the Rust server with the Unreal client and add `play.sh` for local AI games, Horde, the tutorial and a manual lobby. Fix the server health check, non-unity packaging, AI setup, numeric Assault defender selection and misleading profile warnings. Allow local skirmish hosts to load listed saves. Extend the profile tests for local admission and save restoration without relaxing remote R1 restrictions. World Conquest and the previously reported Intel Islands renderer crash remain open.

- Unreal Linux audio startup: keep the transient master compressor bus outside the startup world's object tree. This prevents queued audio registration from dereferencing a bus invalidated during Entry-map travel, while retaining the compressor, settings and all sound routing. Add a world-teardown lifetime regression with native RED/GREEN evidence; prior slice35 lobby checks used -nosound and did not cover ordinary audio startup.
