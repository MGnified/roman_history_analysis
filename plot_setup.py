import matplotlib.pyplot as plt
from cycler import cycler


def setup_plot_style():
    """Sets up a global dark theme and custom colour palette"""
    # defining custom colour palette
    colors = [
        "#BE524B",  # Muted Red
        "#C07242",  # Burnt Orange (new)
        "#C19138",  # Ochre Gold
        "#7D9545",  # Olive Green (new)
        "#4F9768",  # Sage Green
        "#3E969B",  # Muted Teal (new)
        "#447ACB",  # Cerulean Blue
        "#636BC4",  # Slate Indigo (new)
        "#865DBB",  # Muted Violet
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
            # "axes.edgecolor": "#ffffff",
            # Fonts
            "font.family": "Consolas",
            "font.size": 12,
            "axes.titlesize": 18,
            "axes.labelsize": 14,
            # figuresize
            "figure.figsize": (10, 6),
        }
    )
