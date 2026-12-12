#!/usr/bin/env bash
set -euo pipefail
umask 077

here=$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")
room=${TC_ROOM:-native1}
seed=${TC_SEED:-$SRANDOM}

# Only addresses assigned to an active local interface. Keep loopback as the last,
# explicit choice for clients on one computer. Never bind all interfaces.
private_addresses() {
	if command -v ip >/dev/null; then
		ip -o -4 address show up scope global | awk '
			$2 ~ /^(docker[0-9]+|veth|br-[[:xdigit:]]{12}|virbr[0-9]+|podman[0-9]+)/ { next }
			{ split($4,cidr,"/"); split(cidr[1],a,".") }
			a[1]==10 || (a[1]==172 && a[2]>=16 && a[2]<=31) || (a[1]==192 && a[2]==168) ||
				(a[1]==100 && a[2]>=64 && a[2]<=127) { if (!seen[cidr[1]]++) print cidr[1] }
		'
	fi
	echo 127.0.0.1
}

# Started by the Host button. Keep the same PID through exec, so the game
# owns the listener and a crashed client cannot strand it on the network.
if [[ ${1:-} == --serve-private || ${1:-} == --serve-world || ${1:-} == --serve-world-solo ||
	${1:-} == --serve-world-trio || ${1:-} == --serve-conquest-trio ]]; then
	[[ $# == 3 && -d ${TC_PRIVATE_RUN:-} && $3 =~ ^[a-f0-9]{12}$ && $seed =~ ^[0-9]+$ ]] || exit 2
	private_addresses | grep -Fx -- "$2" >/dev/null || exit 2
	cd "$TC_PRIVATE_RUN"
	unset WW2_STATIC_ROOT WW2_AUTHORED_MAPS_DIR WW2_SHARDS EDIT_PASSWORD TC_TOKEN WW2_DIAG WW2_TICKLOG
	if [[ $1 != --serve-private ]]; then
		case $1 in
			--serve-world-solo) [[ $2 == 127.0.0.1 ]] || exit 2; kind=solo ;;
			--serve-world) kind=duo ;;
			--serve-world-trio) kind=trio ;;
			--serve-conquest-trio) kind=conquest3 ;;
		esac
		unset NODE_OPTIONS NODE_PATH WW2_SHARD
		export SAVES_DIR="$TC_USER_DIR/world-saves"
		exec setpriv --pdeathsig TERM "$here/World/node" "$here/World/world-host.mjs" "$2" "$3" "$kind" \
			"${TC_WORLD_SIZE:-huge}" 3>"$3.log" >"$3.console" 2>&1
	fi
	export SAVES_DIR="$TC_PRIVATE_RUN/online" MAX_ROOMS=1 PUBLIC_URL="tc1://owner-r1/$3"
	exec setpriv --pdeathsig TERM "$here/ww2-server" --bind "$2:0" --trusted-room "$3" \
		--seed "$seed" --trusted-profile owner-r1 >"$3.log" 2>&1
fi

unset TC_PRIVATE_ACTION TC_PRIVATE_TARGET TC_PRIVATE_LAUNCHER TC_PRIVATE_RUN TC_PRIVATE_ADDRESSES TC_PRIVATE_SEATS
export TC_WORLD_SIZE=huge
if [[ -n ${TC_SEED:-} ]]; then export TC_WORLD_SEED="$TC_SEED"; else unset TC_WORLD_SEED; fi
mode=conquest
start=(-TCHostStart=1)
profile=(--trusted-room "$room" --seed "$seed" --trusted-profile prototype)
case ${1:-} in
	--lobby) start=(); shift ;;
	host)
		start=(); shift
		export TC_PRIVATE_ACTION=host
		if [[ ${1:-} == world ]]; then export TC_PRIVATE_ACTION=host-world; shift; fi
		if [[ ${1:-} == 2 || ${1:-} == 3 ]]; then export TC_PRIVATE_SEATS="$1"; shift; fi
		if [[ -n ${1:-} && $1 != -- ]]; then
			private_addresses | grep -Fx -- "$1" >/dev/null || { echo 'Choose a local LAN or private VPN address.' >&2; exit 2; }
			export TC_PRIVATE_TARGET="$1"; shift
		fi
		;;
	join)
		[[ -n ${2:-} && $2 != -- ]] || { echo 'Usage: play.sh join INVITE' >&2; exit 2; }
		start=(); export TC_PRIVATE_ACTION=join TC_PRIVATE_TARGET="$2"; shift 2 ;;
	world)
		mode=world; shift
		export TC_PRIVATE_ACTION=world
		if [[ ${1:-} == huge || ${1:-} == massive ]]; then export TC_WORLD_SIZE="$1"; shift; fi
		if [[ ${1:-} == --lobby ]]; then start=(); shift; fi
		;;
	horde) mode=horde; start=(-TCHostStart=0); shift ;;
	tutorial) mode=tutorial; start=(-TCTutorial); profile=(); shift ;;
	conquest|annihilation|classic|assault) mode=$1; shift ;;
	--|'') start=() ;;
	*) echo 'Usage: play.sh [--lobby|host [world] [2|3] [PRIVATE_IP]|join INVITE|world [huge|massive] [--lobby]|tutorial|conquest|annihilation|classic|assault|horde] [-- Unreal options]' >&2; exit 2 ;;
esac
if [[ ${1:-} == -- ]]; then shift; fi
[[ -x "$here/ww2-server" ]] || { echo 'Missing packaged ww2-server.' >&2; exit 1; }
[[ "$room" =~ ^[A-Za-z0-9]{3,12}$ && "$seed" =~ ^[0-9]+$ ]] || { echo 'Invalid TC_ROOM or TC_SEED.' >&2; exit 2; }
export TC_USER_DIR=${TC_USER_DIR:-${XDG_DATA_HOME:-$HOME/.local/share}/three-crossroads-native}
mkdir -p "$TC_USER_DIR"
TC_USER_DIR=$(realpath "$TC_USER_DIR")
run=$(mktemp -d "$TC_USER_DIR/skirmish.XXXXXXXX")
server= client=
cleanup() {
	for pid in "$client" "$server"; do
		if [[ -n "$pid" ]]; then
			kill "$pid" 2>/dev/null || true
			wait "$pid" 2>/dev/null || true
		fi
	done
	rm -rf -- "$run"
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM HUP
unset TC_OWNER_R1_APPROVED_URL TC_R1_QUALIFICATION TC_R1_INBOX TC_TOKEN
if [[ $mode != tutorial ]]; then
	export TC_PRIVATE_RUN="$run" TC_SEED="$seed"
	TC_PRIVATE_ADDRESSES=$(private_addresses)
	export TC_PRIVATE_ADDRESSES
	if command -v setpriv >/dev/null; then export TC_PRIVATE_LAUNCHER="$here/play.sh"; fi
fi
(
	cd "$run"
	unset WW2_STATIC_ROOT WW2_AUTHORED_MAPS_DIR WW2_SHARDS PUBLIC_URL EDIT_PASSWORD
	export SAVES_DIR="$TC_USER_DIR/saves" MAX_ROOMS=1
	exec "$here/ww2-server" --bind 127.0.0.1:0 "${profile[@]}"
) >"$run/server.log" 2>&1 &
server=$!
for attempt in {1..100}; do
	if grep -q '^LISTENING ' "$run/server.log" || ! kill -0 "$server" 2>/dev/null; then break; fi
	sleep 0.05
done
if ! read -r banner address <"$run/server.log" || [[ "$banner" != LISTENING || ! "$address" =~ ^http://127\.0\.0\.1:[0-9]+$ ]]; then
	echo 'Local server failed to start.' >&2
	cat "$run/server.log" >&2
	exit 1
fi
export TC_LOCAL_SKIRMISH_URL="${address/http:/ws:}/ws"
"$here/tc-client.sh" --server "$TC_LOCAL_SKIRMISH_URL" --room "$room" -- -TCTokenFile="$run/seat" "${start[@]}" -TCHostMode="$mode" "$@" &
client=$!
status=0
wait -n -p finished "$server" "$client" || status=$?
if [[ ${finished:-} == "$server" ]]; then
	server=
	echo 'Local server stopped unexpectedly.' >&2
	tail -n 10 "$run/server.log" >&2
	exit 1
fi
client=
# The local lobby can switch profiles. Close the previous server and discard its seat first.
if [[ $status == 41 && $mode != tutorial ]] || [[ $status == 42 && $mode == tutorial ]]; then
	next=--lobby
	if [[ $status == 41 ]]; then next=tutorial; fi
	cleanup
	server=
	trap - EXIT
	exec "$here/play.sh" "$next" -- "$@"
fi
exit "$status"
