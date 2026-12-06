"""
core.py - THE ALGORITHM ENGINE  (CPSC 335 Final Project)

This is the file you complete. Every project option (GridRestore, ShipSmart,
BloodLink) uses these SAME functions, so the app works as soon as they do.

    Part 1  build_index                      hash table + duplicate check
    Part 2  merge_sort, lower_bound          divide & conquer sort, binary search
    Part 3  MinHeap                          priority queue
    Part 4  greedy_select                    greedy algorithm
    Part 5  dp_select                        dynamic programming (0/1 knapsack)
    Part 6  bfs_reachable, dijkstra, mst_kruskal   graph algorithms
    Part 7  kmp_search                       string matching
    Part 8  tour_brute_force, tour_heuristic an NP-hard problem (TSP)

RULES (checked by check_project.py):
  * Write the algorithms yourself. Inside this file do NOT use:
    sorted(), .sort(), heapq, bisect, str.find(), str.index(), str.count(), re.
  * dict, set, list, collections.deque and itertools.permutations ARE allowed.
  * Do not change any function name or its inputs/outputs. The app and the
    tests depend on them.

Delete each `raise NotImplementedError(...)` line when you write that function.
Run  python check_project.py  to see which parts pass.
"""

from collections import deque
from itertools import permutations
import time


# =====================================================================
# PART 1 - Hash table lookup                              (Weeks 2, 11)
# =====================================================================
def build_index(records, key):
    """Index records by record[key] and find duplicate keys.

    records : list of dicts, e.g. [{"id": "A", ...}, {"id": "B", ...}]
    key     : the field to index by, e.g. "id"

    Return (index, duplicates)
      index      : dict  key value -> record   (keep the FIRST record seen)
      duplicates : list of key values seen more than once, in the order found

    Example: records with ids A, B, A  ->  ({"A": ..., "B": ...}, ["A"])
    Target: expected O(n) time.
    """
    # Initialize empty dictionary and list
    index = {}
    duplicates = []
    # Loop through the records
    for record in records:
        # Check whether the key already exist in our index
        if record[key] not in index:
            # If it doesn't exist, add the record to the dictionary.
            # The key value becomes the dictionary key.
            # and the entire record becomes its value
            index[record[key]] = record
        else:
            # If the ID already exists, add it to the duplicates list.
            # Do not replace the original record in the dictionary.
            duplicates.append(record[key])

    return (index,duplicates)



# =====================================================================
# PART 2 - Merge sort and binary search                        (Week 4)
# =====================================================================
def merge_sort(items, key=lambda x: x):
    """Return a NEW list with the items sorted by key(item), smallest first.

    Must be STABLE: items with equal keys keep their original order.
    Steps: 1) a list of 0 or 1 items is already sorted
           2) split in half and merge_sort each half (recursion)
           3) merge the two sorted halves: repeatedly take the smaller front item
              (when the keys are equal, take from the LEFT half -> stable)
    Target: O(n log n).
    """
    # 1) Base case
    if len(items) <= 1:
        return items[:]
    # 2) Divide the list in half
    mid = len(items) // 2
    left = items[:mid]
    right = items[mid:]

    # Recursively sort each half. 
    # Assign each sorted list back to left and right
    left = merge_sort(left,key)
    right = merge_sort(right,key)

    l = 0
    r = 0
    merged = []

    # Comparison 
    while l < len(left) and r < len(right):
        if key(left[l]) <= key(right[r]):
            merged.append(left[l])
            l += 1
        else:
            merged.append(right[r])
            r += 1
    while l < len(left):
        merged.append(left[l])
        l += 1
    while r < len(right):
        merged.append(right[r])
        r += 1
    return merged



def lower_bound(sorted_items, target, key=lambda x: x):
    """Binary search on a list already sorted by key.

    Return the FIRST index i where key(sorted_items[i]) >= target.
    If every item is smaller than target, return len(sorted_items).

    Example: [1, 3, 3, 5, 9] with target 3 -> 1,  target 4 -> 3,  target 10 -> 5
    Target: O(log n).  Keep two pointers lo, hi and halve the range each step.
    """
    # Initialize two pointers to define our search range.
    # lo starts at index 0.
    # hi starts at the length of the list (exclusive).
    # Example: [1, 3, 3, 5, 9] -> lo = 0, hi = 5
    lo = 0
    hi = len(sorted_items)

    # Continue searching while the range is not empty
    # Stop when lo and hi meet
    while lo < hi:
        # Calculate mid point. 
        mid = (lo + hi) // 2
        # Use key to get value being compared.
        # If the middle value is smaller than target
        # eleminate mid and everything to the left.
        if key(sorted_items[mid]) < target:
            lo = mid + 1
        # If mid is >= target
        # keep mid as a possible answer and search the left
        else: 
            hi = mid
    # Both pointers identify the first position
    # where the value is >= target        
    return lo



# =====================================================================
# PART 3 - Priority queue (binary min-heap)                    (Week 11)
# =====================================================================
class MinHeap:
    """A binary min-heap of (priority, item) pairs stored in a Python list.

    The SMALLEST priority comes out first. Priorities may be numbers or tuples.
    When two priorities are equal, the item pushed FIRST comes out first.
    Hint: store entries as (priority, counter, item) and compare (priority, counter).

    For index i: parent = (i - 1) // 2, children = 2*i + 1 and 2*i + 2.
    """

    def __init__(self):
        self._a = []          # the heap array
        self._count = 0       # insertion counter for tie-breaking

    def __len__(self):
        return len(self._a)

    def push(self, priority, item):
        """Add an item. Append at the end, then 'bubble up'. O(log n)."""
        # Create an entry with using the arguments priority, count, and items
        entry = (priority,self._count,item)
        # increment count for next insertion
        self._count += 1
        # add the entry to the heap
        self._a.append(entry)
        # get index of latest inserted entry
        i = len(self._a) - 1
        while i > 0:
            parent = (i-1) // 2
            # Compare both the priority and counter
            if self._a[i][:2] < self._a[parent][:2]:
                self._a[i],self._a[parent] = self._a[parent],self._a[i]
                i = parent
            else:
                break

    def peek(self):
        """Return (priority, item) with the smallest priority without removing it.
        Raise IndexError if the heap is empty. O(1)."""
        # check if empty
        if len(self._a) == 0:
            raise IndexError("Peek from empty heap")
        # Unpack the tuple from the first entry in the heap
        priority, counter, item = self._a[0]
        # return only priority and item
        return (priority,item)

    def pop(self):
        """Remove and return (priority, item) with the smallest priority.
        Move the last entry to the top, then 'bubble down'.
        Raise IndexError if the heap is empty. O(log n)."""
        if len(self._a) == 0:
            raise IndexError("Pop from empty heap")
        # Save the smallest-priority entry 
        root = self._a[0]

        # Remove last entry from heap
        last = self._a.pop()

        # Move last entry to the root
        if len(self._a) > 0:
            self._a[0] = last
            i = 0

            # Bubble down until priority is restored

            while True:
                left = 2 * i + 1
                right = 2 * i + 2
                smallest = i

                if left < len(self._a):
                    if self._a[left][:2] < self._a[smallest][:2]:
                        smallest = left
                # Check whether the right child is smaller
                if right < len(self._a):
                    if self._a[right][:2] < self._a[smallest][:2]:
                        smallest = right

                # If the parent is already smallest, stop
                if smallest == i:
                    break

                # Swap the parent with the smaller child
                self._a[i], self._a[smallest] = (
                    self._a[smallest], self._a[i]
                )

                # Continue checking from the new position
                i = smallest
        return(root[0],root[2])


# =====================================================================
# PART 4 - Greedy                                               (Week 5)
# =====================================================================
def greedy_select(items, capacity):
    """Greedy choice: best value per unit of weight first.

    items    : list of dicts {"id": ..., "weight": positive int, "value": number}
    capacity : int, the most total weight you may take

    1) order the items by value / weight, highest first (use YOUR merge_sort;
       equal ratios keep their original order)
    2) walk that order and take every item that still fits

    Return (chosen_ids, total_value, total_weight), chosen_ids in the order taken.
    Target: O(n log n).
    """
    # Create a new list so we do not change the original items.
    items_copy = []

    for item in items:
        items_copy.append(item)

    # Sort by value / weight, highest ratio first.
    # merge_sort sorts smallest first, so we use a negative ratio.
    def get_ratio(item):
        return -(item["value"] / item["weight"])

    items_copy = merge_sort(items_copy, key=get_ratio)

    # Keep track of the selected items and totals.
    chosen_ids = []
    total_value = 0
    total_weight = 0

    # Go through the sorted items.
    for item in items_copy:

        # Check whether this item fits in the remaining capacity.
        if total_weight + item["weight"] <= capacity:

            # Take the item.
            chosen_ids.append(item["id"])
            total_value += item["value"]
            total_weight += item["weight"]

    return chosen_ids, total_value, total_weight

    #raise NotImplementedError("Part 4: greedy_select")


# =====================================================================
# PART 5 - Dynamic programming: 0/1 knapsack                (Weeks 6-7)
# =====================================================================
def dp_select(items, capacity):
    """Same input and output as greedy_select, but always the BEST total value.

    Table: best[i][c] = best value using only the first i items with capacity c
      best[0][c] = 0
      best[i][c] = best[i-1][c]                                  (skip item i)
                   or best[i-1][c - w] + v   if w <= c           (take item i)
    Then walk back from best[n][capacity] to find which items were taken.

    Return (chosen_ids, total_value, total_weight). chosen_ids in the same order
    as the items list. Target: O(n * capacity) time.
    """
    # Get the number of items.
    n = len(items)

    # Create a table with (n + 1) rows and (capacity + 1) columns.
    # Every position starts at 0.
    best = []

    for i in range(n + 1):
        row = []
        for c in range(capacity + 1):
            row.append(0)
        best.append(row)

    # Fill in the table.
    for i in range(1, n + 1):

        # Get the current item's weight and value.
        weight = items[i - 1]["weight"]
        value = items[i - 1]["value"]

        for c in range(capacity + 1):

            # Option 1: Skip the current item.
            best[i][c] = best[i - 1][c]

            # Option 2: Take the current item if it fits.
            if weight <= c:
                take_value = best[i - 1][c - weight] + value

                # Keep whichever option gives the higher value.
                if take_value > best[i][c]:
                    best[i][c] = take_value

    # Walk backwards through the table to find selected items.
    chosen_ids = []
    total_weight = 0
    total_value = 0

    c = capacity

    for i in range(n, 0, -1):

        # If the value changed, the current item was taken.
        if best[i][c] != best[i - 1][c]:

            item = items[i - 1]

            chosen_ids.append(item["id"])
            total_weight += item["weight"]
            total_value += item["value"]

            # Reduce the remaining capacity.
            c -= item["weight"]

    # The backwards search found items in reverse order.
    # Reverse the list to match the original items order.
    chosen_ids.reverse()

    return chosen_ids, total_value, total_weight
    #raise NotImplementedError("Part 5: dp_select")


# =====================================================================
# PART 6 - Graphs                                           (Weeks 9-10)
# graph format: dict  node -> list of (neighbor, weight), undirected
# =====================================================================
def bfs_reachable(graph, start, blocked_edge=None):
    """Breadth-first search from start.

    blocked_edge : None, or a pair (u, v) that may NOT be used in either
                   direction (for example a broken line or a closed road).

    Return a dict  node -> number of hops from start  for every reachable node
    (start itself has 0). Use collections.deque as the queue. Target: O(V + E).
    """
    from collections import deque

    # Store the distance (number of hops) from the start node.
    distances = {start: 0}

    # Create a queue and add the starting node.
    queue = deque()
    queue.append(start)

    # Continue until there are no more nodes to visit.
    while queue:

        # Remove the first node from the queue.
        current = queue.popleft()

        # Look at all neighbors of the current node.
        for neighbor, weight in graph[current]:

            # Skip the edge if it is blocked.
            if blocked_edge is not None:
                if ((current, neighbor) == blocked_edge or
                    (neighbor, current) == blocked_edge):
                    continue

            # Only visit nodes we have not visited before.
            if neighbor not in distances:

                # Record the number of hops from the start.
                distances[neighbor] = distances[current] + 1

                # Add the neighbor to the queue.
                queue.append(neighbor)

    return distances

    #raise NotImplementedError("Part 6: bfs_reachable")


def dijkstra(graph, start):
    """Shortest paths from start (all weights >= 0). Use YOUR MinHeap.

    Return (dist, prev)
      dist[node] : length of the shortest path from start
      prev[node] : the node just before it on that path (prev[start] = None)
    Only reachable nodes appear in dist and prev. Target: O((V + E) log V).
    """
    # Store the shortest known distances.
    dist = {start: 0}

    # Store the previous node on each shortest path.
    prev = {start: None}

    # Create the MinHeap.
    heap = MinHeap()

    # Add the starting node with distance 0.
    heap.push(0, start)

    # Continue until the heap is empty.
    while len(heap) > 0:

        # Get the node with the smallest distance.
        current_distance, current = heap.pop()

        # Skip outdated entries in the heap.
        if current_distance != dist[current]:
            continue

        # Check all neighbors.
        for neighbor, weight in graph[current]:

            # Calculate the distance through the current node.
            new_distance = current_distance + weight

            # Check if this is a new or shorter path.
            if neighbor not in dist or new_distance < dist[neighbor]:

                # Update the shortest distance.
                dist[neighbor] = new_distance

                # Remember where we came from.
                prev[neighbor] = current

                # Add the updated distance to the heap.
                heap.push(new_distance, neighbor)

    return dist, prev
    #raise NotImplementedError("Part 6: dijkstra")


def path_to(prev, target):
    """GIVEN (do not change). Rebuild the path start -> target from prev."""
    if target not in prev:
        return []
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    path.reverse()
    return path


def mst_kruskal(nodes, edges):
    """Minimum spanning tree with Kruskal's algorithm + union-find.

    nodes : list of node ids
    edges : list of (u, v, cost)

    Sort the edges by cost (YOUR merge_sort), then add each edge whose ends are
    in different components. Return (tree_edges, total_cost), tree_edges as
    (u, v, cost) in the order added. Target: O(E log E).
    """
    # Sort edges by cost, smallest first.
    sorted_edges = merge_sort(edges, key=lambda edge: edge[2])

    # Give every node its own group.
    parent = {}
    rank = {}

    for node in nodes:
        parent[node] = node
        rank[node] = 0

    # Store the selected edges and total cost.
    tree_edges = []
    total_cost = 0

    # Check edges from cheapest to most expensive.
    for u, v, cost in sorted_edges:

        # Find the root of the first node.
        root_u = u
        while parent[root_u] != root_u:
            root_u = parent[root_u]

        # Find the root of the second node.
        root_v = v
        while parent[root_v] != root_v:
            root_v = parent[root_v]

        # Only connect nodes from different groups.
        if root_u != root_v:

            # Combine the two groups using their ranks.
            if rank[root_u] < rank[root_v]:
                parent[root_u] = root_v

            elif rank[root_u] > rank[root_v]:
                parent[root_v] = root_u

            else:
                parent[root_v] = root_u
                rank[root_u] += 1

            # Add the edge to the minimum spanning tree.
            tree_edges.append((u, v, cost))
            total_cost += cost

        # Stop when we have enough edges.
        if len(tree_edges) == len(nodes) - 1:
            break

    return tree_edges, total_cost
    #raise NotImplementedError("Part 6: mst_kruskal")


# =====================================================================
# PART 7 - String matching                                     (Week 12)
# =====================================================================
def kmp_search(text, pattern):
    """Knuth-Morris-Pratt. Return a list of EVERY start index where pattern
    occurs in text, overlapping matches included. Empty pattern -> [].

    Example: kmp_search("aaaa", "aa") -> [0, 1, 2]
    1) build the failure table: fail[i] = length of the longest proper prefix of
       pattern[:i+1] that is also a suffix of it
    2) scan the text once, never moving backwards in the text
    Target: O(n + m).  Do not use str.find, str.index, `in` on strings, or re.
    """
    # check if pattern is empty
    # if so return empty array
    if pattern == "":
        return []
    # length of pattern
    m = len(pattern)
    # initialize lps with all zeros
    lps = [0]*m

    # length of the matching prefix
    length = 0
    # begin at index 1 because lps[0] is 0
    i = 1
    # building the lps array
    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length == 0:
                lps[i] = 0
                i += 1
            else:
                length = lps[length - 1]

    # search the text 
    matches = []
    i = 0
    j = 0

    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1
            # if j is the length of the pattern
            if j == m:
                matches.append(i - j)
                j = lps[j - 1]
        else:
            if j > 0: 
                # use previous matched characters
                j = lps[j - 1]
            else:
                i += 1
    return matches                


# =====================================================================
# PART 8 - An NP-hard problem: the shortest tour (TSP)          (Week 14)
# dist format: dist[a][b] = travel cost from place a to place b
# =====================================================================
def tour_cost(order, dist):
    """GIVEN (do not change). Cost of order[0] -> ... -> order[-1] -> order[0]."""
    return sum(dist[order[i]][order[(i + 1) % len(order)]] for i in range(len(order)))


def tour_brute_force(start, stops, dist):
    """EXACT answer: try every order of the stops (itertools.permutations).

    Each tour begins at start, visits every stop once, and returns to start.
    Return (order, cost) where order is a list beginning with start
    (do not repeat start at the end). If stops is empty return ([start], 0).
    Target: O(n!) - only for about 9 stops or fewer.
    """
    # Check if stops is empty
    if len(stops) == 0:
        return([start],0)

    # Initialize the best order and cost as none
    # Use this as a baseline to compare
    best_order = None
    best_cost = None

    # Generate every possible order of the delivery stops.
    for perm in permutations(stops):
        # Convert the pemutation into a list and add
        # The starting location at the beginning.
        order = [start] + list(perm)

        # Calculate the best cost
        cost = tour_cost(order,dist)
        # The first route becomes our initial best route
        # Update only if another cheaper route is found. 
        if best_cost is None or cost < best_cost:
            best_cost = cost
            best_order = order
    return (best_order, best_cost)
    


def tour_heuristic(start, stops, dist):
    """FAST answer: nearest neighbor, then 2-opt improvement.

    1) nearest neighbor: from start, always go to the closest unvisited stop
    2) 2-opt: try reversing every segment order[i..j] (i >= 1, so start stays
       first); keep a reversal if it makes the tour shorter; repeat until no
       reversal helps
    Return (order, cost) in the same format as tour_brute_force.
    """
    # Check if there are no delivery stops,
    # return the starting location
    if len(stops) == 0:
        return([start],0)
    # Start our route at the starting location
    order = [start]

    # Keep track of which stops are still available
    unvisited = list(stops)

    # Track current location as we visit each stop.
    current_location = start

    while len(unvisited) > 0:
        # Assuming the first unvisited stop is the closest
        nearest = unvisited[0]

        # Compare the distance to every remaining stop.
        for stop in unvisited:
            if dist[current_location][stop] < dist[current_location][nearest]:
                nearest = stop
        # Add the closest stop to the route        
        order.append(nearest)

        # Remove the stop so we don't visit it again.
        unvisited.remove(nearest)
        # Update our location for the next iteration.
        current_location = nearest
    # Phase 2: 2-opt 
    # Calculate the total cost
    best_cost = tour_cost(order,dist)

    improved = True

    while improved:
        # Assuming no improvement exists at the start of each pass. 
        improved = False
        # Start at index 1 to keep the
        # starting locaiton fixed.
        for i in range(1, len(order)-1):
            # j is after i
            for j in range(i + 1, len(order)):
                # Reverse the section from i to j
                new_order = (
                    order[:i]
                    + order[i:j+1][::-1]
                    + order[j+1:]
                )
                # Calculate the cost of new route
                new_cost = tour_cost(new_order,dist)
                # Keep the new route only if it is shorter
                if new_cost < best_cost:
                    order = new_order
                    best_cost = new_cost
                    improved = True


    return (order,best_cost)


# =====================================================================
# GIVEN - timing helper for the speed report               (Weeks 3, 13)
# =====================================================================
def time_it(func, *args, repeat=3):
    """GIVEN (do not change). Best wall-clock time in seconds over `repeat` runs."""
    best = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        func(*args)
        t = time.perf_counter() - t0
        best = t if best is None or t < best else best
    return best
