"""
ChartMaker analysis/visualization class.
Produces PNG chart images from ParkRegistry and FoodAssetRegistry
data. Each chart answers a specific question about the datasets.
Styled with seaborn for a cleaner, more polished look.
"""

import os
import matplotlib
matplotlib.use("Agg")  # non-interactive backend, safe for servers
import matplotlib.pyplot as plt
import seaborn as sns

from analyzer import pearson_correlation, simple_linear_regression


# Visual / styling constants
TOP_N_NEIGHBOURHOODS = 15
FIGURE_SIZE_BAR = (11, 6.5)
FIGURE_SIZE_SCATTER = (10, 7)
FIGURE_SIZE_LINE = (10, 6)
CHART_DPI = 120

SEABORN_STYLE = "whitegrid"
SEABORN_CONTEXT = "notebook"
PARK_PALETTE = "Greens_r"
FOOD_PALETTE = "Oranges_r"
DECADE_PALETTE = "YlOrBr"
SCATTER_POINT_COLOR = "#2e8b57"
REGRESSION_COLOR = "#b22222"
TITLE_FONTSIZE = 14
LABEL_FONTSIZE = 11


def _apply_seaborn_theme():
    """Apply a consistent seaborn theme to all charts."""
    sns.set_theme(style=SEABORN_STYLE, context=SEABORN_CONTEXT,
                  font_scale=1.0)


class ChartMaker:
    """Generate PNG charts that visualise the parks & food datasets."""

    def __init__(self, park_registry, food_registry, output_dir="charts"):
        """
        Initialize the ChartMaker.

        Parameters:
            park_registry (ParkRegistry): The loaded parks data.
            food_registry (FoodAssetRegistry): The loaded food data.
            output_dir (str): Folder where PNG images will be saved.
        """
        self.park_registry = park_registry
        self.food_registry = food_registry
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)
        _apply_seaborn_theme()

    def _save(self, fig, filename):
        """Save figure to output_dir and close it. Return full path."""
        path = os.path.join(self.output_dir, filename)
        fig.tight_layout()
        fig.savefig(path, dpi=CHART_DPI, bbox_inches="tight")
        plt.close(fig)
        return path

    # ------------------------------------------------------------
    # Chart 1: Which neighbourhoods have the most park area?
    # ------------------------------------------------------------
    def chart_top_park_neighbourhoods(self):
        """
        Horizontal bar chart of the top-N neighbourhoods by total
        park area (hectares). Answers:
        "Which neighbourhoods have the most park space?"
        """
        hectares = self.park_registry.get_total_hectares_by_neighbourhood()
        if not hectares:
            return None

        items = sorted(hectares.items(), key=lambda kv: kv[1],
                       reverse=True)[:TOP_N_NEIGHBOURHOODS]
        names = [k for k, _ in items]
        values = [v for _, v in items]

        fig, ax = plt.subplots(figsize=FIGURE_SIZE_BAR)
        sns.barplot(x=values, y=names, hue=names,
                    palette=PARK_PALETTE, legend=False,
                    edgecolor="black", ax=ax)
        ax.set_xlabel("Total park area (hectares)",
                      fontsize=LABEL_FONTSIZE)
        ax.set_ylabel("")
        ax.set_title(
            f"Top {len(items)} Vancouver Neighbourhoods by Park Area",
            fontsize=TITLE_FONTSIZE, fontweight="bold", pad=12)

        for i, v in enumerate(values):
            ax.text(v + max(values) * 0.01, i, f"{v:.1f} ha",
                    va="center", fontsize=9, color="#333")
        sns.despine(left=True, bottom=True)
        return self._save(fig, "01_top_park_neighbourhoods.png")

    # ------------------------------------------------------------
    # Chart 2: Where are community food assets concentrated?
    # ------------------------------------------------------------
    def chart_food_assets_by_neighbourhood(self):
        """
        Horizontal bar chart of neighbourhoods ranked by number of
        community food asset sites. Answers:
        "Where are community gardens and food trees concentrated?"
        """
        counts = self.food_registry.get_asset_count_by_neighbourhood()
        if not counts:
            return None

        items = sorted(counts.items(), key=lambda kv: kv[1],
                       reverse=True)[:TOP_N_NEIGHBOURHOODS]
        names = [k for k, _ in items]
        values = [v for _, v in items]

        fig, ax = plt.subplots(figsize=FIGURE_SIZE_BAR)
        sns.barplot(x=values, y=names, hue=names,
                    palette=FOOD_PALETTE, legend=False,
                    edgecolor="black", ax=ax)
        ax.set_xlabel("Number of community food asset sites",
                      fontsize=LABEL_FONTSIZE)
        ax.set_ylabel("")
        ax.set_title(
            f"Top {len(items)} Neighbourhoods by Community Food Assets",
            fontsize=TITLE_FONTSIZE, fontweight="bold", pad=12)

        for i, v in enumerate(values):
            ax.text(v + max(values) * 0.01, i, str(v),
                    va="center", fontsize=9, color="#333")
        sns.despine(left=True, bottom=True)
        return self._save(fig, "02_food_assets_by_neighbourhood.png")

    # ------------------------------------------------------------
    # Chart 3 (cross-dataset): Park hectares vs food asset count
    # ------------------------------------------------------------
    def chart_parks_vs_food_scatter(self):
        """
        Scatter plot of park hectares vs food asset count per
        neighbourhood, with a fitted linear regression line plus
        confidence band. This is the cross-dataset chart. Answers:
        "Do neighbourhoods with more park space also have more
        community food assets?"
        """
        park_ha = self.park_registry.get_total_hectares_by_neighbourhood()
        food_counts = self.food_registry.get_asset_count_by_neighbourhood()

        # Case-insensitive neighbourhood join
        park_map = {k.lower(): (k, v) for k, v in park_ha.items()}
        food_map = {k.lower(): v for k, v in food_counts.items()}

        shared_keys = sorted(set(park_map.keys()) & set(food_map.keys()))
        if len(shared_keys) < 3:
            return None

        labels = [park_map[k][0] for k in shared_keys]
        xs = [park_map[k][1] for k in shared_keys]
        ys = [food_map[k] for k in shared_keys]

        r = pearson_correlation(xs, ys)
        slope, intercept = simple_linear_regression(xs, ys)

        fig, ax = plt.subplots(figsize=FIGURE_SIZE_SCATTER)
        # seaborn regplot gives us scatter + regression line +
        # confidence band in one call
        sns.regplot(
            x=xs, y=ys, ax=ax,
            scatter_kws={"s": 90, "color": SCATTER_POINT_COLOR,
                         "edgecolor": "black", "alpha": 0.85,
                         "zorder": 3},
            line_kws={"color": REGRESSION_COLOR, "linewidth": 2,
                      "linestyle": "--",
                      "label": f"Fit: y = {slope:.3f}x + "
                               f"{intercept:.2f}"},
            ci=95,
        )

        # Annotate the top-3 outliers by food count
        top_indices = sorted(range(len(ys)), key=lambda i: ys[i],
                             reverse=True)[:3]
        for i in top_indices:
            ax.annotate(labels[i], (xs[i], ys[i]),
                        xytext=(8, 8), textcoords="offset points",
                        fontsize=10, fontweight="bold",
                        color="#333")

        ax.set_xlabel("Total park area in neighbourhood (hectares)",
                      fontsize=LABEL_FONTSIZE)
        ax.set_ylabel("Community food asset sites in neighbourhood",
                      fontsize=LABEL_FONTSIZE)
        ax.set_title(
            "Park Area vs. Community Food Assets by Neighbourhood\n"
            f"Pearson r = {r:.3f}  (n = {len(shared_keys)})",
            fontsize=TITLE_FONTSIZE, fontweight="bold", pad=12)
        ax.legend(loc="upper right", frameon=True)
        sns.despine()
        return self._save(fig, "03_parks_vs_food_scatter.png")

    # ------------------------------------------------------------
    # Chart 4 (bonus): Growth of food assets by decade
    # ------------------------------------------------------------
    def chart_food_growth_by_decade(self):
        """
        Bar chart showing how many community food assets were
        established in each decade. Answers:
        "When did Vancouver's community food network grow the most?"
        """
        decade_counts = {}
        for asset in self.food_registry.food_assets:
            if asset.year > 0:
                decade = (asset.year // 10) * 10
                decade_counts[decade] = decade_counts.get(decade, 0) + 1

        if not decade_counts:
            return None

        decades = sorted(decade_counts.keys())
        labels = [f"{d}s" for d in decades]
        values = [decade_counts[d] for d in decades]

        fig, ax = plt.subplots(figsize=FIGURE_SIZE_LINE)
        sns.barplot(x=labels, y=values, hue=labels,
                    palette=DECADE_PALETTE, legend=False,
                    edgecolor="black", ax=ax)
        ax.set_xlabel("Decade established",
                      fontsize=LABEL_FONTSIZE)
        ax.set_ylabel("New community food asset sites",
                      fontsize=LABEL_FONTSIZE)
        ax.set_title(
            "Growth of Vancouver Community Food Assets by Decade",
            fontsize=TITLE_FONTSIZE, fontweight="bold", pad=12)

        for i, v in enumerate(values):
            ax.text(i, v + max(values) * 0.015, str(v),
                    ha="center", va="bottom", fontsize=10,
                    fontweight="bold", color="#333")
        sns.despine(left=True, bottom=True)
        return self._save(fig, "04_food_growth_by_decade.png")

    # ------------------------------------------------------------
    def generate_all(self):
        """
        Generate every chart. Returns list of saved file paths
        (skipping any that could not be produced).
        """
        paths = []
        for chart_fn in (
            self.chart_top_park_neighbourhoods,
            self.chart_food_assets_by_neighbourhood,
            self.chart_parks_vs_food_scatter,
            self.chart_food_growth_by_decade,
        ):
            result = chart_fn()
            if result:
                paths.append(result)
        return paths
