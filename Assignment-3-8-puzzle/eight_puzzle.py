
import heapq

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def heuristic(state):
    distance = 0

    for i, value in enumerate(state):
        if value != 0:
            goal_index = value - 1

            current_row, current_col = divmod(i, 3)
            goal_row, goal_col = divmod(goal_index, 3)

            distance += (
                abs(current_row - goal_row)
                + abs(current_col - goal_col)
            )

    return distance

def get_neighbors(state):
    neighbors = []
    zero = state.index(0)

    row, col = divmod(zero, 3)

    moves = [
        (-1, 0),  
        (1, 0),   
        (0, -1),  
        (0, 1)    
    ]

    for dr, dc in moves:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_index = new_row * 3 + new_col

            new_state = list(state)

            new_state[zero], new_state[new_index] = (
                new_state[new_index],
                new_state[zero]
            )

            neighbors.append(tuple(new_state))

    return neighbors

def is_solvable(state):
    numbers = [x for x in state if x != 0]

    inversions = 0

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] > numbers[j]:
                inversions += 1

    return inversions % 2 == 0

def print_puzzle(state):
    for i in range(0, 9, 3):
        print(state[i:i + 3])
    print()


def solve_puzzle(start):
    if not is_solvable(start):
        print("Puzzle is not solvable.")
        return

    priority_queue = []
    counter = 0

    heapq.heappush(
        priority_queue,
        (heuristic(start), 0, counter, start)
    )

    g_cost = {start: 0}
    parent = {start: None}

    while priority_queue:
        f, g, _, current = heapq.heappop(priority_queue)

        if g != g_cost.get(current):
            continue

        if current == GOAL:
            path = []
            state = current

            while state is not None:
                path.append(state)
                state = parent[state]

            path.reverse()

            print("Solution found!")
            print("Number of moves:", len(path) - 1)

            for step, state in enumerate(path):
                print("Step", step)
                print_puzzle(state)

            return

        for neighbor in get_neighbors(current):
            new_g = g + 1

            if new_g < g_cost.get(neighbor, float("inf")):
                g_cost[neighbor] = new_g
                parent[neighbor] = current

                counter += 1

                new_f = new_g + heuristic(neighbor)

                heapq.heappush(
                    priority_queue,
                    (new_f, new_g, counter, neighbor)
                )

    print("No solution found.")

print("8 PUZZLE PROBLEM")
print("Enter 9 numbers (use 0 for blank space):")

try:
    start = tuple(map(int, input().split()))

    if len(start) != 9 or set(start) != set(range(9)):
        print("Invalid input! Enter numbers 0 to 8 exactly once.")
    else:
        solve_puzzle(start)

except ValueError:
    print("Please enter valid integers.")
