
# =====================================
# RECURSIVE NUMBER EXPLORER
# =====================================
# Topics:
# Recursion | Base Case | Recursive Call
# Build and Unwind | Factorial | Stack Overflow

print("=====================================")
print("       RECURSIVE NUMBER EXPLORER")
print("=====================================")


# -------------------------------------
# PART 1 - REVERSE COUNTDOWN
# -------------------------------------

def reverse_timer(n):
    # Stop when n reaches zero
    if n == 0:
        print("Countdown completed!")
        return

    print("Remaining:", n)

    # Call the function with a smaller value
    reverse_timer(n - 1)


print("\nPART 1: Reverse Timer")
reverse_timer(4)


# -------------------------------------
# PART 2 - RECURSION BUILD AND UNWIND
# -------------------------------------

def explore_levels(step):
    # Base condition
    if step == 0:
        print("Reached the starting point!")
        return

    print("Entering step:", step)

    explore_levels(step - 1)

    print("Returning from step:", step)


print("\nPART 2: Explore the Levels")
explore_levels(4)


# -------------------------------------
# PART 3 - PRINT EVEN NUMBERS
# -------------------------------------

def even_numbers(n):
    # Stop after reaching 12
    if n > 12:
        return

    print(n)

    # Move to the next even number
    even_numbers(n + 2)


print("\nPART 3: Even Numbers")
even_numbers(2)


# -------------------------------------
# PART 4 - FACTORIAL CHALLENGE
# -------------------------------------

def calculate_fact(n):
    # Base case
    if n == 1 or n == 0:
        return 1

    # Recursive calculation
    return n * calculate_fact(n - 1)


print("\nPART 4: Factorial")
print("Factorial of 6:", calculate_fact(6))


# -------------------------------------
# PART 5 - UNDERSTANDING RECURSION ERRORS
# -------------------------------------

def safe_example(n):
    # Base case prevents infinite recursion
    if n == 0:
        print("Function stopped safely!")
        return

    print("Current value:", n)
    safe_example(n - 1)


print("\nPART 5: Safe Recursion")
safe_example(3)


# -------------------------------------
# END OF CHALLENGE
# -------------------------------------

print("\nAll recursion challenges completed!")
