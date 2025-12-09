def compare_bfs_dfs(bfs_data, dfs_data):
    bfs_length, bfs_path = bfs_data
    dfs_length, dfs_path = dfs_data

    bfs_path_str = " → ".join(bfs_path)
    dfs_path_str = " → ".join(dfs_path)

    print("\nBFS ABD DFS COMPARISON\n" + "-" * 80)
    print(f"{'Algorithm':<10} | {'Path length (edges)':<20} | {'Path':<50}")
    print("-" * 80)
    print(f"{'BFS':<10} | {bfs_length:<20} | {bfs_path_str}")
    print(f"{'DFS':<10} | {dfs_length:<20} | {dfs_path_str}")
    print("-" * 80)


def print_dijkstra_shortest_path(data):
    length, total_weight, path = data
    path_str = " → ".join(path)

    print("\nDIJKSTRA SHORTEST PATH\n" + "-" * 80)
    print(f"{'Algorithm':<10} | {'Length':<10} | {'Time, min':<12} | {'Path':<50}")
    print("-" * 80)
    print(f"{'BFS':<10} | {length:<10} | {total_weight:<12}| {path_str}")
    print("-" * 80)


def print_dijkstra_all(data, source):
    lengths, paths = data
    print(f"\nDIJKSTRA FROM '{source}' TO ALL STATIONS\n" + "-" * 80)
    print(f"{'Station':<20} | {'Time (min)':<12} | Path")
    print("-" * 80)

    for station in lengths:
        path_str = " → ".join(paths[station])
        print(f"{station:<20} | {lengths[station]:<12} | {path_str}")

    print("-" * 80)
