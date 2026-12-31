# 第 17 组三关 FPGA 迷宫

## 直接试玩

解压后双击根目录的 index.html 即可离线游玩。按 Enter 或点 Start 开始，方向键或屏幕按钮移动。黄色小人需要到达绿色出口，撞墙停在原地，碰到红色怪兽回到第一关。第三关结束后可重新开始。

## 在 Ubuntu 虚拟机复现实验

在解压后的项目根目录打开终端。首次使用时安装依赖。

    sudo apt update
    sudo apt install python3 iverilog gtkwave verilator build-essential libsdl2-dev

以下命令分别运行，各自从项目根目录开始。

| 命令 | 功能 |
|---|---|
| bash Maze/run-vga.sh | 运行课程风格的 VGA 和 LED 模拟器，需要图形桌面。方向键开始，松开再按移动，RESET 回标题，Q 或 Esc 退出 |
| python3 Maze/play.py | 由 Icarus Verilog 执行游戏逻辑，在浏览器操作，Ctrl+C 停止。请勿单独打开 Maze/game.html |
| bash Maze/test.sh | 检查网页版地图、三关通关与怪兽、消抖、第二关左右路径和时序 |
| bash Maze/test.sh --video | 在上述测试后额外生成九帧 RGB565 数据及 PNG，耗时较长 |
| python3 Maze/level2.py | 再生成第二关并比对源码，不写回地图 |
| python3 Maze/redesign.py | 再生成第三关并比对源码，不写回地图 |

测试结束后，在 Maze 目录中运行以下命令查看第三关碰怪的波形。其他场景可换成同目录下对应的 .gtkw 文件。

    cd Maze
    gtkwave -r viewer.rc timing.vcd hit3.gtkw

maze.vcd 用于回放游戏状态，timing.vcd 用于读波形时间。两种仿真时钟运行方式不同。根目录的网页版以 JavaScript 实现规则，报告中的测量应使用 Verilog 仿真。源文件对照表见英文 README。

## 上传 GitHub

解压后将包含 README.md、index.html、Maze 和 docs 的目录作为仓库根目录。保留 .gitignore 和 .gitattributes。GitHub Pages 可使用根目录的静态网页。课程模拟器代码的公开转载权限及小组公开提交要求请在发布前确认，未确认时可先用私有仓库。工程不包含实体开发板的引脚约束或烧录文件。
