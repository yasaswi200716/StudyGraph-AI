import networkx as nx
from pyvis.network import Network
import tempfile


def create_prerequisite_graph(prereq_text):

    G = nx.DiGraph()

    lines = prereq_text.split("\n")

    for line in lines:

        if "->" in line:

            parent, child = line.split("->")

            parent = parent.strip()
            child = child.strip()

            G.add_edge(
                parent,
                child
            )

    net = Network(
        height="700px",
        width="100%",
        directed=True
    )

    net.from_nx(
        G
    )

    with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".html") as tmp_file:

        net.save_graph(
            tmp_file.name
        )

        html_path = tmp_file.name

    with open(
            html_path,
            "r",
            encoding="utf-8") as f:

        html_content = f.read()

    return html_content