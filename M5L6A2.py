
# 02-phone-keypad.py
# Topic: Counting Phone Keypad Combinations Using Recursion

keypad = {
    '2': 'abc',
    '3': 'def',
    '4': 'ghi',
    '5': 'jkl',
    '6': 'mno',
    '7': 'pqrs',
    '8': 'tuv',
    '9': 'wxyz'
}


def total_combinations(number):

    if number == "":
        return 1

    first_digit = number[0]
    remaining_digits = number[1:]

    choices = len(keypad[first_digit])

    return choices * total_combinations(remaining_digits)


input("Let's count the possible keypad combinations! Press Enter ")

print("Combinations for digit 2:", total_combinations('2'))
print("Combinations for digits 23:", total_combinations('23'))

phone_digits = input("Enter digits from 2 to 9 (try 234 or 2345): ")

prediction = input("Guess the total number of combinations: ")

input("We multiply the choices for the first digit by the remaining combinations. Press Enter ")

answer = total_combinations(phone_digits)

print("Total combinations:", answer)
print("Your prediction:", prediction)
