#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 ../check_web.py
python3 play.py --test
python3 check_path.py .
iverilog -g2012 -s timing -o timing.vvp timing.sv maze.v
vvp timing.vvp
if [[ "${1:-}" == "--video" ]]; then
  iverilog -g2012 -s video -o video.vvp video.sv DevelopmentBoard.v maze.v
  vvp video.vvp
  python3 export.py
fi
