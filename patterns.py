print("MULTIPLICATION TABLE (1 to 10)\n")

# Header row
print("     ", end="")
for j in range(1, 11):
    print(f"{j:4d}", end="")
print()
print("     " + "-" * 40)

# Outer loop -> rows, inner loop -> columns
for i in range(1, 11):
    print(f"{i:3d} |", end="")
    for j in range(1, 11):
        print(f"{i * j:4d}", end="")
    print()
