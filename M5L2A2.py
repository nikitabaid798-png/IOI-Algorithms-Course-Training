
# 02 - Recursive Sum Calculator
# Topic: Linear Recursion and Tail Recursion

print("===================================")
print("       RECURSIVE SUM CALCULATOR")
print("===================================")


# Function to calculate the sum of numbers
def calculate_total(value, total=0):

    # Stop when the value reaches zero
    if value == 0:
        return total

    # Add the current value and move to the previous number
    return calculate_total(value - 1, total + value)


# Display some examples
input("Let's explore tail recursion! Press Enter to continue... ")

print("\nSum of first 3 numbers:", calculate_total(3))
print("Sum of first 6 numbers:", calculate_total(6))


# Take a number from the user
number = int(input("\nEnter a positive number: "))

# Let the user predict the answer
prediction = input("Predict the final sum: ")

input("\nThe function updates the total during every recursive call. Press Enter to reveal the answer... ")

# Display the calculated answer
answer = calculate_total(number)

print("\nYour prediction:", prediction)
print("Calculated sum:", answer)

print("\nCalculation completed!")
