module testbench;

reg reset;
reg enable;
reg input_a;
reg input_b;

wire output_y;

integer i;

controller dut (
    .reset(reset),
    .enable(enable),
    .input_a(input_a),
    .input_b(input_b),
    .output_y(output_y)
);

initial begin
    $dumpfile("controller.vcd");
    $dumpvars(0, testbench);
    
    $display("VLSI DIGITAL CONTROLLER");
    $display("R E A B | Y");
    $display("----------------");

    for (i = 0; i < 16; i = i + 1) begin

        {reset, enable, input_a, input_b} = i[3:0];

        #10;

        $display("%b %b %b %b | %b",
        reset, enable, input_a, input_b, output_y);

    end

    $finish;

end

endmodule