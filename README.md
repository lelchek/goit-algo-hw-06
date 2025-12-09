## Graph Analysis

The developed graph models a simplified transportation network inspired by the central part of the London Underground (Zone 1).  
It contains stations represented as nodes and connections (metro lines + bus routes) represented as weighted edges.

### Graph Summary

| Characteristic            | Value |
|---------------------------|-------|
| Number of nodes           | 21 |
| Number of edges           | 31 |
| Min degree                | 1 |
| Max degree                | 4 |
| Average degree            | 2.95 |
| Hubs (deg ≥ 4)            | Holborn, GreenPark, Westminster, KingsCross, Bank, LondonBridge, Embankment, Waterloo |
| Is connected              | True |
| Connected components      | 1 |
| Density                   | 0.1476 |

### Interpretation

- The network is **fully connected** (1 connected component), meaning every station is reachable from any other station.
- The **average degree of 2.95** shows that a typical station has around 3 connections.
- Stations with degree ≥ 4 (Holborn, Bank, Green Park, etc.) serve as **major interchange hubs**, similar to real metro transfer nodes.
- The **graph density is 0.1476**, meaning only ~15% of all possible edges exist.  

Overall, the graph exhibits the properties expected from a real-world transit map: it is sparse, connected, has identifiable hubs, and forms clear corridor-like routes suitable for pathfinding algorithms.


## BFS vs DFS Path Comparison

To compare how BFS and DFS behave on the developed transportation graph, the following stations were selected:

- **Source**: `Euston`  
- **Target**: `Westminster`

Both algorithms operate on the **unweighted** structure of the graph, so the number of edges is the metric of distance.

### Resulting Paths

| Algorithm | Path length (edges) | Path |
|-----------|----------------------|------|
| **BFS**   | 6 | Euston → KingsCross → Holborn → TottenhamCourtRoad → OxfordCircus → GreenPark → Westminster |
| **DFS**   | 9 | Euston → KingsCross → Holborn → TottenhamCourtRoad → OxfordCircus → GreenPark → PiccadillyCircus → CharingCross → Embankment → Westminster |


### Explanation

- **Breadth-First Search (BFS)** explores the graph **level by level**:  
  it first visits all immediate neighbors of the source, and only then moves deeper.  
  Because of this layered exploration, BFS always returns the **shortest path in terms of the number of edges** in an unweighted graph.  
  In our case, BFS found a direct and efficient route from `Euston` to `Westminster` with only **6 edges**.

- **Depth-First Search (DFS)** explores the graph **by going as deep as possible** along one branch before backtracking.  
  DFS does not guarantee the shortest path, and the path it finds strongly depends on the order in which neighbors appear in the graph.  
  In this graph, DFS followed a longer detour: instead of turning from `GreenPark` directly toward `Westminster`,  
  it continued deeper through `PiccadillyCircus → CharingCross → Embankment`, reaching the target only later.  
  This produced a longer path of **9 edges**.

### Conclusion

This comparison clearly demonstrates the fundamental behavioral differences between the two algorithms:

- **BFS** gives the shortest path, making it ideal for routing on unweighted transportation networks.  
- **DFS** produces a valid but not necessarily optimal path, often exploring branches that lead away from the target before eventually returning.
