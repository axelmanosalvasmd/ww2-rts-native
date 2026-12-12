#!/usr/bin/env bash
# Package the pinned World Conquest simulation without the web client or editor.
set -euo pipefail
here=$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")
ref="$here/../../reference/ww2-rts"
out=${1:?expected an empty World destination}
work=${2:?expected a package work directory}
pin=e4e579a838aabae3b1d9dadbc17a0a87147bc52d
[[ "$(git -C "$ref" rev-parse HEAD)" == "$pin" ]] || { echo "Unexpected World reference revision" >&2; exit 1; }
[[ ! -e "$out" ]] || { echo "World destination must be new" >&2; exit 1; }
runtime=${TC_WORLD_NODE:-$(command -v node)}
runtime=$(readlink -f "$runtime")
license=$(dirname "$runtime")/../LICENSE
[[ -f "$license" && "$("$runtime" -p "process.platform + '/' + process.arch + '/' + process.versions.node.split('.')[0]")" == linux/x64/22 ]] ||
	{ echo "Set TC_WORLD_NODE to the official Node 22 Linux x64 distribution's bin/node with its LICENSE" >&2; exit 1; }
mkdir -p "$out/node_modules" "$work/world-deps"
git -C "$ref" archive "$pin" -- server.js server shared tickmeter.js maps package.json package-lock.json |
	tar -xf - -C "$out"
cp "$out/package.json" "$out/package-lock.json" "$work/world-deps/"
(cd "$work/world-deps" && npm ci --ignore-scripts --no-audit --no-fund --prefer-offline --cache="$work/npm-cache")
cp -a "$work/world-deps/node_modules/ws" "$out/node_modules/ws"
install -m 755 "$runtime" "$out/node"
install -m 644 "$license" "$out/LICENSE-Node.txt"
install -m 644 "$here/linux-package/world-host.mjs" "$out/world-host.mjs"
"$out/node" --check "$out/world-host.mjs"
