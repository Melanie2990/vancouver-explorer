"""
ReportGenerator analysis class.
Combines ParkRegistry and FoodAssetRegistry data to compute statistics,
generate insights, and print a formatted text report.
"""

import math


def pearson_correlation(x_vals, y_vals):
    """
    Calculate the Pearson correlation coefficient between two lists.

    Parameters:
        x_vals (list of float): First variable values.
        y_vals (list of float): Second variable values.

    Returns:
        float: Pearson r value (-1 to 1), or 0.0 if calculation fails.
    """
    n = len(x_vals)
    if n < 3:
        return 0.0

    mean_x = sum(x_vals) / n
    mean_y = sum(y_vals) / n

    numerator = sum((x - mean_x) * (y - mean_y)
                    for x, y in zip(x_vals, y_vals))
    denom_x = math.sqrt(sum((x - mean_x) ** 2 for x in x_vals))
    denom_y = math.sqrt(sum((y - mean_y) ** 2 for y in y_vals))

    if denom_x == 0 or denom_y == 0:
        return 0.0

    return numerator / (denom_x * denom_y)


def simple_linear_regression(x_vals, y_vals):
    """
    Calculate slope and intercept for a simple linear regression.
    y = slope * x + intercept

    Parameters:
        x_vals (list of float): Independent variable.
        y_vals (list of float): Dependent variable.

    Returns:
        tuple: (slope, intercept) as floats.
    """
    n = len(x_vals)
    if n < 2:
        return 0.0, 0.0

    mean_x = sum(x_vals) / n
    mean_y = sum(y_vals) / n

    numerator = sum((x - mean_x) * (y - mean_y)
                    for x, y in zip(x_vals, y_vals))
    denominator = sum((x - mean_x) ** 2 for x in x_vals)

    if denominator == 0:
        return 0.0, mean_y

    slope = numerator / denominator
    intercept = mean_y - slope * mean_x
    return slope, intercept


def interpret_r(r):
    """
    Provide a plain-English interpretation of a Pearson r value.

    Parameters:
        r (float): Pearson correlation coefficient.

    Returns:
        str: Human-readable interpretation.
    """
    abs_r = abs(r)
    if abs_r < 0.1:
        strength = "negligible"
    elif abs_r < 0.3:
        strength = "weak"
    elif abs_r < 0.5:
        strength = "moderate"
    elif abs_r < 0.7:
        strength = "strong"
    else:
        strength = "very strong"

    direction = "positive" if r > 0 else "negative"
    return f"{strength} {direction} correlation"


class ReportGenerator:
    """Analyzes parks and food assets data, generates a text report."""

    SEPARATOR = "=" * 60
    SUB_SEP = "-" * 40

    def __init__(self, park_registry, food_registry):
        """
        Initialize the ReportGenerator with both data registries.

        Parameters:
            park_registry (ParkRegistry): The loaded parks data.
            food_registry (FoodAssetRegistry): The loaded food data.
        """
        self.park_registry = park_registry
        self.food_registry = food_registry
        self.shared_neighbourhoods = self.find_shared_neighbourhoods()

    def find_shared_neighbourhoods(self):
        """
        Find neighbourhoods that appear in both datasets.
        Uses case-insensitive matching.

        Returns:
            list of str: Sorted shared neighbourhood names.
        """
        park_nbs = {nb.lower(): nb
                    for nb in self.park_registry.get_all_neighbourhoods()}
        food_nbs = {nb.lower(): nb
                    for nb in self.food_registry.get_all_neighbourhoods()}

        common = set(park_nbs.keys()) & set(food_nbs.keys())
        return sorted([park_nbs[c] for c in common])

    # ----------------------------------------------------------
    # Helper: build per-neighbourhood data for shared areas
    # ----------------------------------------------------------
    def _build_neighbourhood_data(self):
        """
        Build a list of dicts with park and food stats for each
        shared neighbourhood.

        Returns:
            list of dict: Each dict has keys 'name', 'park_count',
                'hectares', 'food_count', 'plots', 'trees'.
        """
        park_counts = self.park_registry.get_park_count_by_neighbourhood()
        park_ha = self.park_registry.get_total_hectares_by_neighbourhood()
        food_counts = self.food_registry.get_asset_count_by_neighbourhood()
        food_plots = self.food_registry.get_total_plots_by_neighbourhood()

        data = []
        for nb in self.shared_neighbourhoods:
            # Case-insensitive lookup
            pc = 0
            ha = 0.0
            for k, v in park_counts.items():
                if k.lower() == nb.lower():
                    pc = v
                    break
            for k, v in park_ha.items():
                if k.lower() == nb.lower():
                    ha = v
                    break
            fc = 0
            pl = 0
            for k, v in food_counts.items():
                if k.lower() == nb.lower():
                    fc = v
                    break
            for k, v in food_plots.items():
                if k.lower() == nb.lower():
                    pl = v
                    break

            trees = sum(
                a.food_tree_count for a in
                self.food_registry.get_assets_by_neighbourhood(nb))

            data.append({
                "name": nb,
                "park_count": pc,
                "hectares": round(ha, 2),
                "food_count": fc,
                "plots": pl,
                "trees": trees,
            })
        return data

    # ----------------------------------------------------------
    # Section 1 & 2: Dataset summaries
    # ----------------------------------------------------------
    def compute_parks_summary(self):
        """
        Compute summary statistics for the parks dataset.

        Returns:
            dict: Summary stats.
        """
        total = self.park_registry.get_record_count()
        counts = self.park_registry.get_park_count_by_neighbourhood()
        hectares = self.park_registry.get_total_hectares_by_neighbourhood()

        total_ha = sum(hectares.values())
        avg_ha = total_ha / total if total > 0 else 0

        most_parks_nb = max(counts, key=counts.get) if counts else "N/A"
        largest_area_nb = max(hectares, key=hectares.get) \
            if hectares else "N/A"

        washroom_count = sum(
            1 for p in self.park_registry.parks if p.has_washroom())

        return {
            "total_parks": total,
            "total_hectares": round(total_ha, 2),
            "avg_hectare": round(avg_ha, 2),
            "num_neighbourhoods": len(counts),
            "most_parks_nb": most_parks_nb,
            "most_parks_count": counts.get(most_parks_nb, 0),
            "largest_area_nb": largest_area_nb,
            "largest_area_ha": round(
                hectares.get(largest_area_nb, 0), 2),
            "washroom_count": washroom_count,
        }

    def compute_food_summary(self):
        """
        Compute summary statistics for the food assets dataset.

        Returns:
            dict: Summary stats.
        """
        total = self.food_registry.get_record_count()
        nb_counts = self.food_registry.get_asset_count_by_neighbourhood()
        plots = self.food_registry.get_total_plots_by_neighbourhood()

        total_plots = sum(plots.values())
        total_trees = sum(a.food_tree_count
                          for a in self.food_registry.food_assets)

        gardens = sum(1 for a in self.food_registry.food_assets
                      if a.is_garden())
        tree_sites = sum(1 for a in self.food_registry.food_assets
                         if a.has_food_trees())

        most_nb = max(nb_counts, key=nb_counts.get) \
            if nb_counts else "N/A"

        return {
            "total_assets": total,
            "total_plots": total_plots,
            "total_trees": total_trees,
            "gardens_count": gardens,
            "tree_sites_count": tree_sites,
            "num_neighbourhoods": len(nb_counts),
            "most_assets_nb": most_nb,
            "most_assets_count": nb_counts.get(most_nb, 0),
        }

    # ----------------------------------------------------------
    # Insight 1: Correlation + Linear Regression
    # ----------------------------------------------------------
    def compute_correlation_insight(self):
        """
        Use Pearson correlation and linear regression to quantify
        the relationship between park area (hectares) and food
        asset count per neighbourhood.

        Returns:
            str: Formatted multi-line insight with stats.
        """
        nb_data = self._build_neighbourhood_data()

        if len(nb_data) < 3:
            return ("Not enough shared neighbourhoods to compute "
                    "a meaningful correlation.")

        x = [d["hectares"] for d in nb_data]
        y = [float(d["food_count"]) for d in nb_data]

        r = pearson_correlation(x, y)
        slope, intercept = simple_linear_regression(x, y)

        lines = []
        lines.append("Insight 1: Statistical Relationship Between "
                     "Park Area and Food Assets")
        lines.append(self.SUB_SEP)
        lines.append(f"  Data points (shared neighbourhoods): "
                     f"{len(nb_data)}")
        lines.append("")
        lines.append(f"  Pearson correlation coefficient (r): "
                     f"{r:.4f}")
        lines.append(f"  Interpretation: {interpret_r(r)}")
        lines.append("")
        lines.append("  Linear regression model:")
        lines.append(f"    food_assets = {slope:.4f} * park_hectares"
                     f" + {intercept:.2f}")
        lines.append("")

        if slope > 0:
            lines.append(f"  >> For every additional hectare of park "
                         f"space in a neighbourhood,")
            lines.append(f"     the model predicts {slope:.3f} more "
                         f"food asset sites.")
        elif slope < 0:
            lines.append(f"  >> Surprisingly, more park space is "
                         f"associated with fewer food assets.")
            lines.append(f"     This suggests community gardens tend "
                         f"to emerge in denser, space-limited")
            lines.append(f"     neighbourhoods where residents lack "
                         f"private green space.")
        else:
            lines.append(f"  >> No linear relationship detected.")

        lines.append("")

        # Show per-neighbourhood breakdown table
        lines.append("  Per-neighbourhood breakdown:")
        lines.append(f"  {'Neighbourhood':<28} {'Park ha':>8} "
                     f"{'Food':>5} {'Predicted':>9}")
        lines.append(f"  {'-' * 28} {'-' * 8} {'-' * 5} "
                     f"{'-' * 9}")

        nb_data.sort(key=lambda d: d["hectares"], reverse=True)
        for d in nb_data:
            predicted = slope * d["hectares"] + intercept
            lines.append(
                f"  {d['name']:<28} {d['hectares']:>8.2f} "
                f"{d['food_count']:>5} {predicted:>9.1f}")

        return "\n".join(lines)

    # ----------------------------------------------------------
    # Insight 2: Food asset growth over time
    # ----------------------------------------------------------
    def compute_food_growth_insight(self):
        """
        Analyze how community gardens have been established
        over the decades, and identify growth trends.

        Returns:
            str: Formatted insight about growth patterns.
        """
        decade_counts = {}
        for asset in self.food_registry.food_assets:
            if asset.year > 0:
                decade = (asset.year // 10) * 10
                decade_counts[decade] = decade_counts.get(
                    decade, 0) + 1

        lines = []
        lines.append("Insight 2: Growth of Community Food Assets "
                     "Over Time")
        lines.append(self.SUB_SEP)

        if not decade_counts:
            lines.append("  No year data available for food assets.")
            return "\n".join(lines)

        total_with_year = sum(decade_counts.values())
        total_all = self.food_registry.get_record_count()

        lines.append(f"  Sites with known year: {total_with_year} "
                     f"out of {total_all}")
        lines.append("")
        lines.append("  Decade breakdown:")

        max_count = max(decade_counts.values())
        for decade in sorted(decade_counts.keys()):
            count = decade_counts[decade]
            bar_len = int(count / max_count * 25)
            bar = "#" * bar_len
            lines.append(f"    {decade}s: {bar:<25} {count:>3} sites")

        peak_decade = max(decade_counts, key=decade_counts.get)
        lines.append("")
        lines.append(f"  >> Peak period: {peak_decade}s with "
                     f"{decade_counts[peak_decade]} new sites.")

        # Check if recent decades show acceleration
        decades_sorted = sorted(decade_counts.keys())
        if len(decades_sorted) >= 2:
            last = decades_sorted[-1]
            second_last = decades_sorted[-2]
            if decade_counts[last] > decade_counts[second_last]:
                lines.append(f"  >> The {last}s saw continued growth "
                             f"over the {second_last}s, showing "
                             f"increasing community interest in "
                             f"urban food production.")
            elif decade_counts[last] < decade_counts[second_last]:
                lines.append(f"  >> The {last}s saw a slowdown "
                             f"compared to the {second_last}s. This "
                             f"may reflect land availability "
                             f"constraints or that the {last}s are "
                             f"still ongoing.")

        return "\n".join(lines)

    # ----------------------------------------------------------
    # Insight 3: Food asset density and underserved areas
    # ----------------------------------------------------------
    def compute_density_insight(self):
        """
        Calculate food asset density (food sites per 10 hectares
        of park space) to identify which neighbourhoods make the
        most of their green space for food production, and which
        are underserved.

        Returns:
            str: Formatted insight about density and equity.
        """
        nb_data = self._build_neighbourhood_data()

        # Also find park-only neighbourhoods (no food assets)
        park_nbs = set(
            nb.lower()
            for nb in self.park_registry.get_all_neighbourhoods())
        food_nbs = set(
            nb.lower()
            for nb in self.food_registry.get_all_neighbourhoods())
        parks_only = park_nbs - food_nbs

        lines = []
        lines.append("Insight 3: Food Asset Density and "
                     "Underserved Areas")
        lines.append(self.SUB_SEP)

        # Density calculation for shared neighbourhoods
        density_data = []
        for d in nb_data:
            if d["hectares"] > 0:
                density = d["food_count"] / d["hectares"] * 10
                density_data.append((d["name"], density,
                                     d["food_count"],
                                     d["hectares"]))

        if density_data:
            density_data.sort(key=lambda x: x[1], reverse=True)

            lines.append("  Food assets per 10 hectares of park "
                         "space:")
            lines.append(f"  {'Neighbourhood':<28} {'Density':>8} "
                         f"{'Food':>5} {'Park ha':>8}")
            lines.append(f"  {'-' * 28} {'-' * 8} {'-' * 5} "
                         f"{'-' * 8}")

            for name, dens, fc, ha in density_data:
                lines.append(f"  {name:<28} {dens:>8.2f} "
                             f"{fc:>5} {ha:>8.2f}")

            lines.append("")
            top_name = density_data[0][0]
            top_dens = density_data[0][1]
            bottom_name = density_data[-1][0]
            bottom_dens = density_data[-1][1]

            lines.append(f"  >> Highest density: {top_name} "
                         f"({top_dens:.2f} food assets per 10 ha)")
            lines.append(f"  >> Lowest density:  {bottom_name} "
                         f"({bottom_dens:.2f} food assets per "
                         f"10 ha)")

            if top_dens > 0 and bottom_dens > 0:
                ratio = top_dens / bottom_dens
                lines.append(f"  >> The gap is {ratio:.1f}x, "
                             f"suggesting uneven distribution of "
                             f"food-growing resources.")

        # Neighbourhoods with parks but NO food assets
        if parks_only:
            parks_only_names = sorted([
                nb for nb
                in self.park_registry.get_all_neighbourhoods()
                if nb.lower() in parks_only])

            lines.append("")
            lines.append(f"  Neighbourhoods with parks but ZERO "
                         f"food assets "
                         f"({len(parks_only_names)}):")
            for nb in parks_only_names:
                pc = len(
                    self.park_registry
                    .get_parks_by_neighbourhood(nb))
                lines.append(f"    - {nb} ({pc} parks)")

            lines.append("")
            lines.append("  >> These neighbourhoods could benefit "
                         "from new community garden programs.")

        return "\n".join(lines)

    # ----------------------------------------------------------
    # Full report
    # ----------------------------------------------------------
    def generate_report(self):
        """Print the full formatted text report to the console."""
        ps = self.compute_parks_summary()
        fs = self.compute_food_summary()

        print(self.SEPARATOR)
        print("  VANCOUVER PARKS & COMMUNITY FOOD ASSETS EXPLORER")
        print("  Text Analysis Report")
        print(self.SEPARATOR)
        print()

        # --- Section 1: Parks Summary ---
        print("SECTION 1: Parks Dataset Summary")
        print(self.SUB_SEP)
        print(f"  Total parks loaded: {ps['total_parks']}")
        print(f"  Total park area: {ps['total_hectares']} hectares")
        print(f"  Average park size: {ps['avg_hectare']} hectares")
        print(f"  Neighbourhoods covered: "
              f"{ps['num_neighbourhoods']}")
        print(f"  Most parks: {ps['most_parks_nb']} "
              f"({ps['most_parks_count']} parks)")
        print(f"  Largest total area: {ps['largest_area_nb']} "
              f"({ps['largest_area_ha']} ha)")
        print(f"  Parks with washrooms: {ps['washroom_count']}")
        print()

        # --- Section 2: Food Assets Summary ---
        print("SECTION 2: Food Assets Dataset Summary")
        print(self.SUB_SEP)
        print(f"  Total food asset sites: {fs['total_assets']}")
        print(f"  Sites with garden plots: {fs['gardens_count']}")
        print(f"  Sites with food trees: {fs['tree_sites_count']}")
        print(f"  Total garden plots: {fs['total_plots']}")
        print(f"  Total food trees: {fs['total_trees']}")
        print(f"  Neighbourhoods covered: "
              f"{fs['num_neighbourhoods']}")
        print(f"  Most food assets: {fs['most_assets_nb']} "
              f"({fs['most_assets_count']} sites)")
        print()

        # --- Section 3: Insights ---
        print("SECTION 3: Insights")
        print(self.SEPARATOR)
        print()

        # Insight 1: Correlation + Regression
        print(self.compute_correlation_insight())
        print()

        # Insight 2: Growth over time
        print(self.compute_food_growth_insight())
        print()

        # Insight 3: Density + Underserved (cross-dataset)
        print(self.compute_density_insight())
        print()

        print(self.SEPARATOR)
        print("  End of Report")
        print(self.SEPARATOR)
