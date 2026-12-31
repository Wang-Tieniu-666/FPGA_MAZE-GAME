module bridge;
 reg clk=0,reset=1; reg [4:0] buttons=0;
 wire [1:0] state,level; wire [4:0] x,y;
 reg [4:0] sx=0,sy=0; wire [7:0] cell_value;
 maze #(.STABLE(3)) dut(clk,reset,buttons,state,level,x,y,sx,sy,cell_value);
 task tick; begin #1 clk=1; #1 clk=0; end endtask
 integer mask,cycles,rc,i,j;
 initial begin
  if($test$plusargs("wave")) begin $dumpfile("maze.vcd"); $dumpvars(0,bridge); end
  tick; reset=0;
  forever begin
   rc=$fscanf(32'h80000000,"%d %d",mask,cycles);
   if(rc!=2) $finish;
   buttons=mask; repeat(cycles) tick;
   $write("FRAME %0d %0d %0d %0d ",state,level,x,y);
   for(j=0;j<21;j=j+1) for(i=0;i<21;i=i+1) begin sx=i;sy=j;#1;$write("%c",cell_value);end
   $display(""); $fflush();
  end
 end
endmodule
