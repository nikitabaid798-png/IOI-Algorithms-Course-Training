
# =====================================
# NUMBER REVERSAL MACHINE
# =====================================
# Topics:
# Digit Extraction | Modulus (%) | Floor Division (//)
# Reversing a Number Using Recursion

print("=====================================")
print("       NUMBER REVERSAL MACHINE")
print("=====================================")


# PART 1 - REVERSE A NUMBER

def reverse_digits(value):

    # Base case: Stop when only one digit remains
    if value < 10:
        return value

    # Extract the last digit
    digit = value % 10

    # Process the remaining digits
    remaining = reverse_digits(value // 10)

    # Place the extracted digit at the correct position
    return digit * (10 ** len(str(remaining))) + remaining


# PART 2 - TEST WITH EXAMPLES

input("\nReady to reverse some numbers? Press Enter...")

print("\nReverse of 246:", reverse_digits(246))
print("Reverse of 1357:", reverse_digits(1357))


# PART 3 - ENTER YOUR OWN NUMBER

print("\nLet's try your own number!")

number = int(input("Enter a positive number: "))


# PART 4 - PREDICT THE REVERSED NUMBER

prediction = input("What will be the reversed number? ")


# PART 5 - DISPLAY THE RESULT

input("\nThe function extracts the last digit and rearranges the digits recursively. Press Enter to reveal the answer...")

result = reverse_digits(number)

print("\nOriginal Number:", number)
print("Reversed Number:", result)
print("Your Prediction:", prediction)


# FINAL MESSAGE

print("\n=====================================")
print("       REVERSAL COMPLETED!")
print("=====================================")
