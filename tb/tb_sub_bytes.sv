module tb_sub_bytes();
logic [127:0] state_in;
logic [127:0] state_out;
logic clk;

sub_bytes sb (.state_in(state_in), .state_out(state_out));

initial clk = 0;
always #5 clk = ~clk;

initial begin
state_in = 128'h00112233445566778899aabbccddeeff;
    @(posedge clk);
    $display("Input:  %h", state_in);
    $display("Output: %h", state_out);
    @(posedge clk);
    $finish;
end

initial begin
    $dumpfile("sub_bytes_waves.vcd");
    $dumpvars(0, tb_sub_bytes);

end


endmodule

