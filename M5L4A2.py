
# =====================================
# WORD REVERSAL STUDIO
# =====================================
# Topics:
# String Slicing | String Concatenation
# Reversing a String Using Recursion

print("=====================================")
print("        WORD REVERSAL STUDIO")
print("=====================================")


# PART 1 - REVERSE A WORD

def reverse_word(text):

    # Base case: Stop when only one character remains
    if len(text) == 1:
        return text

    # Reverse the remaining characters
    reversed_part = reverse_word(text[1:])

    # Attach the first character at the end
    return reversed_part + text[0]


# PART 2 - TRY SOME EXAMPLES

input("\nWelcome to Word Reversal Studio! Press Enter...")

print("\nReversed 'Apple':", reverse_word("Apple"))
print("Reversed 'Python':", reverse_word("Python"))


# PART 3 - ENTER YOUR OWN WORD

word = input("\nEnter a word to reverse: ")


# PART 4 - PREDICT THE OUTPUT

prediction = input("Guess the reversed word: ")


# PART 5 - REVEAL THE ANSWER

input("\nThe function moves the first character to the end during each return. Press Enter to reveal...")

result = reverse_word(word)

print("\nOriginal Word:", word)
print("Reversed Word:", result)
print("Your Prediction:", prediction)

if prediction.lower() == result.lower():
    print("Correct prediction!")
else:
    print("Good try! Keep practising.")


print("\n=====================================")
print("       WORD REVERSAL COMPLETED")
print("=====================================")
