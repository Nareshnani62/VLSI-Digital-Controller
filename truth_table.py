# VLSI TASK 01
# DIGITAL CONTROLLER TRUTH TABLE

print("VLSI DIGITAL CONTROLLER")
print("-----------------------")

print("R E A B | Y")
print("----------------")

for reset in range(2):
    for enable in range(2):
        for input_a in range(2):
            for input_b in range(2):

                output = (1 - reset) * enable * input_a * input_b

                print(reset, enable, input_a, input_b, "|", output)