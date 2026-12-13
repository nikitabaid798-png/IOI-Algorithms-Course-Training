
# 01-tower-of-hanoi.py
# Topic: Calculating Minimum Moves in Tower of Hanoi

def calculate_moves(disks):

    if disks == 0:
        return 0

    previous = calculate_moves(disks - 1)

    return previous * 2 + 1


input("Let's calculate the minimum moves needed to shift all disks. Press Enter ")

print("Moves required for 1 disk:", calculate_moves(1))
print("Moves required for 2 disks:", calculate_moves(2))

total_disks = int(input("Enter the number of disks (try 3 or 4): "))

prediction = input("Guess the minimum number of moves: ")

input("Each step doubles the previous moves and adds one extra move. Press Enter ")

result = calculate_moves(total_disks)

print("Minimum moves required:", result)
print("Your prediction:", prediction)
