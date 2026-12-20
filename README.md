# 8-Bit Processor Design Using Verilog

A simple 8-bit processor designed from scratch using **Verilog HDL**, with a modular architecture consisting of an ALU, register bank, instruction decoder, instruction memory, program counter, datapath, and CPU controller.

This project focuses on understanding the fundamentals of processor architecture and RTL (Register Transfer Level) design through practical implementation and simulation.

## Project Overview

The processor currently supports four arithmetic and logical operations:

- ADD
- SUB
- AND
- OR

It uses a four-state control unit to coordinate instruction execution.

The design is simulated using **Icarus Verilog** and its internal signal behavior is inspected using **GTKWave**.

## Architecture

The processor follows a basic instruction execution flow:

```text
       Program Counter
              |
              v
      Instruction Memory
              |
              v
     Instruction Register
              |
              v
      Instruction Decoder
              |
              v
          Datapath
         /       \
 Register Bank   ALU
         \       /
          Writeback

      CPU Controller
   (Controls execution)
```

## Main Components

| Module | Description |
|---|---|
| Program Counter | Holds the address of the current instruction |
| Instruction Memory | Stores the program instructions |
| Instruction Register | Holds the fetched instruction |
| Instruction Decoder | Extracts opcode and register addresses |
| Register File | Contains four 8-bit general-purpose registers |
| ALU | Performs arithmetic and logical operations |
| Datapath | Connects the register bank and ALU |
| CPU Controller | Controls the instruction execution sequence |
| Instruction Fetch | Connects PC, instruction memory and IR |
| Processor | Integrates the complete processor |

## Instruction Format

The current processor uses an 8-bit register-to-register instruction format.

```text
  7  6 | 5  4 | 3  2 | 1  0
+------+-----+------+------+
| OPCODE|  Rd | Rs1  | Rs2  |
+------+-----+------+------+
```

| Field | Width | Description |
|---|---:|---|
| Opcode | 2 bits | Selects the ALU operation |
| Rd | 2 bits | Destination register |
| Rs1 | 2 bits | First source register |
| Rs2 | 2 bits | Second source register |

### Opcode Table

| Opcode | Operation |
|---|---|
| `00` | ADD |
| `01` | SUB |
| `10` | AND |
| `11` | OR |

## Control Unit

The CPU controller uses a four-state FSM (Finite State Machine).

| State | Operation |
|---|---|
| FETCH | Fetches the instruction |
| DECODE | Decodes the instruction |
| EXECUTE | Performs the ALU operation |
| WRITEBACK | Writes the result into the destination register |

The controller generates control signals such as:

- `ir_load`
- `pc_enable`
- `register_write`
- `alu_enable`
- `memory_read`

## Simulation Example

The processor is tested using a two-instruction program.

### Initial Register Values

```text
R0 = 5
R1 = 10
```

### Program

```text
Address 0: 00000100
Address 1: 00010100
```

Instruction 1:

```text
R0 = R1 + R0
R0 = 10 + 5
R0 = 15
```

Instruction 2:

```text
R1 = R1 + R0
R1 = 10 + 15
R1 = 25
```

### Simulation Output

```text
--------------------------------
       PROCESSOR RESULTS
--------------------------------
PC =   2
Instruction = 00010100
R0 =  15
R1 =  25
--------------------------------
```

The simulation confirms that both instructions are fetched, decoded, executed and written back successfully.

## Tools Used

| Tool | Purpose |
|---|---|
| Verilog HDL | RTL design |
| Icarus Verilog | Compilation and simulation |
| GTKWave | Waveform analysis |
| Visual Studio Code | Code editing |
| Git & GitHub | Version control |

## Running the Simulation

### 1. Compile

Run the following commands from the project root directory in PowerShell:

```powershell
$src = Get-ChildItem .\src -Filter *.v | ForEach-Object { $_.FullName }

iverilog -g2012 -s processor_tb -o processor_sim $src .\testbench\processor_tb.v
```

### 2. Execute

```powershell
vvp processor_sim
```

### 3. Generate and View Waveforms

The testbench generates a VCD waveform file.

```powershell
gtkwave processor.vcd
```

GTKWave can be used to observe the clock, reset, FSM states, instruction flow, ALU result and register writeback behavior.

## Current Project Status

- [x] 8-bit ALU
- [x] Register File
- [x] Instruction Decoder
- [x] Program Counter
- [x] Instruction Memory
- [x] Instruction Register
- [x] Instruction Fetch Unit
- [x] CPU Controller FSM
- [x] Datapath Integration
- [x] Processor Top-Level Integration
- [x] Processor-Level Simulation
- [x] GTKWave Analysis

## Future Improvements

- Expand the instruction set
- Introduce immediate instructions
- Implement memory read and write operations
- Add branching and jump instructions
- Improve control logic and verification
- Explore FPGA implementation

## Learning Objectives

Through this project, I am exploring:

- Digital system design
- Verilog HDL and RTL design
- Combinational and sequential logic
- FSM-based control units
- Processor datapath architecture
- Instruction encoding and decoding
- Hardware simulation and waveform debugging

---

**Built as a hands-on learning project in computer architecture and RTL design.**

*One instruction at a time, from logic gates to processors.*

## Processor Waveform Analysis

The waveform below illustrates the internal signals and timing behavior of the processor's modules, organized according to their hierarchical structure.

![8_BIT_PROCESSOR Waveform](waveforms/processor_waveform.png)

## Logic Synthesis and Static Timing Analysis

The processor RTL was synthesized into a gate-level netlist using **Yosys** and the **Nangate45 standard-cell library**.

### Synthesis Flow

1. Read the Verilog RTL source files.
2. Checked the design hierarchy with `hierarchy -check`.
3. Synthesized and flattened the processor.
4. Mapped flip-flops using `dfflibmap`.
5. Mapped combinational logic using ABC.
6. Generated a technology-mapped Verilog netlist.

### Standard-Cell Statistics

| Metric | Result |
|---|---:|
| Total standard-cell instances | 164 |
| Flip-flops | 29 |
| Combinational cells | 135 |
## Netlist Visualization

### Block-Level Netlist
The block-level netlist illustrates the structural organization of the processor, showing the major functional units and their interconnections.

![Processor Block-Level Netlist](netlists/block_level_netlist.png)

### Gate-Level Netlist
The gate-level netlist illustrates the technology-mapped processor design generated using Yosys and the Nangate45 standard-cell library.



![Processor Gate-Level Netlist](netlists/gate_level_netlist.png)


### Static Timing Analysis — OpenSTA

Static timing analysis was performed using **OpenSTA** with the Nangate45 typical timing library.

| Parameter | Result |
|---|---:|
| Clock period | 10 ns |
| Clock frequency (constraint) | 100 MHz |
| Worst reported output-path slack | +8.43 ns |
| Minimum reported hold slack | +0.06 ns |
| Total Negative Slack (TNS) | 0.00 ns |

The reported setup, hold and reset timing checks passed under the applied constraints.

**Timing constraints:** A 10 ns clock period was used. Illustrative 1 ns input and output delays were applied for interface timing analysis.

**Note:** These are pre-layout timing results using an ideal clock, without extracted routing parasitics. They should not be interpreted as post-layout timing or guaranteed operating frequency.

The OpenSTA report is available at:

`reports/opensta_report.txt`

### Tools Used for ASIC Synthesis and Timing

| Tool / Library | Purpose |
|---|---|
| Yosys | RTL synthesis |
| ABC | Combinational logic mapping |
| Nangate45 | Standard-cell technology library |
| OpenSTA | Static timing analysis |