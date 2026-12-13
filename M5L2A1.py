# Program to demonstrate Head Recursion

def head_recursion(n):

    # Base Case
    if n == 0:
        return

    # Recursive call happens first
    head_recursion(n - 1)

    # Operation is performed after the recursive call
    print(n)


# Function call
print("Head Recursion Output:")
head_recursion(5)
