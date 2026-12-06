# CPSC 335 Final Project Report

## ShipSmart - Same-Day Delivery Optimization

Edwin Segovia & Yannick Mangelschots

## 1. Team and project

- Project option: ShipSmart
- Student A (Parts 1, 2, 3, 7): Edwin Segovia
- Student B (Parts 4, 5, 6): Yannick Mangelschots

  We chose ShipSmart because it addresses a real-world logistics problem involving order prioritization, delivery planning, and limited transportation resources. These are the kinds of challenges large companies like Amazon face when managing deliveries.

## 2. Links

- Live app (Streamlit Community Cloud): https://cpsc335-shipsmart.streamlit.app/
- GitHub repository: https://github.com/EdSego/CPSC335-ShipSmart.git

## 3. Self-check result

![alt text](image.png)

## 4. Big-O table

| Part | Function           | Time complexity                                 | One sentence: why                                                                                                                      |
| ---- | ------------------ | ----------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| 1    | build_index        | O(n)                                            | It goes through all n items once to build the index.                                                                                   |
| 2    | merge_sort         | O(n log n)                                      | It repeatedly divides the list in half and merges the sorted parts.                                                                    |
| 2    | lower_bound        | O(log n)                                        | It cuts the search range in half during each step.                                                                                     |
| 3    | MinHeap.push / pop | O(log n)                                        | Each operation moves an item up or down the heap, which has a height of log n.                                                         |
| 4    | greedy_select      | O(n log n)                                      | It sorts the n items and then checks each item once.                                                                                   |
| 5    | dp_select          | O(n\*capacity)                                  | It fills a table with n rows and capacity + 1 columns.                                                                                 |
| 6    | bfs_reachable      | O(V+E)                                          | It visits each vertex (V) and checks each edge (E) at most once.                                                                       |
| 6    | dijkstra           | O((V+E) log V)                                  | It uses a min-heap to process V vertices and examine E edges while updating distances.                                                 |
| 6    | mst_kruskal        | O(E log E)                                      | It sorts the E edges (connections between vertices) by cost and checks them to build the minimum spanning tree.                        |
| 7    | kmp_search         | O(n+m)                                          | It preprocesses the pattern and searches the text without repeatedly checking previous characters.                                     |
| 8    | tour_brute_force   | O(n!)                                           | It checks all n! possible arrangements of the stops, where n! (factorial) means multiplying n by every positive whole number below it. |
| 8    | tour_heuristic     | O(n^2) nearest neighbor + O(n^3) per 2-opt pass | Nearest neighbor checks the remaining stops, while 2-opt tests possible route reversals and recalculates each route's cost.            |

## 5. Doubling test (Speed report tab)

Merge Sort: ![alt text](image-1.png)

dp_select: ![alt text](image-2.png)

- What ratio do you see when n doubles?

Ratio ~2

- Does it match your Big-O? If not, why might that be?

Yes, a ratio of about 2 is reasonable for both algorithms if the input size doubles. merge_sort grows slightly faster than 2, while dp_select grows about 2 if only the number of items doubles and capacity stays the same. Small test sizes and computer performance can cause slightly different results.

## 6. Greedy vs dynamic programming

Express van weight limit (kg): 48

Candidates to consider (top of the priority list): 16

Delivery Values:

Greedy: 238

DP: 273

DP delivered 35 more delivery value than greedy. Greedy chose items based on the best value-to-weight ratio, but that did not result in the best overall combination. DP considered different combinations of items and found a better way to use the 48 kg weight limit. Greedy's choice was worse because it picked items with the highest value-to-weight ratio first, without considering the best combination of items. This caused it to miss a combination that could fit within the 48 kg limit and give a higher total value.

## 7. The NP-hard part

- Up to how many stops does brute force finish in under 5 seconds on your laptop?

At 9 stops, brute force finishes in 1.092 seconds

- In one example, how far was the heuristic from the exact answer?
  Example:

Heuristic route: SoCal Fulfillment Center → College Park → Pioneer Apartments → Union Square → Lakeview → Imperial Hwy Shops → Cedar Ridge → Downtown Lofts → Riverbend → SoCal Fulfillment Center

Heuristic: 112 min

Brute Force: 110 min

In this example, the heuristic was 2 minutes away from the optimal solution, approximately 1.82% longer than the brute-force route. Although the heuristic found a near-optimal route, it does not guarantee the best solution for every possible dataset.

- In 2-3 sentences: why can't we use brute force for 50 stops?

Brute force is too slow for 50 stops because it has to check every possible order of the stops (50!). The number of possible routes grows extremely fast, making it take an unrealistic amount of time to check them all. That's why we use heuristics to find a good route much faster.

## 8. Limitations

1. The app uses simulated data, so the item values and weights may not match real world delivery situations.
2. The app uses algorithms that may not always find the best solution, such as the greedy algorithm and the heuristic algorithm.

## 9. Contributions

Edwin - I was responsible for implementing and testing parts 1,2,3, and 7. I also contributed to Part 8 and the report. Lastly, I managed the GitHub repository and deployed the completed application using Streamlit Community Cloud.

Yannick - I was responsible for parts 4, 5, and 6 where I worked on the greedy selection, dynamic programming, and graph algorithms. I also wrote most of the report.
