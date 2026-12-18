
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer

async def execute_instruction(dut):

    for _ in range(4):
        await RisingEdge(dut.clk)

    await Timer(1, unit="ns")
def check_pc(dut, expected_value): #verifying the program counter

    actual_value = int(dut.fetch.pc_value.value)

    assert actual_value == expected_value, (
        f"PC: Expected {expected_value}, got {actual_value}"
    )

    dut._log.info(f"PC PASSED: {actual_value}")
def check_register(dut, register_number, expected_value):

    actual_value = int(
        dut.dp.rf.registers[register_number].value
    )

    assert actual_value == expected_value, (
        f"R{register_number}: Expected {expected_value}, "
        f"got {actual_value}"
    )

    dut._log.info(
        f"R{register_number} PASSED: {actual_value}"
    )
async def initialize_processor(dut):

    clock = Clock(dut.clk, 10, unit="ns")
    cocotb.start_soon(clock.start())

    dut.rst.value = 1

    for _ in range(2):
        await RisingEdge(dut.clk)

    await Timer(1, unit="ns")

    dut.rst.value = 0

    # Testbench initialization
    dut.dp.rf.registers[0].value = 15
    dut.dp.rf.registers[1].value = 51
    dut.dp.rf.registers[2].value = 85
    dut.dp.rf.registers[3].value = 10
@cocotb.test()
async def test_add_instruction(dut):
    
         
     await initialize_processor(dut)

     dut.fetch.imem.memory[0].value = 0b00000110

     await execute_instruction(dut)

     check_register(dut, 0, 136)
     
@cocotb.test()
async def test_sub_instruction(dut):

    await initialize_processor(dut)

    # SUB R1, R2, R3
    dut.fetch.imem.memory[0].value = 0b01011011

    await execute_instruction(dut)

    check_register(dut, 1, 75)   
@cocotb.test()
async def test_and_instruction(dut):

    await initialize_processor(dut)

    # AND R1, R2, R3
    dut.fetch.imem.memory[0].value = 0b10100011

    await execute_instruction(dut)

    check_register(dut, 2, 10)
@cocotb.test()
async def test_or_instruction(dut):

    await initialize_processor(dut)

    # OR R1, R2, R3
    dut.fetch.imem.memory[0].value = 0b11110100

    await execute_instruction(dut)

    check_register(dut, 3, 63)
@cocotb.test()
async def test_add_overflow(dut):
    await initialize_processor(dut)

    # Set input registers
    dut.dp.rf.registers[0].value = 200
    dut.dp.rf.registers[1].value = 100

    # ADD R0, R0, R1
    dut.fetch.imem.memory[0].value = 0b00000100

    await execute_instruction(dut)

    check_register(dut, 0, 44)
@cocotb.test()
async def test_sub_overflow(dut):
     await initialize_processor(dut)
     #input registers checking for signed binary
     dut.dp.rf.registers[2].value = 10
     dut.dp.rf.registers[3].value =  20

     #SUB R1, R2, R3
     dut.fetch.imem.memory[0].value = 0b01011011 
     await execute_instruction(dut)


@cocotb.test()
async def test_all_alu_operations(dut):

    await initialize_processor(dut)

    # Load all four instructions
    dut.fetch.imem.memory[0].value = 0b00000110
    dut.fetch.imem.memory[1].value = 0b01011011
    dut.fetch.imem.memory[2].value = 0b10100011
    dut.fetch.imem.memory[3].value = 0b11110100

    # ADD
    await execute_instruction(dut)
    check_register(dut, 0, 136)
    check_pc(dut, 1)

    # SUB
    await execute_instruction(dut)
    check_register(dut, 1, 75)
    check_pc(dut, 2)

    # AND
    await execute_instruction(dut)
    check_register(dut, 2, 8)
    check_pc(dut, 3)

    # OR
    await execute_instruction(dut)
    check_register(dut, 3, 203)
    check_pc(dut, 4)


@cocotb.test()
async def test_program_counter(dut):

    await initialize_processor(dut)

    # Check initial PC
    check_pc(dut, 0)

    # Load three instructions
    dut.fetch.imem.memory[0].value = 0b00000110
    dut.fetch.imem.memory[1].value = 0b01011011
    dut.fetch.imem.memory[2].value = 0b10100011

    # Execute instruction 1
    await execute_instruction(dut)
    check_pc(dut, 1)

    # Execute instruction 2
    await execute_instruction(dut)
    check_pc(dut, 2)

    # Execute instruction 3
    await execute_instruction(dut)
    check_pc(dut, 3)


@cocotb.test()
async def test_register_reset(dut):

    await initialize_processor(dut)
    # Give registers non-zero values
    dut.dp.rf.registers[0].value = 15
    dut.dp.rf.registers[1].value = 51
    dut.dp.rf.registers[2].value = 85
    dut.dp.rf.registers[3].value = 10

    # Activate reset
    dut.rst.value = 1

    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")

    # Check all four registers
    for i in range(4):
        check_register(dut, i, 0)

    dut.rst.value = 0


@cocotb.test()
async def test_debug_pc_output(dut):
    await initialize_processor(dut)

    # PC should start at zero
    assert int(dut.pc_out.value) == 0

    dut.fetch.imem.memory[0].value = 0b00000110

    await execute_instruction(dut)

    # PC should advance to one
    actual_pc = int(dut.pc_out.value)
    assert actual_pc == 1, f"Expected PC=1, got {actual_pc}"

    dut._log.info("DEBUG PC OUTPUT PASSED")


@cocotb.test()
async def test_debug_state_output(dut):
    await initialize_processor(dut)

    dut.fetch.imem.memory[0].value = 0b00000110

    # Expected states after each clock edge:
    # DECODE=01, EXECUTE=10, WRITEBACK=11, FETCH=00
    expected_states = [1, 2, 3, 0]

    for expected in expected_states:
        await RisingEdge(dut.clk)
        await Timer(1, unit="ns")

        actual = int(dut.state_out.value)

        assert actual == expected, (
            f"Expected state={expected:02b}, got {actual:02b}"
        )

    dut._log.info("DEBUG STATE OUTPUT PASSED")


@cocotb.test()
async def test_debug_result_output(dut):
    await initialize_processor(dut)

    # ADD R0, R1, R2
    dut.fetch.imem.memory[0].value = 0b00000110

    # First edge: FETCH -> DECODE
    await RisingEdge(dut.clk)

    # Second edge: DECODE -> EXECUTE
    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")

    actual_result = int(dut.result_out.value)

    # R1=51, R2=85, so 51+85=136
    assert actual_result == 136, (
        f"Expected ALU result=136, got {actual_result}"
    )

    dut._log.info("DEBUG RESULT OUTPUT PASSED")
