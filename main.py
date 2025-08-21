def logic_circuit(A, B, C):
    # Convert inputs to boolean
    A = bool(A)
    B = bool(B)
    C = bool(C)

    # First AND gate
    and1 = A and B

    # Second AND gate
    and2 = B and C

    # OR gate
    Q = and1 or and2

    return Q

# Example usage:
# You can test with different combinations of 0 and 1
A = int(input("Enter A (0 or 1): "))
B = int(input("Enter B (0 or 1): "))
C = int(input("Enter C (0 or 1): "))

output = logic_circuit(A, B, C)
print(f"Output Q: {int(output)}")