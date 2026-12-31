# Three-Level FPGA Maze · EIE330 Group 17

[Play online](https://maze17-play-eie330.shadypine72.chatgpt.site/) · [中文使用说明](README.zh-CN.md)

A three-stage Verilog maze with a START / PLAY / DONE state machine, synchronized and debounced inputs, VGA graphics and active-low LEDs. The shortest safe routes take 10, 32 and 64 moves. A wall blocks a step. A monster sends the player back to Level 1.

![Level 2 captured from the simulated VGA output](docs/two.png)

## Play

* **Standalone demo** — Open index.html directly. Press Enter, then use the arrows. On touch screens use Start and the direction buttons. This version uses JavaScript and can run offline.
* **Verilog with a browser front end** — Run python3 Maze/play.py. Leave the terminal open while playing. The local server starts the Icarus simulation and opens Maze/game.html. Stop it with Ctrl+C.
* **VGA and LED simulator** — Run bash Maze/run-vga.sh in a graphical Linux session. Tap a direction to start, release it and press again to move. B2/B3/B4/B5 map to Up/Down/Left/Right. Use RESET after winning. Q or Escape closes the simulator.

## Build and verify on Ubuntu

From the repository root, install the components you need. Python scripts use the standard library. Leave assertions enabled.

    sudo apt update
    sudo apt install python3 iverilog gtkwave verilator build-essential libsdl2-dev
    python3 check_web.py
    bash Maze/test.sh

The test script checks map parity, runs play.py --test, replays the VCD, checks that both outside columns are essential in Level 2, then runs timing.sv. Use the following for a longer run that also captures nine VGA frames and exports PNGs.

    bash Maze/test.sh --video
    cd Maze
    gtkwave -r viewer.rc timing.vcd hit3.gtkw

![Level 3 monster contact in GTKWave](docs/hit3.png)

At 26,730 ns the internal level drops from 2 to 0. The x coordinate stays at 5 because the first spawn is also in column 5. Check y and level to see the restart.

## Source guide

| File under Maze/ | Purpose |
|---|---|
| maze.v | Map ROM, button filters, FSM, midpoint and target lookup, collisions and exits |
| DevelopmentBoard.v | Board pins, VGA counters, RGB565 sprites and LEDs |
| simulator.cpp, run-vga.sh | SDL2 simulator and Verilator build script |
| bridge.sv, play.py, game.html | Interactive RTL simulation and scripted game regression |
| audit.py, check_path.py | Shortest paths, register replay and Level 2 side-exclusion tests |
| timing.sv, viewer.rc, *.gtkw | Continuous 20 ns clock test and 14 waveform views |
| video.sv, export.py | Capture active VGA pixels and convert RGB565 to PNG |
| level2.py, redesign.py | Recreate the final second and third maps and compare them with maze.v without rewriting source |

Run the two map generators with Python 3 from the repository root, for example python3 Maze/level2.py. Level 1 is defined directly in maze.v. If you edit the maps, update the static rows in index.html and the scripted routes in the testbenches and play.py.

The board wrapper overrides STABLE to 50,000. Automated benches use 3 samples. The bridge pauses its clock to scan the map, so use timing.vcd for elapsed time and maze.vcd for regression event order. Generated traces, raw frames and build files are omitted from version control. This is a simulation project. Physical deployment needs board-specific pin assignments, clock constraints and hardware validation.

## Sharing

The SDL2 harness is adapted from the course simulator. Check redistribution permissions for course materials and team approval before making a repository public. No license is assigned here. For a static demo, publish the root index.html. The Python/Verilog backend requires a local runtime.
