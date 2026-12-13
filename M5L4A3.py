
# =====================================
# POWER OF 4 DETECTOR
# =====================================
# Topics:
# Recursion | Modulus (%) | Floor Division (//)
# Checking Powers of 4 | Multiple Base Cases

print("=====================================")
print("         POWER OF 4 DETECTOR")
print("=====================================")


# PART 1 - CHECK WHETHER A NUMBER IS A POWER OF 4

def check_power_four(number):

    # Base Case 1: Negative numbers and zero are invalid
    if number <= 0:
        return False

    # Base Case 2: One is a power of 4
    if number == 1:
        return True

    # Check whether the number is divisible by 4
    if number % 4 == 0:

        # Divide by 4 and check again
        return check_power_four(number // 4)

    # Number is not a power of 4
    return False


# PART 2 - TEST SOME NUMBERS

input("\nLet's test some numbers! Press Enter...")

print("\nIs 64 a power of 4?", check_power_four(64))
print("Is 20 a power of 4?", check_power_four(20))


# PART 3 - TAKE USER INPUT

print("\nTry checking your own number!")

value = int(input("Enter a positive integer: "))


# PART 4 - PREDICT THE RESULT

guess = input("Will this number be a power of 4? (True/False): ")


# PART 5 - DISPLAY THE RESULT

input("\nThe function repeatedly divides the number by 4. Press Enter to see the answer...")

answer = check_power_four(value)

print("\nEntered Number:", value)
print("Actual Result:", answer)
print("Your Prediction:", guess)


# FINAL MESSAGE

if answer:
    print("This number is a power of 4!")
else:
    print("This number is not a power of 4.")

print("\n=====================================")
print("          TEST COMPLETED")
print("=====================================")
