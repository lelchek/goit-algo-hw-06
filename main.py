from graph import build_graph, visualize_graph, analyze_graph
from algorithm import (
    dfs_shortest_path,
    bfs_shortest_path,
    compare_bfs_dfs,
    dijkstra_shortest_path,
    dijkstra_all_from_source,
    print_dijkstra_shortest_path,
    print_dijkstra_all,
)


def main():
    G = build_graph()
    visualize_graph(G)
    analyze_graph(G)

    bfs_result = bfs_shortest_path(G, "Euston", "Westminster")
    dfs_result = dfs_shortest_path(G, "Euston", "Westminster")
    compare_bfs_dfs(bfs_result, dfs_result)

    dijkstra_result = dijkstra_shortest_path(G, "Euston", "Westminster")
    print_dijkstra_shortest_path(dijkstra_result)

    dijkstra_all_from_source_result = dijkstra_all_from_source(G, "Euston")
    print_dijkstra_all(dijkstra_all_from_source_result, "Euston")


if __name__ == "__main__":
    main()
