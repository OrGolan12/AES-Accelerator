module sbox(
    input logic [7:0] byte_in,
    output logic [7:0] byte_out
);

logic [7:0] lut [255:0];

initial $readmemh("./data/sbox_lut.hex", lut);

assign byte_out = lut[byte_in];

endmodule