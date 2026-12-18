module processor(
    input clk,
    input rst,

    output [7:0] result_out,
    output [7:0] pc_out,
    output [1:0] state_out
);

wire [7:0] pc_value;
wire [7:0] instruction;
wire [1:0] opcode;
wire [1:0] rd;
wire [1:0] rs1;
wire [1:0] rs2;
wire write_enable;
wire control_pc_enable;
wire control_ir_load;

instruction_fetch fetch (
    .clk(clk),
    .rst(rst),
    .pc_enable(control_pc_enable),
    .ir_load(control_ir_load),
    .pc_value(pc_value),
    .instruction(instruction)
);
instruction_decoder decoder (
    .instruction(instruction),
    .opcode(opcode),
    .rd(rd),
    .rs1(rs1),
    .rs2(rs2)
);
 
datapath dp (
    .clk(clk),
    .rst(rst),
    .rs1(rs1),
    .rs2(rs2),
    .opcode(opcode),
    .rd(rd),
    .write_enable(write_enable),
    .result(result_out)
);
cpu_controller control (
    .clk(clk),
    
    .rst(rst),
    .state(state_out),
  
    .register_write(write_enable),
    .pc_enable(control_pc_enable),
    .ir_load(control_ir_load)
);


assign pc_out = pc_value;
endmodule