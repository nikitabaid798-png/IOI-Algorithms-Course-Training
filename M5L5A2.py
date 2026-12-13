
# 03-balanced-parens.py
# Topic: Finding Valid Combinations of Brackets Using Recursion

def balanced_count(pairs, opened=0, closed=0):
    if opened == pairs and closed == pairs:
        return 1

    ways = 0

    if opened < pairs:
        ways = ways + balanced_count(pairs, opened + 1, closed)

    if closed < opened:
        ways = ways + balanced_count(pairs, opened, closed + 1)

    return ways


input("Let's count all possible balanced bracket combinations! Press Enter ")

print("For 1 pair:", balanced_count(1))
print("For 2 pairs:", balanced_count(2))

total_pairs = int(input("Enter the number of bracket pairs (try 3 or 4): "))

prediction = input("Guess the number of valid combinations: ")

input("Opening brackets must come before closing brackets. Press Enter ")

answer = balanced_count(total_pairs)

print("Number of valid combinations:", answer)
print("Your guess was:", prediction)
