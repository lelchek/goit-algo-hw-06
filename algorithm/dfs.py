import networkx as nx


def dfs_shortest_path(G, source, target):
    dfs_tree = nx.dfs_tree(G, source)
    path = nx.shortest_path(dfs_tree, source, target)
    length = len(path) - 1
    return length, path
