// Raw buttons [4:0] = start, up, down, left, right (active high).
module maze #(parameter STABLE=500000)(input clk, reset, input [4:0] buttons,
 output reg [1:0] state, level, output reg [4:0] x,y,
 input [4:0] scan_x,scan_y, output [7:0] scan_tile);
localparam START=0, PLAY=1, DONE=2;
function [7:0] tile;
 input [1:0] stage;
 input [4:0] tx,ty;
 reg [167:0] row;
 begin
   case ({stage,ty})
      0: row = "#####.###############";
      1: row = "#....E....###########";
      2: row = "#######.#.###########";
      3: row = "#.......#.###########";
      4: row = "#.#######.###########";
      5: row = "#...#...#.###########";
      6: row = "#.#.#.#.#.###########";
      7: row = "#M#.#.#.#.###########";
      8: row = "#.#.###.#.###########";
      9: row = "#.#...#...###########";
      10: row = "#####.###############";
      32: row = "#####################";
      33: row = "#.....#E....#.#######";
      34: row = "###.#.#.###.#.#######";
      35: row = "#...#.#...#...#######";
      36: row = "#.###.###.###########";
      37: row = "#.#.#...#.....#######";
      38: row = "#.#.###.#.###.#######";
      39: row = "#.#...#.#.#...#######";
      40: row = "#.#.###.#.#.#.#######";
      41: row = "#.#...#.#.#.#M#######";
      42: row = "#.###.#.###.#########";
      43: row = "#...#.....#...#######";
      44: row = "#.#.#####.###.#######";
      45: row = "#M#.....#.....#######";
      46: row = "#####################";
      64: row = "#####################";
      65: row = "#...#..M.E..........#";
      66: row = "#.#.###############.#";
      67: row = "#.#.......#.......#.#";
      68: row = "#.#######.#.#####.#.#";
      69: row = "#.#.....#...#M#...#.#";
      70: row = "#.###.#######.#.###.#";
      71: row = "#...#...........#...#";
      72: row = "###.#########.#####.#";
      73: row = "#...#...#...#.......#";
      74: row = "#.###.#.#.#.#######.#";
      75: row = "#.#...#.#.#...#.#...#";
      76: row = "#.#.###.#.###.#.#.###";
      77: row = "#.#...#...#...#.#...#";
      78: row = "#.###.#####.###.###.#";
      79: row = "#...#.#...#.#...#...#";
      80: row = "#.#.#.#.#.#.###.#.###";
      81: row = "#.#.#.#.#.#...#.#...#";
      82: row = "#.#.#.#.#.###.#.###.#";
      83: row = "#.#....M#.#...#.....#";
      84: row = "#####################";
     default: row = "#####################";
   endcase
   tile = tx<21 ? row[(20-tx)*8 +: 8] : "#";
 end
endfunction
assign scan_tile=tile(level,scan_x,scan_y);
reg [4:0] sync1,sync2,stable,press;
genvar i;
generate for(i=0;i<5;i=i+1) begin: filter
 reg [$clog2(STABLE+1)-1:0] count;
 always @(posedge clk) begin
   press[i]<=0;
   if(reset) begin count<=0; stable[i]<=0; end
   else if(sync2[i]==stable[i]) count<=0;
   else if(count==STABLE-1) begin
     stable[i]<=sync2[i]; press[i]<=sync2[i]; count<=0;
   end else count<=count+1'b1;
 end
end endgenerate
always @(posedge clk) begin
 if(reset) begin sync1<=0; sync2<=0; end
 else begin sync1<=buttons; sync2<=sync1; end
end
reg [4:0] nx,ny,mx,my;
always @* begin
 nx=x; ny=y; mx=x; my=y;
 case(press[3:0])
  1: begin mx=x+1; nx=x+2; end 2: begin mx=x-1; nx=x-2; end 4: begin my=y+1; ny=y+2; end 8: begin my=y-1; ny=y-2; end
 endcase
end
wire [7:0] next_tile=tile(level,nx,ny);
always @(posedge clk) begin
 if(reset) begin state<=START; level<=0; x<=5; y<=9; end
 else case(state)
  START,DONE: if(press[4]) begin state<=PLAY; level<=0; x<=5; y<=9; end
  PLAY: if(tile(level,mx,my)==".") begin
   if(next_tile=="M") begin
    level<=0; x<=5; y<=9;
   end else if(next_tile=="E") begin
   if(level==2) state<=DONE; else level<=level+1'b1;
   if(level==0) begin x<=7; y<=13; end else begin x<=11; y<=19; end
  end else if(next_tile==".") begin x<=nx; y<=ny; end
 end
 endcase
end
endmodule
