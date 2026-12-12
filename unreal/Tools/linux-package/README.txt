Three Crossroads native client: Linux x86_64 Development package
================================================================

Run ./play.sh to choose a map, add an AI player, set difficulty and start a local match.
Run ./install-menu.sh to add Three Crossroads to your applications menu. Run it
again if you move the game. Use ./install-menu.sh --remove to remove the shortcut.
Run ./play.sh conquest to jump straight into Conquest against the built-in Rust AI.
Other quick starts: ./play.sh classic, ./play.sh annihilation, ./play.sh assault, ./play.sh horde.
Choose Tutorial or run ./play.sh tutorial for the solo introduction. Switching restarts the game automatically.
Save from the match menu. Run ./play.sh --lobby to load a save, then Resume. The tutorial is not saved.
Saves belong to the room (TC_ROOM, default native1) and live in the user folder under saves/.
The solo server runs on this computer only and exits with the client. No Node or Unreal installation
is needed. This is a Development build. Local play requires Bash 5.1 or newer.

World Conquest
--------------
Choose World Conquest in the skirmish menu for a solo campaign. Choose Huge
(64 regions) or Massive (128), add an AI player, then start. Run ./play.sh world
or ./play.sh world massive to start immediately. Add --lobby to open setup.
Scout the map, capture regions with infantry and build on your territory.
Hold 60% of the regions or outlast your rivals. There is no time limit.
The final report shows regions held by each side and each commander's
statistics. Press Escape or Back to lobby to return to setup. You can reopen
the report until the next match.

Save from the match menu. The host also saves automatically every two minutes
of play. Reopen World Conquest, choose Load, then Resume. For a multiplayer
save, host another World Conquest room with the same number of players and
wait until everyone has joined. Use distinct names and keep them the same.
If a guest name changes or the names match each other, join in the original
order. Solo, two-player and three-player saves have separate lists in the
host's world-saves/ folder. Solo campaigns require setpriv from util-linux.

Private multiplayer
-------------------
1. Everyone runs ./play.sh from the same Linux build and chooses Multiplayer.
2. Enter your name. The host chooses Conquest or World Conquest, 3 players
   (default) or 2, and a LAN or VPN address that everyone can reach.
3. Choose Host game, then Copy invite. Send the same code privately to both
   guests for three players. Each guest chooses Paste and Join game.
   Ctrl+V and Enter work too.
4. Each person chooses a faction. The host chooses a map or world size and
   weather. In a three-player game, leave everyone on different teams for
   free-for-all or click a team to put two players together for 2 vs 1.
5. When everyone is connected, the host can start, pause, restart or end
   the match. Keep the host running. Closing the room ends it for everyone.
   A guest can rejoin with the original invite and user folder.

Hosting uses setpriv (util-linux) and ip (iproute2) to find network addresses.
Use a trusted LAN or private VPN only. The connection uses unencrypted TCP
on one temporary port. Do not forward it to the internet. If the room cannot
be reached, check the selected address and your network's firewall. The
launcher never changes firewall settings. This computer only is for clients
on one machine. Use a different TC_USER_DIR per player in that case. Rooms
have no spectators, AI or public listing. Private Conquest has no saves.

Quick starts
    ./play.sh host                      Three-player Conquest
    ./play.sh host world                Three-player World Conquest
    ./play.sh host world 2              Two-player World Conquest
    ./play.sh host 2                    Two-player Conquest
    ./play.sh join INVITE               Join or reconnect

Append a local private IPv4 address to a host command to choose an interface.

What it needs
-------------
- Linux x86_64 with a Vulkan driver for the GPU, for a window or offscreen rendering. The system Vulkan loader
  (libvulkan.so.1) is used when present, else the one in Linux/Engine/Binaries/ThirdParty/Vulkan. With -nullrhi
  (after --) it draws nothing and needs neither.
- Only for tc-client.sh: a separate game server. The pinned JavaScript reference backend (reference/ww2-rts at the commit in
  BUILD-INFO.txt) supports the reference modes. In a ww2-rts-native checkout:

      unreal/Tools/tc-local.sh serve     # an isolated copy of the pinned server on a free 127.0.0.1 port
      unreal/Tools/tc-local.sh status    # prints its ws:// URL

  The Rust executable also supports the approved trusted private R1 profile. Use its committed launch command
  in rust/crates/server/README.md. That profile allows exactly two human commanders on teams 0/1, Conquest/Default,
  Standard army, Sandbox off and temporary logistics off. AI, spectators and other modes remain refused there.

Start
-----
      ./tc-client.sh --server ws://127.0.0.1:PORT/ws --room native1 --seat host -- -windowed -ResX=1600 -ResY=900
      ./tc-client.sh --server ws://127.0.0.1:PORT/ws --room native1 --seat guest     # a second player
      ./tc-client.sh --server ws://127.0.0.1:PORT/ws --room native1 --spectate       # reference server only
      ./tc-client.sh --server ws://127.0.0.1:PORT/ws --check                         # check only, start nothing

tc-client.sh checks the machine (architecture, shared libraries, Vulkan loader, display) and that the server answers,
and stops with a plain message when something is missing. Settings, seat tokens (owner-only), logs and screenshots go
to ~/.local/share/three-crossroads-native (--user-dir or TC_USER_DIR to change it), never into this folder.

The seat token is the seat's key: it never goes on the command line. -TCToken= is refused.

What is inside
--------------
- Linux/                       Unreal's staged game: ThreeCrossroads.sh, Engine/, ThreeCrossroads/ (the executable and
                               the cooked content in Content/Paks)
- play.sh                      the skirmish and private multiplayer launcher
- ww2-server                   the bundled Rust game server
- World/                       pinned rules for World and three-player Conquest, Node and ws
- tc-client.sh                 the client launcher for connecting to another server
- install-menu.sh              adds or removes this user's applications menu shortcut
- three-crossroads.svg         menu icon
- BUILD-INFO.txt               engine, toolchain, source digest, reference commit, the linked Rust core (ww2-ffi STAMP)
- SHA256SUMS                   every file's hash
- Manifest_*Files_Linux.txt    Unreal's staging lists: every file in the paks (UFS) and beside them (NonUFS)

The Rust core (ww2-ffi, C ABI 2) supplies formation spots and the default recipient-unit decoder. C++ still reads
row tails, HUD, cells and fog and supplies interim rules queries (see DESIGN.md). The exact FFI revision and file
hashes are in BUILD-INFO.txt. Windows and Mac packages are not built yet.
