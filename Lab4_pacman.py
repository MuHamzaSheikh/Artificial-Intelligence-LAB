from collections import deque

# 4x4 Grid Environment
GRID_SIZE = 4

# Define environment
walls = set()  # no walls for simplicity
food = {1, 2, 5, 7, 10, 12, 15}   # normal food cells
power_pellets = {6, 9}            # cherries
ghosts = {11, 14}                 # ghost positions

# Agent state
class Pacman:
    def __init__(self, start=0):
        self.position = start
        self.powered = False
        self.collected = set()

    def possible_moves(self, pos):
        """Return valid moves from current position."""
        moves = []
        row, col = divmod(pos, GRID_SIZE)
        if row > 0: moves.append(pos - GRID_SIZE)   # up
        if row < GRID_SIZE - 1: moves.append(pos + GRID_SIZE)  # down
        if col > 0: moves.append(pos - 1)  # left
        if col < GRID_SIZE - 1: moves.append(pos + 1)  # right
        return [m for m in moves if m not in walls]

    def update_state(self):
        """Eat food or power pellets if present."""
        if self.position in power_pellets:
            self.powered = True
            self.collected.add(self.position)
        elif self.position in food:
            self.collected.add(self.position)

    def is_goal_state(self):
        return (food | power_pellets).issubset(self.collected)

# Goal-based search agent
def bfs_search(start=0):
    pacman = Pacman(start)
    queue = deque([(start, [], set())])  # (position, path, collected)
    
    while queue:
        pos, path, collected = queue.popleft()
        pacman.position = pos
        pacman.collected = collected.copy()
        pacman.update_state()

        # Goal check
        if pacman.is_goal_state():
            return path + [pos]

        for move in pacman.possible_moves(pos):
            # Ghost check
            if move in ghosts and not pacman.powered:
                continue
            queue.append((move, path + [pos], pacman.collected))
    return None

# Run Pacman agent
solution_path = bfs_search()
print("Pacman Path:", solution_path)
