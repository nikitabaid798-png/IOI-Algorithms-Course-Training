# Program to print numbers from 1 to 10 using recursion

def print1to10(n):

    # Base condition
    if n == 11:
        return

    print(n)

    # Recursive call
    print1to10(n + 1)


# Function call
print1to10(1)
