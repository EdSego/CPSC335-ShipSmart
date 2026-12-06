# CPSC 335 Final Project Report

Export this file as a PDF named `Report_<Theme>_<LastName1>_<LastName2>.pdf` and submit it on Canvas.

## 1. Team and project

- Project option: ShipSmart
- Student A (Parts 1, 2, 3, 7): Edwin Segovia
- Student B (Parts 4, 5, 6): Yannick Mangelschots
- Why we chose this project (2-3 sentences):
  We chose ShipSmart because it addresses a real-world logistics problem involving order prioritization, delivery planning, and limited transportation resources. These are the kinds of challenges large companies like Amazon face when managing deliveries.

## 2. Links

- Live app (Streamlit Community Cloud): https://cpsc335-shipsmart.streamlit.app/
- GitHub repository: https://github.com/EdSego/CPSC335-ShipSmart.git

## 3. Self-check result

Paste a screenshot of `python check_project.py` (the summary lines).

![alt text](image.png)

## 4. Big-O table

| Part | Function           | Time complexity | One sentence: why |
| ---- | ------------------ | --------------- | ----------------- |
| 1    | build_index        |    O(n)         | It goes through all n items once to build the index.                  |
| 2    | merge_sort         |    O(n log n)   | It repeatedly divides the list in half and merges the sorted parts.                  |
| 2    | lower_bound        |    O(log n)     | It cuts the search range in half during each step.                  |
| 3    | MinHeap.push / pop |    O(log n)     | Each operation moves an item up or down the heap, which has a height of log n.                  |
| 4    | greedy_select      |    O(n log n)   | It sorts the n items and then checks each item once.                  |
| 5    | dp_select          |    O(n*capacity)| It fills a table with n rows and capacity + 1 columns.                  |
| 6    | bfs_reachable      |    O(V+E)       | It visits each vertex (V) and checks each edge (E) at most once.                  |
| 6    | dijkstra           |    O((V+E) log V)| It uses a min-heap to process V vertices and examine E edges while updating distances.                  |
| 6    | mst_kruskal        |    O(E log E)   | It sorts the E edges (connections between vertices) by cost and checks them to build the minimum spanning tree.                  |
| 7    | kmp_search         |    O(n+m)       | It preprocesses the pattern and searches the text without repeatedly checking previous characters.                  |
| 8    | tour_brute_force   |    O(n!)      | It checks all n! possible arrangements of the stops, where n! (factorial) means multiplying n by every positive whole number below it.|
| 8    | tour_heuristic     |    O(n^2)          | It compares possible stop choices and route reversals to improve the tour.                  |

## 5. Doubling test (Speed report tab)

Run the doubling test for TWO functions. For each, paste the table (or a screenshot) and answer:

Merge Sort: ![alt text](image-1.png)

dp_select: ![alt text](image-2.png)

- What ratio do you see when n doubles?

Ratio ~2
- Does it match your Big-O? If not, why might that be?

Yes, a ratio of about 2 is reasonable for both algorithms if the input size doubles. merge_sort grows slightly faster than 2, while dp_select grows about 2 if only the number of items doubles and capacity stays the same. Small test sizes and computer performance can cause slightly different results.


## 6. Greedy vs dynamic programming

Using your app, describe one setting where greedy loses to DP. Give the numbers from both, and explain in your own words why greedy's choice was worse.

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

Heuristic route: SoCal Fulfillment Center → Imperial Hwy Shops → Lakeview → Pioneer Apartments → Old Town → Downtown Lofts → Cedar Ridge → Harbor Plaza → College Park → SoCal Fulfillment Center

Heuristic: 95 min

Brute Force: 93 min

Brute Force was 2 minutes faster than Heuristic
- In 2-3 sentences: why can't we use brute force for 50 stops?

Brute force is too slow for 50 stops because it has to check every possible order of the stops (50!). The number of possible routes grows extremely fast, making it take an unrealistic amount of time to check them all. That's why we use heuristics to find a good route much faster.

## 8. Limitations

Two limitations of your app or of the simulated data.
1. The app uses simulated data, so the item values and weights may not match real world delivery situations.
2. The app uses algorithms that may not always find the best solution, such as the greedy algorithm and the heuristic algorithm.

## 9. Contributions

Each student writes 2-3 sentences on what they built and tested.

Edwin - I was responsible for implementing and testing parts 1,2,3, and 7. I also contributed to Part 8 and the report. Lastly, I managed the Github repository and deployed the completed application using Streamlit Community Cloud.

Yannick - I was responsible for parts 4, 5, and 6 where I worked on the greedy selection, dynamic programming, and graph algorithms. I also wrote most of the report.
