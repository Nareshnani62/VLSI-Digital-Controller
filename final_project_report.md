# VLSI PROJECT REPORT

## Project Title
Simulated Digital Controller Using Verilog HDL

## 1. Objective
To design and verify a digital controller using Boolean logic and Verilog HDL.

## 2. Software Tools
- Visual Studio Code
- Python
- Icarus Verilog 12.0
- GTKWave

## 3. Inputs and Output
Inputs:
- Reset
- Enable
- Input A
- Input B

Output:
- Output Y

## 4. Boolean Equation
Y = NOT(Reset) AND Enable AND Input A AND Input B

## 5. Design Description
The controller produces output HIGH only when:
Reset = 0, Enable = 1, Input A = 1 and Input B = 1.

## 6. Verilog Implementation
The design was implemented using Verilog HDL and tested using a Verilog testbench.

## 7. Verification
- All 16 input combinations were simulated.
- All 16 supplied CSV records passed.
- Normal input test: PASS.
- Missing input test: PASS.
- Constraint violation test: PASS.

## 8. Waveform
The simulation waveform was generated using GTKWave.
Evidence file: waveform_evidence.png

## 9. Conclusion
The digital controller was successfully designed, implemented and verified using Verilog HDL and Icarus Verilog.
## 10. Block Diagram

Reset, Enable, Input A and Input B are connected
to the digital controller.

The controller generates Output Y using
combinational logic.

## 11. Boolean Expression

Y = (~Reset) & Enable & Input A & Input B
## 12. Design Assumptions

1. Reset is active HIGH.
2. When Reset = 1, Output Y = 0.
3. Enable must be 1 to produce output HIGH.
4. Input A and Input B must both be 1.
5. The controller is combinational logic.
## 13. Limitations

1. The design uses only four 1-bit inputs.
2. No clock-based operation is implemented.
3. The project is verified through simulation only.
4. No physical hardware implementation is performed.