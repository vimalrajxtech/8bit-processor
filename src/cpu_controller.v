`timescale 1ns/1ps
module cpu_controller(
    input clk,
    input rst,

    output reg [1:0] state,

    
    
    output reg register_write,
    output reg pc_enable,
    output reg ir_load
);

localparam FETCH     = 2'b00,
           DECODE    = 2'b01,
           EXECUTE   = 2'b10,
           WRITEBACK = 2'b11;

// State transition logic
always @(posedge clk or posedge rst) begin
    if (rst)
        state <= FETCH;
    else begin
        case(state)
            FETCH:     state <= DECODE;
            DECODE:    state <= EXECUTE;
            EXECUTE:   state <= WRITEBACK;
            WRITEBACK: state <= FETCH;
            default:   state <= FETCH;
        endcase
    end
end

// Control signal generation
always @(*) begin

    
    
    register_write = 0;
    pc_enable = 0;
    ir_load = 0;
    case(state)

    FETCH: begin
        
        ir_load = 1;
    end

    DECODE: begin
    end

    EXECUTE: begin
        
    end

    WRITEBACK: begin
        register_write = 1;
        pc_enable = 1;
    end

    default: begin
    end

endcase
    
end

endmodule
