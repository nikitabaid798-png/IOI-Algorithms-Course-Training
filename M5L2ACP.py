
# =========================================
# RECURSION PATTERN LAB
# =========================================
# Concepts:
# Linear | Tail | Head | Increasing-Decreasing | Tree Recursion

print("=========================================")
print("          RECURSION PATTERN LAB")
print("=========================================")


# -----------------------------------------
# TASK 1 - LINEAR RECURSION
# -----------------------------------------
# A function makes one recursive call at a time.

def single_path(count):

    if count <= 0:
        return

    print("Processing number:", count)

    single_path(count - 1)


print("\nTASK 1: Single Path Recursion")
single_path(4)


# -----------------------------------------
# TASK 2 - TAIL RECURSION
# -----------------------------------------
# The recursive call is the final operation.

def sum_down(num, result=0):

    if num == 0:
        return result

    result = result + num

    return sum_down(num - 1, result)


print("\nTASK 2: Tail Recursion")
print("Total of first 5 numbers:", sum_down(5))


# -----------------------------------------
# TASK 3 - HEAD RECURSION
# -----------------------------------------
# The recursive call happens before printing.

def print_forward(num):

    if num == 0:
        return

    print_forward(num - 1)

    print("Number:", num)


print("\nTASK 3: Head Recursion")
print_forward(4)


# -----------------------------------------
# TASK 4 - INCREASING AND DECREASING
# -----------------------------------------
# One operation happens before and another after recursion.

def number_wave(num):

    if num == 0:
        return

    print("Descending:", num)

    number_wave(num - 1)

    print("Ascending:", num)


print("\nTASK 4: Number Wave")
number_wave(4)


# -----------------------------------------
# TASK 5 - TREE RECURSION
# -----------------------------------------
# Each function call creates two recursive calls.

def branching(n):

    if n == 0:
        return

    print("Current branch:", n)

    branching(n - 1)
    branching(n - 1)


print("\nTASK 5: Branching Recursion")
branching(3)


# -----------------------------------------
# FINAL RECAP
# -----------------------------------------

print("\n=========================================")
print("          RECURSION QUICK RECAP")
print("=========================================")

print("Linear: One recursive call per function.")
print("Tail: Recursive call is the final operation.")
print("Head: Recursive call happens before the main operation.")
print("Increasing-Decreasing: Operations happen before and after recursion.")
print("Tree: Multiple recursive calls from one function.")

print("=========================================")
print("          END OF ACTIVITY")
print("=========================================")
