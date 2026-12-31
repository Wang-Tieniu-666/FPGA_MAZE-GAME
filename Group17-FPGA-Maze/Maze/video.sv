`timescale 1ns/1ns
module video;
reg clk=0, reset=0;
reg [3:0] buttons=0;
wire hs,vs;
wire [15:0] rgb;
wire [4:0] leds;
DevelopmentBoard board(clk,reset,~buttons[3],~buttons[2],~buttons[1],~buttons[0],hs,vs,rgb,leds[4],leds[3],leds[2],leds[1],leds[0]);
defparam board.core.STABLE=3;
always #10 clk=~clk;
task key(input [3:0] value);
 begin buttons=value;repeat(9) @(negedge clk);buttons=0;repeat(9) @(negedge clk);end
endtask
task walk(input string route);
 integer i;
 begin
 for(i=0;i<route.len();i=i+1)
 case(route[i])
 "L":key(2); "R":key(1); "U":key(8); "D":key(4);
 default:$fatal(1,"Invalid direction");
 endcase
 end
endtask

task frame(input string filename,input integer s,l,x,y);
 integer fd,n;
 begin
 if(board.state!==s || board.level!==l || board.player_x!==x || board.player_y!==y) $fatal(1,"Unexpected state");
 while(!(board.h==144 && board.v==35 && board.half)) @(negedge clk);
 fd=$fopen(filename,"wb"); if(!fd)$fatal;
 n=0;
 while(n<307200) begin
  if(board.half && board.h>=144 && board.h<784 && board.v>=35 && board.v<515) begin
   if(^rgb===1'bx) $fatal(1,"unknown pixel");
   $fwrite(fd,"%c%c",rgb[15:8],rgb[7:0]);n=n+1;
  end
  @(negedge clk);
 end
 $fclose(fd);$display("%s pixels=%0d state=%0d level=%0d x=%0d y=%0d LEDs=%b",filename,n,board.state,board.level,board.player_x,board.player_y,leds);$fflush();
 end
endtask
initial begin
 repeat(5) @(negedge clk); reset=1;
 frame("title.raw",0,0,5,9);
 key(8);frame("one.raw",1,0,5,9);
 walk("LUUL");frame("fork.raw",1,0,1,5);
 walk("URRRUL");frame("two.raw",1,1,7,13);
 walk("LLULUU");frame("left.raw",1,1,1,7);
 walk("UURURDDRD");frame("middle.raw",1,1,7,7);
 walk("DDRDRRULUUR");frame("right.raw",1,1,13,7);
 walk("ULLULU");frame("three.raw",1,2,11,19);
 walk("RULUURULULDDLUULDLDRDDDLUULUUURULUUURDRRRDRURRRDLDLDRRRUUUULLLLL");frame("done.raw",2,2,11,19);
 key(1);if(board.state!==2)$fatal;reset=0;repeat(5) @(negedge clk);if(board.state!==0)$fatal; $display("PASS: DONE holds and board reset restores START");$finish;
end
endmodule