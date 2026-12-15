import matplotlib.pyplot as plt
import networkx as nx
import pytest

from plotting_utilities import plot_degree_distribution_on_loglog


def test_loglog_degree_distribution_plots_observed_counts() -> None:
    plot_degree_distribution_on_loglog(nx.star_graph(3))
    ax = plt.gca()
    try:
        assert ax.get_xscale() == "log"
        assert ax.get_yscale() == "log"
        assert [(round(bar.get_x() + bar.get_width() / 2), bar.get_height())
                for bar in ax.patches] == [(1, 3), (3, 1)]
    finally:
        plt.close(ax.figure)


@pytest.mark.parametrize(
    "graph",
    [
        nx.Graph(),
        nx.empty_graph(1),
        nx.empty_graph(2),
        nx.disjoint_union(nx.path_graph(2), nx.path_graph(2)),
    ],
)
def test_loglog_degree_distribution_rejects_invalid_graphs(graph: nx.Graph) -> None:
    with pytest.raises(ValueError):
        plot_degree_distribution_on_loglog(graph)
