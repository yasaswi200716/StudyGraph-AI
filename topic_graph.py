import networkx as nx
from pyvis.network import Network
import tempfile


def create_topic_graph(topics_text):

    G = nx.DiGraph()

    lines = topics_text.split("\n")

    parent = None

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # Main topic
        if not line.startswith("-"):

            parent = line

            G.add_node(
                parent
            )

        else:

            child = line.replace(
                "-",
                ""
            ).strip()

            G.add_node(
                child
            )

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