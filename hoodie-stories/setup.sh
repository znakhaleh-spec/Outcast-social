#!/bin/bash
# setup.sh <work dir>: free tools only. Blender 5.3.1 as a Python package, and the Qwen3-TTS voice (Apache 2.0). About 10 GB, a few minutes.
W=$1; mkdir -p "$W" && cd "$W" || exit 1
( [ -x bl/bin/python ] || { python3 -m venv bl && bl/bin/pip install -q bpy==5.3.1 numpy; } ) &
( [ -x tts/bin/python ] || { python3 -m venv tts && tts/bin/pip install -q torch torchaudio --index-url https://download.pytorch.org/whl/cpu && tts/bin/pip install -q qwen-tts soundfile faster-whisper; }
  tts/bin/python -c "from huggingface_hub import snapshot_download as d; d('Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice', local_dir='voice')" ) & wait
bl/bin/python -c "import bpy" && [ -s voice/config.json ] && echo "setup ok"
