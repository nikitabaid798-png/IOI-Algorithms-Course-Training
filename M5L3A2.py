
# =====================================
# RECURSIVE LIST CALCULATOR
# =====================================
# Topics: List Sum | Head and Tail
# Base Case | Recursion with Lists

print("=====================================")
print("       RECURSIVE LIST CALCULATOR")
print("=====================================")


# PART 1 - SUM OF LIST ELEMENTS

def calculate_sum(numbers):

    # Base case: An empty list has a sum of zero
    if numbers == []:
        return 0

    # Add the first element to the sum of remaining elements
    return numbers[0] + calculate_sum(numbers[1:])


# PART 2 - TEST WITH EXAMPLE LISTS

input("\nLet's calculate some list totals! Press Enter...")

print("\nExample 1:", calculate_sum([2, 4, 6]))
print("Example 2:", calculate_sum([10, 20, 30, 40]))


# PART 3 - CREATE A LIST

print("\nNow create your own list!")

values = [int(x) for x in input(
    "Enter 5 numbers separated by spaces: "
).split()]


# PART 4 - PREDICT THE ANSWER

print("\nYour list:", values)

prediction = int(input("Predict the sum of all elements: "))


# PART 5 - DISPLAY THE RESULT

input("\nThe function adds the first element to the sum of the remaining list. Press Enter to see the result...")

result = calculate_sum(values)

print("\nYour prediction:", prediction)
print("Actual sum:", result)

if prediction == result:
    print("Correct prediction!")
else:
    print("Good try! Keep practising.")


print("\n=====================================")
print("       CALCULATION COMPLETED")
print("=====================================")
