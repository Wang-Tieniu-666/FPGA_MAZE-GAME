#!/bin/bash
set -eu
cd "$(dirname "$0")"
src="$PWD"
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
verilator --cc --exe --build -j 2 -O3 --Wno-fatal --top-module DevelopmentBoard --Mdir "$build" -CFLAGS "$(sdl2-config --cflags)" -LDFLAGS "$(sdl2-config --libs)" DevelopmentBoard.v maze.v "$src/simulator.cpp"
"$build/VDevelopmentBoard"
