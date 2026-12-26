# VLSI TASK 01 - DIGITAL CONTROLLER

def digital_controller(reset, enable, input_a, input_b):

    output = (not reset) and enable and input_a and input_b

    return int(output)


# Test the controller
reset = 0
enable = 1
input_a = 1
input_b = 1

result = digital_controller(reset, enable, input_a, input_b)

print("VLSI Digital Controller")
print("-----------------------")
print("Reset:", reset)
print("Enable:", enable)
print("Input A:", input_a)
print("Input B:", input_b)
print("Output:", result)