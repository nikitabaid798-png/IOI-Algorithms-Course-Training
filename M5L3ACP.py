
# =====================================
# INVENTORY LIST ANALYZER
# =====================================
# Topics:
# Head-Tail Pattern
# Base Case for Lists
# Sorted Check with Recursion
# Sum of List Elements
# Finding Maximum with Recursion

print("=====================================")
print("       INVENTORY LIST ANALYZER")
print("=====================================")

items = [12, 25, 38, 46, 59]

print("\nInventory Quantities:", items)


# PART 1 - EXPLORE HEAD AND TAIL

print("\nPART 1: Exploring List Elements")

print("First Item:", items[0])
print("Remaining Items:", items[1:])


# PART 2 - SHRINKING A LIST USING RECURSION

def reduce_list(data):

    print("Current items:", data)

    # Stop when one element remains
    if len(data) == 1:
        print("Stopping point reached!")
        return

    # Remove the first element and repeat
    reduce_list(data[1:])


print("\nPART 2: List Reduction")
reduce_list(items)


# PART 3 - CHECK WHETHER THE LIST IS SORTED

def check_order(data):

    # An empty or single-element list is sorted
    if len(data) <= 1:
        return True

    # Check whether the first two elements are in order
    if data[0] > data[1]:
        return False

    # Check the remaining elements
    return check_order(data[1:])


print("\nPART 3: Checking List Order")

print("Inventory:", items)
print("Is it arranged in ascending order?", check_order(items))

other_items = [12, 38, 25, 46, 59]

print("Another List:", other_items)
print("Is it arranged in ascending order?", check_order(other_items))


# PART 4 - CALCULATE TOTAL QUANTITY

def calculate_total(data):

    # Base case: No elements remain
    if data == []:
        return 0

    # Add the first element to the remaining total
    return data[0] + calculate_total(data[1:])


print("\nPART 4: Calculating Total Quantity")
print("Total Items:", calculate_total(items))


# PART 5 - FIND THE HIGHEST QUANTITY

def find_highest(data):

    # Base case: Only one element remains
    if len(data) == 1:
        return data[0]

    # Find the highest value in the remaining list
    maximum = find_highest(data[1:])

    # Compare the first element with the maximum
    if data[0] > maximum:
        return data[0]

    return maximum


print("\nPART 5: Finding Maximum Quantity")
print("Highest Quantity:", find_highest(items))


# FINAL SUMMARY

print("\n=====================================")
print("       INVENTORY ANALYSIS REPORT")
print("=====================================")

print("Head: First element of a list.")
print("Tail: Remaining elements of a list.")
print("Base Case: Condition that stops recursion.")
print("Sorted Check: Checks ascending order.")
print("Recursive Sum: Calculates the total.")
print("Maximum: Finds the largest element.")

print("=====================================")
