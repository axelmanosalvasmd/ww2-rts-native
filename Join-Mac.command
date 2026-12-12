#!/bin/bash
set -eu
cd "$(dirname "$0")"
# Finder may start Terminal without Homebrew on the search path.
export PATH="$PATH:/opt/homebrew/bin:/usr/local/bin"
UE_ROOT="${UE_ROOT:-/Users/Shared/Epic Games/UE_5.9}"
build="$UE_ROOT/Engine/Build/BatchFiles/Mac/Build.sh"
editor="$UE_ROOT/Engine/Binaries/Mac/UnrealEditor.app/Contents/MacOS/UnrealEditor"
project="$PWD/unreal/ThreeCrossroads.uproject"
if [[ ! -x "$build" || ! -x "$editor" ]]; then
    echo "Install Unreal Engine 5.9 or set UE_ROOT to the folder containing Engine." >&2
    exit 1
fi

echo "Checking Three Crossroads content..."
if ! git lfs pull --include="unreal/Content/**" || [[ ! -s unreal/Content/Models/Motion/FarFigures.bin ]]; then
    echo "Use a Git clone with Git LFS installed. Check repository access and run git lfs pull." >&2
    exit 1
fi
unset TC_TOKEN TC_REQUIRE_WW2_FFI
echo "Building the Unreal guest. The first build takes longer."
# Build.sh exits 0 when UnrealBuildTool itself crashes (it maps exit codes 2, 254 and 255 to 0),
# so trust UnrealBuildTool's own result line instead.
log="$(mktemp -t tc-build)"
"$build" ThreeCrossroadsEditor Mac Development -Project="$project" -WaitMutex -DisableUnity -NoHotReload | tee "$log"
if ! grep -q '^Result: Succeeded' "$log"; then
    rm -f "$log"
    echo "The build failed. See the messages above." >&2
    exit 1
fi
rm -f "$log"
if [[ "${1:-}" == --build-only ]]; then exit 0; fi
exec "$editor" "$project" -game -TCGuest -nosplash "-ini:EditorPerProjectUserSettings:[/Script/ModelContextProtocol.ModelContextProtocolSettings]:bAutoStartServer=False"
