module shift_rows(
    input [127:0] state_in,
    output [127:0] state_out
);

assign state_out[127:120] = state_in[127:120]; //byte 0 stay the same;
assign state_out[95:88] = state_in[95:88]; //byte 4 stay the same;
assign state_out[63:56] = state_in[63:56]; //byte 8 stay the same;
assign state_out[31:24] = state_in[31:24]; //byte 12 stay the same;

assign state_out[119:112] = state_in[87:80]; //byte 1 becomes byte 5
assign state_out[87:80] = state_in[55:48]; //byte 5 becomes byte 9
assign state_out[55:48] = state_in[23:16]; //byte 9 becomes byte 13
assign state_out[23:16] = state_in[119:112]; //byte 13 becomes byte 1

assign state_out[111:104] = state_in[47:40]; //byte 2 becomes byte 10
assign state_out[79:72] = state_in[15:8]; //byte 6 becomes byte 14
assign state_out[47:40] = state_in[111:104]; //byte 10 becomes byte 2
assign state_out[15:8] = state_in[79:72]; //byte 14 becomes byte 6

assign state_out[103:96] = state_in[7:0]; //byte 2 becomes byte 10
assign state_out[71:64] = state_in[103:96]; //byte 6 becomes byte 14
assign state_out[39:32] = state_in[71:64]; //byte 10 becomes byte 2
assign state_out[7:0] = state_in[39:32]; //byte 14 becomes byte 6

endmodule