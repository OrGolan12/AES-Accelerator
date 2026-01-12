module tb_shift_rows();
logic [127:0] state_in;
logic [127:0] state_out;
logic clk;

shift_rows sr (.state_in(state_in), .state_out(state_out));

initial clk = 0;
always #5 clk = ~clk;

initial begin
state_in = 128'h000102030405060708090a0b0c0d0e0f;
    @(posedge clk);
    $display("Input:  %h", state_in);
    $display("Output: %h", state_out);
    @(posedge clk);
    $finish;
end

initial begin
    $dumpfile("shift_rows_waves.vcd");
    $dumpvars(0, tb_shift_rows);
end


endmodule

