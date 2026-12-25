#!/bin/sh
# Prepares the tools' own Python in ~/.cache/karsten-audio. Nothing is installed anywhere else. Safe to run again.
# Set KARSTEN_AUDIO_HOME to keep it somewhere else. The tools take about 1 GB. The models take about 2 GB more and download on first use.
set -e
here=$(cd "$(dirname "$0")" && pwd)
home=${KARSTEN_AUDIO_HOME:-$HOME/.cache/karsten-audio}
mkdir -p "$home"

for tool in ffmpeg ffprobe; do
  command -v $tool >/dev/null || { echo "$tool is missing. On a Mac: brew install ffmpeg"; exit 1; }
done

# Some Macs have a wrapper called uv that does not work, so take the first one that does.
uv=""
for candidate in /opt/homebrew/bin/uv /usr/local/bin/uv "$(command -v uv || true)"; do
  if [ -n "$candidate" ] && "$candidate" --version >/dev/null 2>&1; then uv=$candidate; break; fi
done

if [ -n "$uv" ]; then
  [ -x "$home/venv/bin/python" ] || "$uv" venv --quiet --python 3.11 "$home/venv"
  "$uv" pip install --quiet --python "$home/venv/bin/python" -r "$here/requirements.txt"
else
  [ -x "$home/venv/bin/python" ] || python3 -m venv "$home/venv"
  "$home/venv/bin/python" -m pip install --quiet -r "$here/requirements.txt"
fi

"$home/venv/bin/python" - <<'PY'
import torch, torchaudio, scipy, soundfile, PIL, onnxruntime, audiobox_aesthetics, distillmos
from inworld import voice_isolation
device = "NVIDIA GPU" if torch.cuda.is_available() else "Apple GPU" if torch.backends.mps.is_available() else "CPU"
print("Ready. The models will run on the", device + ".")
PY
