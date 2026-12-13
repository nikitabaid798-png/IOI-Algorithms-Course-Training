# Program to calculate factorial using recursion

def factorial(n):
    # Base case: If n is 0 or 1, return 1
    if n <= 1:
        return 1

    # Recursive case: Function calls itself with n-1
    return n * factorial(n - 1)


# Take input from the user
num = int(input("Enter a number: "))

# Call the factorial function and display the result
print("Factorial =", factorial(num))
