# ShipSmart

Same-day delivery planner for a local fulfillment center.

CPSC 335 Algorithm Engineering — Final Project

ShipSmart is a Python application that demonstrates eight algorithmic components used in delivery logistics, including sorting, searching, order prioritization, route planning, and optimization. The project uses simulated data to compare different algorithms and their performance.

**Live Application:** https://cpsc335-shipsmart.streamlit.app/

## Quick start

Install the required dependencies and run the application locally:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Additional commands:

```bash
python check_project.py       # Run the project self-check
python main.py --demo         # Demonstrate all algorithm parts in the terminal
python -m pytest              # Run the public tests
```

On macOS, use `pip3` and `python3` if needed. If the `streamlit` command is not recognized, use `python -m streamlit run app.py`.

## Project files

The project implements eight algorithm parts in `core.py`, with a Streamlit interface for demonstrating and comparing their results.

| File                 | Description                                                  |
| -------------------- | ------------------------------------------------------------ |
| `core.py`            | Algorithm implementations for Parts 1–8                      |
| `app.py`             | Streamlit application with interactive demonstrations        |
| `theme.py`           | Project configuration, priority rules, and data mapping      |
| `glue.py`            | Helper functions connecting simulated data to the algorithms |
| `main.py`            | Command-line demonstration                                   |
| `check_project.py`   | Self-check for the eight algorithm parts                     |
| `tests/`             | Public algorithm tests                                       |
| `data/`              | Simulated delivery and road network data                     |
| `REPORT_TEMPLATE.md` | Project report source                                        |

### Algorithms implemented

| Part | Algorithm                                       |
| ---- | ----------------------------------------------- |
| 1    | Hash table indexing                             |
| 2    | Merge sort and binary search                    |
| 3    | Min-heap priority queue                         |
| 4    | Greedy selection                                |
| 5    | Dynamic programming                             |
| 6    | BFS, Dijkstra, and Kruskal's MST                |
| 7    | Knuth-Morris-Pratt (KMP) string matching        |
| 8    | Brute-force TSP and nearest neighbor with 2-opt |

## Team contributions

- **Edwin Segovia — Student A:** Parts 1, 2, 3, and 7
- **Yannick Mangelschots — Student B:** Parts 4, 5, and 6
- **Shared responsibilities:** Part 8, final report, deployment, and presentation.
