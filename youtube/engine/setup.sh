#!/bin/bash
# setup.sh <work dir>: free tools only. Voice: Kokoro (Apache 2.0). 3D: three.js (MIT). Characters: Roblox's own creator reference model.
E=$(cd "$(dirname "$0")" && pwd); W=$1; mkdir -p "$W" && cd "$W" || exit 1; K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
( [ -d venv ] || python3 -m venv venv; venv/bin/pip install -q numpy scipy kokoro-onnx faster-whisper pyworld "setuptools<81" 2>&1 | grep -iv notice ) &
( [ -f package.json ] || echo '{"private":true}' > package.json; npm i --silent --no-audit --no-fund three@0.188.0 esbuild ) &
( [ -s kokoro.onnx ] || curl -sfL --retry 4 -o kokoro.onnx $K/kokoro-v1.0.int8.onnx ) & ( [ -s voices.bin ] || curl -sfL --retry 4 -o voices.bin $K/voices-v1.0.bin ) &
( [ $(stat -c%s blocky.fbx 2>/dev/null || echo 0) -gt 1000000 ] || curl -sfL --retry 4 -o blocky.fbx https://media.githubusercontent.com/media/Roblox/creator-docs/main/content/en-us/assets/avatar/dynamic-heads/reference-files/BlockyCharacter.fbx ) & wait
[ -s char.json ] || node "$E/prep.js" "$W"
for f in venv/bin/python node_modules/three node_modules/.bin/esbuild kokoro.onnx voices.bin char.json; do [ -e $f ] || { echo "MISSING $f"; exit 1; }; done; echo "setup ok"
