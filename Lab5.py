'''def find_path(graph, start, end, path=[]):
    path = path + [start]         					# add start node to current path
    if start == end:            					  # if start is the same as end
        return path           				    # we found the path, return it!
    if start not in graph:     					   # if start node has no neighbors
        return None             					  # no path from here, stop
    shortest = None
    for node in graph[start]:   					  # look at every neighbor of start
        if node not in path:     				 # avoid revisiting nodes (no loops)
            newpath = find_path(graph, node, end, path)  			# recursion!
            if shortest is None or len(newpath)<len(shortest):  				 # if no shortest path found yet
                shortest = newpath
    return shortest

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}
print(find_path(graph, 'A', 'F'))          '''


class DWGraph:
    def __init__(self):
        # Adjacency list representation of the directed weighted graph
        self.graph = {}

    def add_node(self, node):
        """Add a node to the graph if it doesn't already exist."""
        if node not in self.graph:
            self.graph[node] = {}

    def add_edge(self, u, v, cost):
        """Add a directed edge from u to v with the given cost."""
        if u not in self.graph:
            self.graph[u] = {}
        self.graph[u][v] = cost

    def find_path(self, start, end):
        """Find at least one path from start to end using DFS.
           Returns (path_list, total_cost) if found, else (None, None).
        """
        visited = set()

        def dfs(current, end, current_path, current_cost):
            # Base case: if current node is the destination
            if current == end:
                return current_path, current_cost

            visited.add(current)

            # Explore neighbors
            for neighbor, cost in self.graph.get(current, {}).items():
                if neighbor not in visited:
                    result = dfs(neighbor, end, current_path + [neighbor], current_cost + cost)
                    if result is not None:
                        return result

            visited.remove(current)
            return None

        return dfs(start, end, [start], 0)


# ==================== MAIN FUNCTION ====================

if __name__ == "__main__":
    g = DWGraph()

    # Add nodes A-F
    for node in ['A', 'B', 'C', 'D', 'E', 'F']:
        g.add_node(node)

    # Add edges with costs (directed)
    g.add_edge('A', 'B', 2)
    g.add_edge('A', 'C', 1)
    g.add_edge('B', 'C', 2)
    g.add_edge('B', 'D', 5)
    g.add_edge('C', 'D', 1)
    g.add_edge('C', 'F', 3)
    g.add_edge('D', 'C', 1)
    g.add_edge('D', 'E', 4)
    g.add_edge('E', 'F', 3)
    g.add_edge('F', 'C', 1)
    g.add_edge('F', 'E', 2)

    # Example: Find path from A to E
    path, cost = g.find_path('A', 'E')

    if path:
        print(f"Path found: {' -> '.join(path)}")
        print(f"Total cost: {cost}")
    else:
        print("No path found between the given nodes.")

