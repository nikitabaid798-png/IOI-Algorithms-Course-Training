
# Program to demonstrate increasing and decreasing order in recursion

def number_pattern(n):

    # Base case
    if n == 0:
        return

    # Print numbers in decreasing order
    print(n)

    # Recursive call
    number_pattern(n - 1)

    # Print numbers in increasing order
    print(n)


# Function call
print("Increasing and Decreasing Pattern:")
number_pattern(5)
