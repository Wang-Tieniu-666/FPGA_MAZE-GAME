`timescale 1ns/1ns
module timing;
reg clk=0, reset=1;
reg [4:0] buttons=0;
wire [1:0] state,level;
wire [4:0] x,y;
wire [7:0] tile;
maze #(.STABLE(3)) dut(clk,reset,buttons,state,level,x,y,5'd0,5'd0,tile);
always #10 clk=~clk;
task drive(input [4:0] value,input integer cycles);
 begin buttons=value; repeat(cycles) @(negedge clk); end
endtask
task key(input [4:0] value);
 begin drive(value,9);drive(0,9);end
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
task check(input integer s,l,a,b);
 begin
 if(state!==s || level!==l || x!==a || y!==b) $fatal(1,"Mismatch at %0t",$time);
 $display("PASS %0t ns state=%d level=%d x=%d y=%d",$time,state,level,x,y);
 end
endtask
always @(posedge clk) if(!reset && dut.press!=0)
 $display("%0t ns mask=%d state=%d level=%d x=%d y=%d target=%c",$time,dut.press,state,level,x,y,dut.next_tile);
initial begin
 $dumpfile("timing.vcd");$dumpvars(0,timing);
 drive(0,4);reset=0;drive(0,4);
 key(16);check(1,0,5,9);
 drive(2,1);drive(0,10);check(1,0,5,9);
 key(1);check(1,0,5,9);
 drive(2,25);check(1,0,3,9);drive(0,9);
 walk("UULD");check(1,0,5,9);
 walk("LUULURRRUL");check(1,1,7,13);
 walk("LLULUUUURURDDRDDDRDRRULUURULLULU");check(1,2,11,19);
 walk("RULUURULULDDLUULDLDRDDDR");check(1,0,5,9);
 walk("LUULURRRULLLULUUUURURDDRDDDRDRRULUURULLULU");
 walk("RULUURULULDDLUULDLDRDDDLUULUUURULUUURDRRRDRURRRDLDLDRRRUUUULLLLL");
 check(2,2,11,19);
 key(1);check(2,2,11,19);
 key(16);check(1,0,5,9);
 walk("LUULURRRULLLULD");check(1,0,5,9);
 walk("LUULURRRULLLULUUUURURDDRDDDRDRRULUURD");check(1,0,5,9);
 $finish;
end
endmodule
