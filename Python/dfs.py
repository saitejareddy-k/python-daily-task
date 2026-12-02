def dfs_recursive(graph, node, visited=None):
    if visited is None:
        visited = set()

    # Mark the current node as visited and process it
    visited.add(node)
    print(node, end=" ")

    # Recur for all unvisited adjacent nodes
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited)

    return visited

# Example graph represented as an adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

dfs_recursive(graph, 'A')
# Output: A B D E F C
