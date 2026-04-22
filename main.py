"""
main.py — Entry point for the Vancouver Outdoor & Community
Food Explorer.

Running this script will:
  1. Load the parks and community food CSV datasets.
  2. Print a formatted text report to the console.
  3. Save at least three PNG charts to the charts/ folder.
  4. Save an interactive folium map to docs/index.html
     (ready for GitHub Pages deployment).

Usage:
    python main.py
"""

from data_loader import ParkRegistry, FoodAssetRegistry
from analyzer import ReportGenerator
from charts import ChartMaker
from map_builder import MapBuilder


PARKS_CSV = "parks.csv"
FOOD_CSV = "community-gardens-and-food-trees.csv"
CHARTS_DIR = "charts"
MAP_OUTPUT = "docs/index.html"


def main():
    """Run the full pipeline: load, report, chart, map."""
    print("=" * 60)
    print("  Vancouver Outdoor & Community Food Explorer")
    print("=" * 60)

    # --- 1. Load datasets ---
    print("\n[1/4] Loading datasets...")
    try:
        park_registry = ParkRegistry(PARKS_CSV)
        food_registry = FoodAssetRegistry(FOOD_CSV)
    except FileNotFoundError as e:
        print(f"ERROR: Could not find data file: {e.filename}")
        print("Download the CSVs (see README.md) and rerun.")
        return

    print(f"  Loaded {park_registry.get_record_count()} parks.")
    print(f"  Loaded {food_registry.get_record_count()} food assets.")

    # --- 2. Text report ---
    print("\n[2/4] Generating text report...\n")
    report = ReportGenerator(park_registry, food_registry)
    report.generate_report()

    # --- 3. Charts ---
    print("\n[3/4] Generating charts...")
    charts = ChartMaker(park_registry, food_registry,
                        output_dir=CHARTS_DIR)
    chart_paths = charts.generate_all()
    for path in chart_paths:
        print(f"  Saved: {path}")
    if not chart_paths:
        print("  WARNING: no charts were produced.")

    # --- 4. Interactive map ---
    print("\n[4/4] Building interactive map...")
    mbuilder = MapBuilder(park_registry, food_registry,
                          output_path=MAP_OUTPUT)
    map_path = mbuilder.build()
    print(f"  Saved: {map_path}")
    print("  Open the file in a browser to view the interactive map.")

    print("\nDone.")


if __name__ == "__main__":
    main()
