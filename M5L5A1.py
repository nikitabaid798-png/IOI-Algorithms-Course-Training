
# 01-stair-climb.py
# Topic: Counting Different Ways to Climb Stairs

def count_ways(n):
    if n == 0:
        return 1
    elif n < 0:
        return 0
    else:
        one_step = count_ways(n - 1)
        two_steps = count_ways(n - 2)
        return one_step + two_steps


input("Let's find different ways to climb stairs! Press Enter ")

print("Ways to climb 3 stairs:", count_ways(3))
print("Ways to climb 4 stairs:", count_ways(4))

steps = int(input("Enter the total number of stairs (try 5 or 6): "))

answer = input("How many different ways do you think are possible? ")

input("We add the results of both recursive calls. Press Enter ")

result = count_ways(steps)

print("Total ways:", result)
print("Your prediction:", answer)
