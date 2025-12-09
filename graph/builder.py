import networkx as nx
from .data import edges, pos
import matplotlib.pyplot as plt


def visualize_graph(G):
    plt.figure(figsize=(12, 8))

    edge_colors = [data["color"] for _, _, data in G.edges(data=True)]

    nx.draw(
        G,
        pos,
        node_size=200,
        edge_color=edge_colors,
        width=2,
        with_labels=False,
    )

    label_offset_y = 0.2

    for node, (x, y) in pos.items():
        plt.text(
            x,
            y + label_offset_y,
            node,
            fontsize=8,
            ha="center",
            va="center",
        )

    plt.tight_layout()
    plt.show()


def analyze_graph(G):
    num_nodes = G.number_of_nodes()
    num_edges = G.number_of_edges()

    degrees = dict(G.degree())
    min_degree = min(degrees.values())
    max_degree = max(degrees.values())
    avg_degree = sum(degrees.values()) / len(degrees)

    hubs = [node for node, deg in degrees.items() if deg >= 4]

    is_connected = nx.is_connected(G)
    num_components = nx.number_connected_components(G)
    density = nx.density(G)

    print("\nGRAPH SUMMARY\n" + "-" * 80)
    print(f"{'Characteristic':<30} | {'Value'}")
    print("-" * 80)
    print(f"{'Number of nodes':<30} | {num_nodes}")
    print(f"{'Number of edges':<30} | {num_edges}")
    print(f"{'Min degree':<30} | {min_degree}")
    print(f"{'Max degree':<30} | {max_degree}")
    print(f"{'Average degree':<30} | {avg_degree:.2f}")
    print(f"{'Hubs (deg >= 4)':<30} | {', '.join(hubs)}")
    print(f"{'Is connected':<30} | {is_connected}")
    print(f"{'Connected components':<30} | {num_components}")
    print(f"{'Density':<30} | {density:.4f}")
    print("-" * 80)


def build_graph():
    G = nx.Graph()
    G.add_edges_from(edges)
    return G
