
# =================================
# RECURSION: DISKS AND KEYPAD WORDS
# =================================
# Topics:
# Recursive Thinking
# Tower of Hanoi
# Phone Keypad
# Generating Combinations
# Recursion Trees and Problem Growth

print("================================")
print("RECURSION: DISKS AND KEYPAD WORDS")
print("================================")


# ---------------------------------
# PART 1 - UNDERSTANDING RECURSION
# ---------------------------------

print("\nPART 1: Understanding Recursion")
print("Recursion solves a problem by calling the same function again.")
print("A base case stops the repeated calls.")
print("A recursive case breaks the problem into smaller parts.")


# ---------------------------------
# PART 2 - SOLVING TOWER OF HANOI
# ---------------------------------

def move_disks(n, start, spare, end):

    if n == 1:
        print("Shift disk 1 from", start, "to", end)
        return

    move_disks(n - 1, start, end, spare)

    print("Shift disk", n, "from", start, "to", end)

    move_disks(n - 1, spare, start, end)


print("\nPART 2: Moving Disks - Tower of Hanoi")
move_disks(3, "A", "B", "C")


# ---------------------------------
# PART 3 - PHONE KEYPAD MAPPING
# ---------------------------------

phone_keys = {
    "2": ["a", "b", "c"],
    "3": ["d", "e", "f"],
    "4": ["g", "h", "i"],
    "5": ["j", "k", "l"],
    "6": ["m", "n", "o"],
    "7": ["p", "q", "r", "s"],
    "8": ["t", "u", "v"],
    "9": ["w", "x", "y", "z"]
}


# ---------------------------------
# PART 4 - CREATING KEYPAD WORDS
# ---------------------------------

def make_combinations(number, word):

    if number == "":
        print(word)
        return

    digit = number[0]
    next_digits = number[1:]

    for character in phone_keys[digit]:
        new_word = word + character
        make_combinations(next_digits, new_word)


print("\nPART 4: Generating Phone Keypad Words")

phone_number = "23"

print("Entered digits:", phone_number)
print("Available combinations:")

make_combinations(phone_number, "")


# ---------------------------------
# PART 5 - VISUALIZING THE CALL TREE
# ---------------------------------

def display_tree(number, word, depth):

    spacing = "  " * depth

    if number == "":
        print(spacing + "Completed combination: " + word)
        return

    digit = number[0]
    next_part = number[1:]

    print(spacing + "Word so far: " + word + " | Processing digit:", digit)

    for character in phone_keys[digit]:
        display_tree(next_part, word + character, depth + 1)


print("\nPART 5: Exploring the Recursion Tree")

display_tree("23", "", 0)


# ---------------------------------
# FINAL SUMMARY
# ---------------------------------

print("\n================================")
print("PROGRAM SUMMARY")
print("================================")

print("Recursion divides a large task into smaller tasks.")
print("Tower of Hanoi demonstrates recursive disk movement.")
print("The keypad uses letters associated with each number.")
print("Recursive calls generate different letter combinations.")
print("A recursion tree displays how each call creates new branches.")
print("Adding more digits increases the number of possible combinations.")

print("================================")
