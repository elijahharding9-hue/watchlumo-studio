#!/usr/bin/env bash
# Recreates the WatchLumo engine layout in a fresh Claude workspace. Run from the repo root: bash setup.sh
set -e
R=$(cd "$(dirname "$0")" && pwd)
mkdir -p /home/claude/v3 /home/claude/pigeon /home/claude/space
cp "$R"/engine/*.py /home/claude/v3/
cp "$R"/engine/lib/sfx.py /home/claude/pigeon/
cp "$R"/engine/lib/glass.py /home/claude/space/
for f in "$R"/engine/words/v*.json; do n=$(basename "$f" .json); mkdir -p /home/claude/$n; cp "$f" /home/claude/$n/words.json; done
FD=/usr/share/fonts/truetype/google-fonts; mkdir -p $FD
[ -f $FD/Poppins-Bold.ttf ] || cp "$R"/fonts/Poppins-Bold.ttf $FD/
[ -f $FD/Poppins-ExtraBold.ttf ] || cp "$R"/fonts/Poppins-Bold.ttf $FD/Poppins-ExtraBold.ttf
python3 -c "import numpy, PIL, scipy, pocketsphinx" 2>/dev/null || pip install --break-system-packages -q numpy pillow scipy pocketsphinx
which ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
python3 -c "import sys; sys.path.insert(0,'/home/claude/v3'); import eng; print('engine ok')"
