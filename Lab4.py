import random

class WumpusAgent:
    def __init__(self, world):
        self.world = world
        self.x = len(world)-1  # start at bottom-left
        self.y = 0
        self.visited = set()
        self.path = []
        self.has_gold = False
        self.max_steps = 50
        self.steps_taken = 0

    def get_adjacent(self):
        moves = []
        if self.x > 0: moves.append(("up", self.x-1, self.y))
        if self.x < len(self.world)-1: moves.append(("down", self.x+1, self.y))
        if self.y > 0: moves.append(("left", self.x, self.y-1))
        if self.y < len(self.world[0])-1: moves.append(("right", self.x, self.y+1))
        random.shuffle(moves)  # randomize exploration order
        return moves

    def perceive(self):
        percepts = {}
        for direction, nx, ny in self.get_adjacent():
            percepts[(nx, ny)] = self.world[nx][ny]
        return percepts

    def update_state(self, percepts):
        for (nx, ny), status in percepts.items():
            if status in ["Pit", "Wumpus"]:
                # Mark as dangerous - skip
                continue

    def choose_action(self, percepts):
        # First check if gold is here
        if self.world[self.x][self.y] == "Gold":
            return "grab"
        for direction, nx, ny in self.get_adjacent():
            if (nx, ny) not in self.visited and percepts[(nx, ny)] == "Empty":
                return direction
            if percepts[(nx, ny)] == "Gold":
                return direction
        return "do_nothing"

    def act(self, action):
        if action == "grab":
            self.has_gold = True
            print("💰 Gold grabbed!")
            return True
        elif action == "do_nothing":
            print("No safe moves left. ❌ Failure.")
            return False
        else:
                  
            # move: store current (old) position first
            old_pos = (self.x, self.y)
            if action == "up": self.x -= 1
            elif action == "down": self.x += 1
            elif action == "left": self.y -= 1
            elif action == "right": self.y += 1
            # append the old position so path is a stack of places to go back to
            self.path.append(old_pos)
            return True

    def return_to_start(self):
        print("\nReturning to start safely...")
        while self.path:
            self.x, self.y = self.path.pop()  # reverse steps
            print(f"Agent moved back to: ({self.x},{self.y})")
        if (self.x, self.y) == (len(self.world)-1, 0):
            print("✅ Returned to start safely. SUCCESS!")
        else:
            print("❌ Could not return to start.")

    def run(self):
        while self.steps_taken < self.max_steps:
            self.visited.add((self.x, self.y))
            print(f"\nStep {self.steps_taken+1}: Agent at ({self.x},{self.y})")
            percepts = self.perceive()
            print("Percepts around:", percepts)

            action = self.choose_action(percepts)
            print("Chosen Action:", action)

            if not self.act(action):
                break

            self.steps_taken += 1

            if self.has_gold:
                self.return_to_start()
                break

            input("Press Enter for next step...")  # pause for viewing

# Example World (4x4)
world = [
    ["Empty", "Pit",   "Empty", "Wumpus"],
    ["Empty", "Empty", "Gold",  "Empty"],
    ["Empty", "Pit",   "Empty", "Empty"],
    ["Start", "Empty", "Empty", "Empty"]
]

agent = WumpusAgent(world)
agent.run()
