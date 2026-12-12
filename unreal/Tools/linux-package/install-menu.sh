#!/usr/bin/env bash
# Register this unpacked build with the current user's application launcher.
set -euo pipefail
root=$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")
apps=${XDG_DATA_HOME:-$HOME/.local/share}/applications
entry="$apps/three-crossroads.desktop"
marker=X-ThreeCrossroads-Launcher=true
if [[ -L "$entry" || -e "$entry" ]] && ! { [[ -f "$entry" && ! -L "$entry" ]] && grep -Fqx "$marker" "$entry"; }; then
	echo "Keeping the existing launcher at $entry" >&2
	exit 1
fi
case ${1:-} in
	--remove) rm -f -- "$entry"; exit 0 ;;
	'') ;;
	*) echo 'Usage: ./install-menu.sh [--remove]' >&2; exit 2 ;;
esac
[[ -x "$root/play.sh" && -f "$root/three-crossroads.svg" ]] || { echo 'Unpack the entire game first.' >&2; exit 1; }
[[ "$root" != *$'\n'* && "$root" != *$'\r'* ]] || { echo 'The game folder name contains a line break.' >&2; exit 1; }
# Some launchers check the executable before expanding percent escapes.
# Pass the path as a single argument to Bash, accounting for both escapes.
exe=$(printf '%s' "$root/play.sh" | sed 's/[\\"$`]/\\&/g; s/\\/\\\\/g; s/%/%%/g')
icon=$(printf '%s' "$root/three-crossroads.svg" | sed 's/\\/\\\\/g')
mkdir -p "$apps"
cat >"$entry" <<EOF
[Desktop Entry]
Type=Application
Name=Three Crossroads
Comment=Play a skirmish, host a private match or continue World Conquest
Comment[es]=Juega una escaramuza, crea una sala privada o continúa Conquista mundial
Exec=/usr/bin/bash "$exe"
Icon=$icon
Terminal=false
Categories=Game;StrategyGame;
Keywords=RTS;multiplayer;World Conquest;
$marker
EOF
echo "Three Crossroads is available in your applications menu."
