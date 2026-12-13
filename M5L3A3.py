
# =====================================
# NUMBER DETECTIVE
# =====================================
# Topic: Finding the Largest Element Using Recursion
# Concepts: Head | Tail | Base Case | Recursive Call

print("=====================================")
print("          NUMBER DETECTIVE")
print("=====================================")


# PART 1 - FIND THE LARGEST NUMBER

def find_largest(values):

    # Base case: If only one element remains, return it
    if len(values) == 1:
        return values[0]

    # Find the largest element in the remaining list
    largest_tail = find_largest(values[1:])

    # Compare the first element with the largest of the tail
    if values[0] > largest_tail:
        return values[0]
    else:
        return largest_tail


# PART 2 - TEST WITH EXAMPLES

input("\nReady to investigate some numbers? Press Enter...")

print("\nLargest in [6, 12, 4]:", find_largest([6, 12, 4]))
print("Largest in [15, 3, 9, 7]:", find_largest([15, 3, 9, 7]))


# PART 3 - CREATE YOUR OWN LIST

print("\nLet's create a mystery list!")

numbers = [int(x) for x in input(
    "Enter 5 numbers separated by spaces: "
).split()]


# PART 4 - PREDICT THE LARGEST ELEMENT

print("\nYour numbers:", numbers)

guess = int(input("Which number do you think is the largest? "))


# PART 5 - REVEAL THE ANSWER

input("\nThe function compares the head with the maximum of the tail. Press Enter to reveal...")

answer = find_largest(numbers)

print("\nYour prediction:", guess)
print("Largest number:", answer)

if guess == answer:
    print("Excellent! Correct answer!")
else:
    print("Good try! The largest number is", answer)


print("\n=====================================")
print("        INVESTIGATION COMPLETE")
print("=====================================")
