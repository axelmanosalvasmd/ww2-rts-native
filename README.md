# Three Crossroads Native

The native rebuild of Three Crossroads, the WW2 RTS in [ww2-rts](https://github.com/axelmanosalvasmd/ww2-rts): an Unreal Engine 5.8 game client and a Rust server, sharing one Rust rules core.

## Play with three people

One player hosts from the **Linux multiplayer package**. The two guests can build the Unreal client from this repository. Use the same version of the game and a trusted LAN or private VPN such as Tailscale. For a first game choose **World Conquest**, **3 players** and **Huge**.

### Join from Windows or macOS

Install Git, [Git LFS](https://git-lfs.com/) and **Unreal Engine 5.8.3** from Epic. Install the compiler for your platform before launching.

| System | Build tools | Double-click in the repository |
| --- | --- | --- |
| Windows x64 | Visual Studio 2022 with Game development with C++, MSVC and the Windows SDK | [Join-Windows.cmd](Join-Windows.cmd) |
| macOS | Xcode compatible with UE 5.8, including the Metal toolchain. Open Xcode once to finish setup. | [Join-Mac.command](Join-Mac.command) |

Use a short, writable path such as `C:\Games` on Windows. Clone with Git so you get the actual models, sounds and fonts. GitHub's source ZIP can contain only pointers to those files.

```sh
git lfs install
git clone --branch main https://github.com/axelmanosalvasmd/ww2-rts-native.git
cd ww2-rts-native
```

In an existing clean clone, switch to `main` and run `git pull --ff-only`. Run the launcher for your platform. It downloads any missing LFS content, compiles the editor target and starts the game directly. Allow time for the first build and shader compilation. Guests do not need Rust, Node, the reference submodule or a local server. The warning about building without the Rust core is expected on these clients.

1. On Linux choose **Multiplayer**, choose the network address both guests can reach, then **Host game** and **Copy invite**. Share the same invite with both guests privately.
2. Each guest enters a different name, copies the invite and selects **Paste**, then **Join game**. Allow local network access if prompted.
3. Pick different teams for a free-for-all or put two friends on one team for 2 vs 1. When all three names appear, the host selects **Start match**.

The launchers use `C:\Program Files\Epic Games\UE_5.8` and `/Users/Shared/Epic Games/UE_5.8`. For a custom location, set `UE_ROOT` to the directory containing `Engine` and run the launcher from that terminal. Use `.\Join-Windows.cmd --build-only` or `./Join-Mac.command --build-only` to compile without launching. If the host cannot be reached, check that everyone is on the same private network and the host's firewall permits the room's TCP port from that network. Keep the host open and use its current invite.

**Test status.** Two source-built Linux guests joined a packaged Linux host, played World Conquest and returned to the lobby. Native Windows and Mac builds and a match across all three operating systems still need verification.

### Models and terrain

The Linux package and source guests use the same 98 remade models. These include four factions’ vehicles and buildings, transport aircraft, landing craft and village scenery. Three Crossroads has orchards and farm plots. Hurtgen Forest has denser woodland that thins at roads and riverbanks. Git LFS supplies the ready-to-play assets, including simplified meshes for distant views. You can join a game without Blender or an import step. The [asset guide](unreal/Tools/models/README.md#native-blender-library) covers regeneration.

## Linux host and solo play

**Linux development build.** The package includes the Unreal client, the Rust server and a private host for World Conquest and three-player Conquest. From the unpacked package, run `./play.sh` to open the menu.

Run `./install-menu.sh` to add **Three Crossroads** to your applications menu. Run it again if you move the game. Use `./install-menu.sh --remove` to remove the shortcut.

- For local play, click a setting for the next choice or right-click for the previous one. Choose **Add AI player**, then **Start match**. Horde can start solo.
- Choose **World Conquest** for a campaign against AI on Huge (64 regions) or Massive (128 regions). Quick starts are `./play.sh world` and `./play.sh world massive`.
- Choose **Tutorial** or run `./play.sh tutorial` for the solo introduction. Switching between Tutorial and Skirmish restarts the game automatically. Other quick starts are `conquest`, `classic`, `assault`, `annihilation` and `horde`.
- Choose **Save match** during play. Reopen the same mode, choose **Load**, then **Resume**. The menu shows two saves per page. World also autosaves every two minutes of play. Tutorial and private Conquest have no saves.
- The launcher needs Bash 5.1+ and keeps data under `~/.local/share/three-crossroads-native` by default. The package includes the runtime for campaigns. Use `tc-client.sh` for an independently managed server.

### Private multiplayer

1. Open **Multiplayer** on the Linux host. The guest launchers open this screen directly. Everyone enters a distinct name.
2. The host chooses **Conquest** or **World Conquest**, leaves **3 players** selected (or chooses 2), and selects a shared LAN or private VPN address.
3. Choose **Host game**, then **Copy invite**. Send the same code privately to each guest. Guests select **Paste** and **Join game**.
4. Each player picks a faction. The host sets weather and map or world size. Three teams give a free-for-all. Give two players the same team to play 2 vs 1. Start when all seats are connected.
5. Keep the host running. Only the host can pause, restart or end the game. A disconnected guest can rejoin with the same invite and user folder. Closing the room ends the session for everyone.

To resume a campaign, the same host opens World Conquest with the same player count and invites everyone before choosing **Load**. Solo, two-player and three-player saves have separate lists. Returning guests with distinct, unchanged names can join in either order. If names changed or coincide, join in the original order. The host chooses **Resume** when everyone is ready.

The World Conquest report opens automatically after a win or draw. It shows the regions held by each team and the stats for each commander. Choose **Back to lobby** or press Escape. **Match report** reopens it until the next match.

Hosting requires `setpriv` from util-linux and `ip` from iproute2 to list network addresses. **This computer only** is for clients on one machine with separate `TC_USER_DIR` values. Solo World also uses `setpriv`. Private rooms use unencrypted TCP on one temporary port with no public listing or spectators. Use a trusted network and keep the invite private. Anyone with the invite and access to the host can take an open seat. Never forward the port to the public internet.

Shortcuts are `./play.sh host [world] [2|3] [PRIVATE_IP]` and `./play.sh join INVITE`. The default is three-player Conquest. The host needs no separate server installation. Three Islands is unavailable in three-player Conquest while a rendering issue is open.

To build a Linux package, use UE 5.8.3 and a full clone with the pinned submodule and Git LFS files. Run `unreal/Tools/ww2-ffi.sh build` to install the Linux Rust bridge. Build the server with `cargo +1.99.0 build --locked --release -p ww2-server` in the native Rust workspace (server revision `be3cbc57`). To reuse an existing server build, set `TC_PACKAGE_SERVER` to the absolute path to that executable. For the packaged host, provide npm and set `TC_WORLD_NODE` to the official Linux x64 Node 22 distribution’s `bin/node` with its license intact. Set `TC_PACKAGE_WORK` and `TC_PACKAGE_OUT` to dedicated build and output directories, then run `unreal/Tools/tc-package-linux.sh build`.

## Original milestones

- #1: the plan, the measured limits and the decision.
- #2: sim test, the hot path in Rust against Node at 400, 1,000 and 2,000 units.
- #3: Unreal test, a real map and 2,000 soldiers drawn from today's server, with the Rust core linked on Windows and Mac.

Diagrams of the whole plan: https://claude.ai/artifact/WVbpVy8k7zF7oQrYYp1UER

## Why

In ww2-rts, one battle's tick runs on one server thread. A heavy battle of about 400 units already uses 34 of its 50 ms at p95. The browser client draws, builds terrain and runs game logic on one main thread too. The goal is thousands of units per battle and, later, a public release. Details and sources are in #1 and `DESIGN.md`.

## How it fits together

| Part | Runs on | Language | Job |
| --- | --- | --- | --- |
| Rules core | both | Rust | The game rules: same seed, same match. No engine code. |
| `ww2-server` | the host | Rust | Runs battles, one thread per room, a battle's tick split across cores. |
| Game client | each player's PC | Unreal 5.8, C++ | Draws the world, HUD, effects and sound. Never decides outcomes. |

The Linux package links the rules core through a C interface. Source guests use the C++ fallback for local previews and reading match updates. The host determines outcomes. Three-player Conquest and World Conquest currently run on the pinned JavaScript simulation bundled with the Linux host. Solo skirmishes and two-player Conquest run on Rust.

## Layout

```
reference/ww2-rts/   the JavaScript game, pinned as a git submodule (read-only here)
rust/                Cargo workspace, pinned to Rust 1.99.0
  crates/core/       rules core: no engine, networking or file-system code
  crates/simtest/    loads harness states into the core and checks it against the JavaScript
  crates/server/     HTTP/WebSocket lobby, sessions and bounded trusted native matches
harness/             Node scripts that record fixtures from the reference game (run them with x64 Node)
unreal/              Unreal 5.8 project (created by #3), binary assets in Git LFS
DESIGN.md            decisions and measurements
PARITY.md            what the JavaScript prototype does, and how the native game is measured against it
docs/parity/         the inventory by area (modes, maps, combat, server, ...)
AGENTS.md            rules for agents working here
CHANGELOG.md         every change, in plain words
```

## Developer setup for the complete project

```
git clone --recurse-submodules https://github.com/axelmanosalvasmd/ww2-rts-native.git
# or, in an existing clone:
git submodule update --init
git lfs install --local
```

You need Rust (stable) for `rust/`, Node.js to run the reference game and its tests, Git LFS, and Unreal Engine 5.8 only for `unreal/`.

## Relation to ww2-rts

- ww2-rts stays the playable game until the native game replaces it, and gameplay changes keep landing there.
- `reference/ww2-rts` pins the ww2-rts commit the native game is measured against. That game is a prototype: `PARITY.md` lists what it does and how the native game carries it over, improves it or drops it. Moving the pin is its own commit, together with the port of whatever rules changed.
- The plan started as axelmanosalvasmd/ww2-rts#65.
