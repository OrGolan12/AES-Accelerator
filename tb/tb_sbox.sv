module tb_sbox();
logic [7:0] byte_in;
logic [7:0] byte_out;
logic clk;

sbox sb(.byte_in(byte_in), .byte_out(byte_out));

initial clk = 0;
always #5 clk = ~clk;

initial begin
    for(int i = 0; i < 10; i = i + 1) begin
        byte_in = i;
        @(posedge clk);
        $display("byte_in = %1h, byte_out = %1h", byte_in, byte_out);
    end
    $finish;
end

initial begin
    $dumpfile("sbox_waves.vcd");
    $dumpvars(0, tb_sbox);

end


endmodule

