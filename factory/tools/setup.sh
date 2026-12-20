#!/usr/bin/env bash
# One-time setup in a fresh cloud session. Free tools only. Safe to run twice.
set -e
cd "$(dirname "$0")/../.."
python3 -m pip install -q numpy pillow opencv-python-headless imageio-ffmpeg kokoro-onnx soundfile 2>/dev/null \
  || python3 -m pip install -q --break-system-packages numpy pillow opencv-python-headless imageio-ffmpeg kokoro-onnx soundfile
M="${KOKORO_DIR:-$HOME/.cache/kokoro}"; mkdir -p "$M"
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "$M/$f" ] || curl -sSfL -o "$M/$f" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
done
echo "setup ok"
