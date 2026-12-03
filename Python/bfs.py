
# Python Program to Implement Breadth First Search (BFS)

# Function to perform BFS
def BFS(graph, start):

    # Create a visited set
    visited = set()

    # Create an empty queue
    queue = []

    # Mark starting vertex as visited
    visited.add(start)

    # Insert starting vertex into queue
    queue.append(start)

    print("\nBreadth First Search Traversal:")

    # Repeat until queue becomes empty
    while queue:

        # Remove the first element from queue
        vertex = queue.pop(0)

        # Display the current vertex
        print(vertex, end=" ")

        # Visit all adjacent vertices
        for neighbour in graph[vertex]:

            # Check whether neighbour is visited
            if neighbour not in visited:

                # Mark neighbour as visited
                visited.add(neighbour)

                # Insert neighbour into queue
                queue.append(neighbour)


# Main Program
print("===================================")
print(" BREADTH FIRST SEARCH (BFS)")
print("===================================")

# Read number of vertices
n = int(input("Enter the number of vertices: "))

# Create an empty graph
graph = {}

# Read adjacency list
for i in range(n):

    vertex = input("\nEnter vertex name: ")

    neighbours = input(
        "Enter adjacent vertices separated by spaces: "
    ).split()

    graph[vertex] = neighbours

# Read starting vertex
start = input("\nEnter starting vertex: ")

# Check starting vertex
if start in graph:

    # Call BFS function
    BFS(graph, start)

else:

    print("Starting vertex is not present in the graph!")

print("\n===================================")
print("       PROGRAM ENDED")
print("===================================")
