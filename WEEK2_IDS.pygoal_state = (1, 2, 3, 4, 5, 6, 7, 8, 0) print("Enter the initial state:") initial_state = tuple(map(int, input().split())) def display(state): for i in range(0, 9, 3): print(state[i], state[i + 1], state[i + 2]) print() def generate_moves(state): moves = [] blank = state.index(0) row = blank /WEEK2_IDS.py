goal_state = (1, 2, 3,
4, 5, 6,
7, 8, 0)
print("Enter the initial state:")
initial_state = tuple(map(int, input().split()))
def display(state):
for i in range(0, 9, 3):
print(state[i], state[i + 1], state[i + 2])
print()
def generate_moves(state):
moves = []
blank = state.index(0)
row = blank // 3
col = blank % 3
if row > 0:
new_state = list(state)
new_state[blank], new_state[blank - 3] = new_state[blank - 3], new_state[blank]
moves.append(tuple(new_state))
if row < 2:
new_state = list(state)
new_state[blank], new_state[blank + 3] = new_state[blank + 3], new_state[blank]
moves.append(tuple(new_state))
if col > 0:
new_state = list(state)
new_state[blank], new_state[blank - 1] = new_state[blank - 1], new_state[blank]
moves.append(tuple(new_state))
if col < 2:
new_state = list(state)
new_state[blank], new_state[blank + 1] = new_state[blank + 1], new_state[blank]
moves.append(tuple(new_state))
return moves
def depth_limited_search(state, depth, path, states):
states.append(state)
if state == goal_state:
return True
if depth == 0:
return False
for next_state in generate_moves(state):
if next_state not in path:
path.add(next_state)
if depth_limited_search(next_state, depth - 1, path, states):
return True
path.remove(next_state)
return False
def ids():



depth = 0
while True:
print("Searching at depth:", depth)
print("States explored at this depth:")
path = {initial_state}
states = []
if depth_limited_search(initial_state, depth, path, states):
for i, state in enumerate(states):
print("\nState", i + 1)
display(state)
print("Goal State Reached!")
return
for i, state in enumerate(states):
print("\nState", i + 1)
display(state)
depth = depth + 1
print("\nInitial State:")
display(initial_state)
print("Goal State:")
display(goal_state)
print("Applying Iterative Deepening Search...\n")
ids()
