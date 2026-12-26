# VLSI TASK 01 - DATA VALIDATION

import csv

# Digital controller logic
def digital_controller(reset, enable, a, b):

    values = [reset, enable, a, b]

    # Check missing inputs
    if any(value is None or value == "" for value in values):
        raise ValueError("Missing input")

    # Check binary inputs
    if any(value not in (0, 1) for value in values):
        raise ValueError("Invalid input: only 0 or 1 allowed")

    return (1 - reset) * enable * a * b


# STEP 1: Validate all 16 supplied records
print("CHECKING PRACTICE DATA")
print("----------------------")

correct = 0
total = 0

with open("practice-data.csv", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total += 1

        result = digital_controller(
            int(row["reset"]),
            int(row["enable"]),
            int(row["input_a"]),
            int(row["input_b"])
        )

        expected = int(row["expected_output"])

        if result == expected:
            correct += 1
            status = "PASS"
        else:
            status = "FAIL"

        print(row["case_id"], "Expected:", expected,
              "Observed:", result, status)

print("Total records:", total)
print("Correct records:", correct)


# STEP 2: Three validation cases
print("\nTHREE VALIDATION TESTS")
print("----------------------")

tests = [
    ("T01", "Normal input", (0, 1, 1, 1), "1"),
    ("T02", "Missing input", (0, 1, 1, None), "REJECTED"),
    ("T03", "Constraint violation", (0, 1, 2, 1), "REJECTED")
]

for test_id, description, inputs, expected in tests:

    try:
        observed = str(digital_controller(*inputs))
    except ValueError:
        observed = "REJECTED"

    status = "PASS" if observed == expected else "FAIL"

    print(test_id, description)
    print("Expected:", expected)
    print("Observed:", observed)
    print("Status:", status)
    print()