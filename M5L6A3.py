
# 03-recursion-tree.py
# Topic: Understanding Grid Paths Through Recursion

def find_routes(rows, columns):

    if rows == 1 or columns == 1:
        return 1

    down = find_routes(rows - 1, columns)
    right = find_routes(rows, columns - 1)

    return down + right


input("Let's calculate different routes through a grid! Press Enter ")

print("Routes in a 3 x 3 grid:", find_routes(3, 3))
print("Routes in a 4 x 4 grid:", find_routes(4, 4))

grid_size = int(input("Enter grid size for rows and columns (try 5 or 6): "))

prediction = input("How many possible routes do you expect? ")

input("Every recursive call explores two directions: right and down. Press Enter ")

result = find_routes(grid_size, grid_size)

print("Total routes in the grid:", result)
print("Your prediction:", prediction)
