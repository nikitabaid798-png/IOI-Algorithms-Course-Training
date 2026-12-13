
# =====================================
# LIST EXPLORER
# =====================================
# Topics: Head and Tail | List Slicing
# Base Case for Lists | Recursion

print("=====================================")
print("          LIST EXPLORER")
print("=====================================")


# PART 1 - UNDERSTANDING HEAD AND TAIL

input("\nLet's explore lists! Press Enter to begin...")

numbers1 = [8, 16, 24, 32]
numbers2 = [3, 9, 15, 21]

print("\nFirst List:", numbers1)
print("First Element (Head):", numbers1[0])
print("Remaining Elements (Tail):", numbers1[1:])

print("\nSecond List:", numbers2)
print("First Element (Head):", numbers2[0])
print("Remaining Elements (Tail):", numbers2[1:])


# PART 2 - CREATE YOUR OWN LIST

print("\nLet's create a list of your choice!")

values = [int(x) for x in input(
    "Enter 4 integers separated by spaces: "
).split()]

print("\nYour List:", values)


# PART 3 - IDENTIFY THE HEAD

answer = int(input("Guess the first element of your list: "))

print("\nActual Head:", values[0])
print("Your Answer:", answer)


# PART 4 - EXPLORE THE TAIL

input("\nPress Enter to reveal the remaining elements...")

print("Tail of the list:", values[1:])


# PART 5 - UNDERSTANDING THE BASE CASE

print("\nWhen a list becomes empty, it is represented as []")

empty_list = []

if empty_list == []:
    print("Base case reached! The list is empty.")

print("\n=====================================")
print("       EXPLORATION COMPLETED!")
print("=====================================")
