import networkx as nx


def bfs_shortest_path(G, source, target):
    bfs_tree = nx.bfs_tree(G, source)
    path = nx.shortest_path(bfs_tree, source, target)
    length = len(path) - 1
    return length, path
