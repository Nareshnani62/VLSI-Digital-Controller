# VLSI TASK 01 - SPECIFY LOGIC

## Project Title
Simulated Digital Controller

## Objective
To specify the logic of a digital controller
using the supplied practice dataset.

## Inputs
1. Reset
2. Enable
3. Input A
4. Input B

## Output
1. Expected Output

## Boolean Equation
Y = NOT(Reset) AND Enable AND Input A AND Input B

## Software Tools
1. Visual Studio Code
2. Python
3. Verilog Simulator

## Testing
1. Normal input
2. Missing input
3. Constraint violation

## Expected Deliverable
Truth Table
## Design Assumptions

1. Reset is active HIGH.
2. When Reset = 1, output Y = 0.
3. Enable must be 1 for the output to become 1.
4. Both Input A and Input B must be 1.
5. This is a combinational logic circuit.
6. No clock input or clock-dependent behaviour is specified.

## Boolean Equation

Y = NOT(Reset) AND Enable AND Input A AND Input B

## Verilog Implementation

The controller was implemented using Verilog HDL.

## Simulation

- Simulator: Icarus Verilog 12.0
- Waveform Viewer: GTKWave
- All 16 input combinations were simulated.
- Only input combination 0,1,1,1 produces output 1.

## Validation

- 16 supplied CSV records checked.
- Normal input test: PASS.
- Missing input test: PASS.
- Constraint violation test: PASS.

## Conclusion

The digital controller was successfully designed using Boolean logic,
implemented in Verilog HDL, and verified through simulation.