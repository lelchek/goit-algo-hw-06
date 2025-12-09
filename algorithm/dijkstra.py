import networkx as nx


def dijkstra_shortest_path(G, source, target):
    path = nx.dijkstra_path(G, source, target)
    length = len(path) - 1
    total_weight = nx.dijkstra_path_length(G, source, target, weight="weight")
    return length, total_weight, path


def dijkstra_all_from_source(G, source):
    lengths, paths = nx.single_source_dijkstra(G, source, weight="weight")
    return lengths, paths
