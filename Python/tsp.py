import sys

def tsp(dist):
    n = len(dist)
    VISITED_ALL = (1 << n) - 1
    # Memoization table initialized with -1
    memo = [[-1] * (1 << n) for _ in range(n)]

    def solve(pos, mask):
        # Base case: all cities visited, return cost to go back to start (city 0)
        if mask == VISITED_ALL:
            return dist[pos][0]
        
        # Return already computed result
        if memo[pos][mask] != -1:
            return memo[pos][mask]

        ans = sys.maxsize
        # Try visiting every unvisited city
        for city in range(n):
            if (mask & (1 << city)) == 0:
                new_cost = dist[pos][city] + solve(city, mask | (1 << city))
                ans = min(ans, new_cost)

        memo[pos][mask] = ans
        return ans

    # Start at city 0 with bitmask 1 (only city 0 visited)
    return solve(0, 1)

if __name__ == "__main__":
    # Adjacency matrix representing distances between 4 cities
    graph = [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0]
    ]
    print(f"Minimum TSP Cost: {tsp(graph)}")
