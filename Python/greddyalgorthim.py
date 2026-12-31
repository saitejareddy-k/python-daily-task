"""
GREEDY ALGORITHMS IN PYTHON
A greedy algorithm takes the best-looking choice at each step
and never goes back to change it.
"""
import heapq
from collections import Counter


# 1. Coin change (works for Indian coins/notes, not for every coin set)
def coin_change(amount, coins=(500, 200, 100, 50, 20, 10, 5, 2, 1)):
    used = {}
    for coin in sorted(coins, reverse=True):      # biggest first
        count, amount = divmod(amount, coin)
        if count:
            used[coin] = count
    return used


# 2. Activity selection: most non-overlapping activities
def activity_selection(activities):
    chosen, last_end = [], float("-inf")
    for name, start, end in sorted(activities, key=lambda a: a[2]):  # earliest end
        if start >= last_end:
            chosen.append(name)
            last_end = end
    return chosen


# 3. Fractional knapsack: items can be cut into parts
def fractional_knapsack(items, capacity):
    total, taken = 0.0, []
    for name, value, weight in sorted(items, key=lambda i: i[1] / i[2], reverse=True):
        if capacity == 0:
            break
        part = min(weight, capacity)
        total += value * part / weight
        capacity -= part
        taken.append((name, part))
    return total, taken


# 4. Job sequencing: one job per day, earn profit if done by its deadline
def job_sequencing(jobs):
    slots = [None] * max(deadline for _, deadline, _ in jobs)
    profit = 0
    for name, deadline, pay in sorted(jobs, key=lambda j: j[2], reverse=True):
        for day in range(deadline - 1, -1, -1):   # latest free day
            if slots[day] is None:
                slots[day] = name
                profit += pay
                break
    return [j for j in slots if j], profit


# 5. Huffman coding: short codes for frequent characters
def huffman_codes(text):
    if not text:
        return {}
    heap = [(freq, i, ch) for i, (ch, freq) in enumerate(Counter(text).items())]
    heapq.heapify(heap)
    order = len(heap)                             # tie-breaker
    while len(heap) > 1:
        f1, _, left = heapq.heappop(heap)
        f2, _, right = heapq.heappop(heap)
        heapq.heappush(heap, (f1 + f2, order, (left, right)))
        order += 1

    codes = {}

    def walk(node, code):
        if isinstance(node, str):
            codes[node] = code or "0"
        else:
            walk(node[0], code + "0")
            walk(node[1], code + "1")

    walk(heap[0][2], "")
    return codes


# 6. Dijkstra: shortest distances (no negative weights)
def dijkstra(graph, source):
    dist = {node: float("inf") for node in graph}
    dist[source] = 0
    queue = [(0, source)]
    while queue:
        d, node = heapq.heappop(queue)
        if d > dist[node]:
            continue
        for neighbour, weight in graph[node]:
            new = d + weight
            if new < dist[neighbour]:
                dist[neighbour] = new
                heapq.heappush(queue, (new, neighbour))
    return dist


# 7. Kruskal: minimum spanning tree (cheapest way to connect all nodes)
def kruskal(nodes, edges):
    parent = {n: n for n in nodes}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    tree, cost = [], 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):   # cheapest first
        a, b = find(u), find(v)
        if a != b:                                      # no cycle
            parent[a] = b
            tree.append((u, v, w))
            cost += w
    return tree, cost


# 8. Minimum platforms needed at a railway station
def min_platforms(arrivals, departures):
    arrivals, departures = sorted(arrivals), sorted(departures)
    busy = best = j = 0
    for time in arrivals:
        while departures[j] < time:
            busy -= 1
            j += 1
        busy += 1
        best = max(best, busy)
    return best


def title(text):
    print(f"\n{'=' * 45}\n{text}\n{'=' * 45}")


def main():
    title("1. Coin change for Rs 2786")
    for coin, count in coin_change(2786).items():
        print(f"Rs {coin} x {count}")

    title("2. Activity selection")
    print(activity_selection([("A", 1, 4), ("B", 3, 5), ("C", 0, 6), ("D", 5, 7),
                              ("E", 8, 9), ("F", 5, 9)]))

    title("3. Fractional knapsack (capacity 50)")
    value, taken = fractional_knapsack(
        [("Gold", 60, 10), ("Silver", 100, 20), ("Bronze", 120, 30)], 50)
    print("Value:", value, "| Taken:", taken)

    title("4. Job sequencing")
    jobs, profit = job_sequencing(
        [("J1", 2, 100), ("J2", 1, 19), ("J3", 2, 27), ("J4", 1, 25), ("J5", 3, 15)])
    print("Jobs:", jobs, "| Profit:", profit)

    title("5. Huffman coding for 'greedy algorithm'")
    for ch, code in sorted(huffman_codes("greedy algorithm").items(),
                           key=lambda x: (len(x[1]), x[0])):
        print(repr(ch), code)

    title("6. Dijkstra from A")
    graph = {"A": [("B", 4), ("C", 1)], "B": [("D", 1)],
             "C": [("B", 2), ("D", 5)], "D": []}
    print(dijkstra(graph, "A"))

    title("7. Kruskal minimum spanning tree")
    tree, cost = kruskal("ABCD", [("A", "B", 10), ("A", "C", 6), ("A", "D", 5),
                                  ("B", "D", 15), ("C", "D", 4)])
    print("Edges:", tree, "| Cost:", cost)

    title("8. Minimum platforms")
    print(min_platforms([900, 940, 950, 1100, 1500, 1800],
                        [910, 1200, 1120, 1130, 1900, 2000]))


if __name__ == "__main__":
    main()
