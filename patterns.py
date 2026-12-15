# Q2. Nested-Loop Program
# Prints the multiplication tables from 1 to 10 as a neat grid.
# The outer loop picks the row, the inner loop picks the column.

print("MULTIPLICATION TABLES (1 to 10)\n")

# Header row
print("     ", end="")
for col in range(1, 11):
    print(f"{col:4}", end="")
print()
print("     " + "-" * 40)

# Nested loop: loop within a loop
for row in range(1, 11):
    print(f"{row:3} |", end="")
    for col in range(1, 11):
        print(f"{row * col:4}", end="")
    print()  # move to next line after each row
