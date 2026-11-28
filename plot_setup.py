import matplotlib.pyplot as plt
from cycler import cycler


def setup_plot_style():
    """Sets up a global theme and custom colour palette"""
    # defining custom colour palette
    colors = [
        "#447ACB",  # Cerulean Blue
        "#865DBB",  # Muted Violet
        "#636BC4",  # Slate Indigo (new)
        "#3E969B",  # Muted Teal (new)
        "#4F9768",  # Sage Green
        "#7D9545",  # Olive Green (new)
        "#C19138",  # Ochre Gold
        "#C07242",  # Burnt Orange (new)
        "#BE524B",  # Muted Red
        "#BA4A78",  # Dusty Magenta
    ]

    # applying dark theme
    plt.style.use("seaborn-v0_8-notebook")

    # updating rcParams for global consistency
    plt.rcParams.update(
        {
            # colour cycle
            "axes.prop_cycle": cycler(color=colors),
            # grid and axes
            "axes.grid": True,
            "grid.color": "#9B9B9B",
            "grid.linestyle": "--",
            "grid.alpha": 0.5,
            "axes.edgecolor": "#000000",
            # Fonts
            "font.family": "Segoe UI",
            "font.size": 12,
            "axes.titlesize": 18,
            "axes.labelsize": 14,
            # figuresize
            "figure.figsize": (10, 6),
        }
    )
