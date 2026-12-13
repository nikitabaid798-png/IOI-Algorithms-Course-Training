
# =================================
# RECURSION: STAIRS AND BRACKETS
# =================================
# Topics:
# Stair Climbing
# Recursive Solutions
# Understanding Call Trees
# Balanced Parentheses
# Generating Valid Brace Patterns

print("=================================")
print("RECURSION: STAIRS AND BRACKETS")
print("=================================")


# ---------------------------------
# PART 1 - INTRODUCTION TO STAIRS
# ---------------------------------

print("\nPART 1: Climbing the Stairs")
print("Choose to move either 1 or 2 steps.")
print("Find the total possible ways to reach the top.")


# ---------------------------------
# PART 2 - COUNTING STAIR CLIMBS
# ---------------------------------

def count_stairs(steps):

    if steps < 0:
        return 0

    if steps == 0:
        return 1

    way_one = count_stairs(steps - 1)
    way_two = count_stairs(steps - 2)

    return way_one + way_two


total_steps = 5

print("\nPART 2: Counting Stair Climbing Ways")
print("Total steps:", total_steps)
print("Possible ways:", count_stairs(total_steps))


# ---------------------------------
# PART 3 - UNDERSTANDING RECURSION
# ---------------------------------

def show_tree(steps, indent=""):

    print(indent + "count_stairs(" + str(steps) + ")")

    if steps < 0:
        print(indent + "Negative steps -> return 0")
        return 0

    if steps == 0:
        print(indent + "No steps remaining -> return 1")
        return 1

    first = show_tree(steps - 1, indent + "  ")
    second = show_tree(steps - 2, indent + "  ")

    result = first + second

    print(indent + "Result for " + str(steps) + " =", result)

    return result


print("\nPART 3: Recursive Call Tree")
show_tree(3)


# ---------------------------------
# PART 4 - INTRODUCTION TO BRACKETS
# ---------------------------------

print("\nPART 4: Balanced Brackets")
print("We will create valid combinations of { and }.")
print("Opening brackets must be placed before their matching closing brackets.")


# ---------------------------------
# PART 5 - GENERATING BRACE PATTERNS
# ---------------------------------

def make_braces(pattern, opened, closed, limit):

    if len(pattern) == limit * 2:
        print(pattern)
        return

    if opened < limit:
        make_braces(pattern + "{", opened + 1, closed, limit)

    if closed < opened:
        make_braces(pattern + "}", opened, closed + 1, limit)


number_pairs = 3

print("\nPART 5: Creating Balanced Brace Patterns")
print("Total brace pairs:", number_pairs)

make_braces("", 0, 0, number_pairs)


# ---------------------------------
# FINAL SUMMARY
# ---------------------------------

print("\n=================================")
print("RECURSION PROGRAM - SUMMARY")
print("=================================")

print("Stair climbing explores two possible moves.")
print("Recursive calls break the problem into smaller steps.")
print("A call tree displays the branching of recursive functions.")
print("Balanced brackets require correct opening and closing order.")
print("Each closing bracket must have a matching opening bracket.")

print("=================================")
