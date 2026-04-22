"""
text_report.py — Main entry point for Vancouver Parks & Food Assets Explorer.

Loads both datasets, generates a formatted text report with statistics
and insights, and prints it to the console.

Usage:
    python text_report.py
"""

from data_loader import ParkRegistry, FoodAssetRegistry
from analyzer import ReportGenerator


# File paths for the datasets
# Update these if your CSV files have different names
PARKS_CSV = "parks.csv"
FOOD_CSV = "community-gardens-and-food-trees.csv"


def main():
    """Load datasets, create the report generator, and print report."""
    print("Loading parks data...")
    park_registry = ParkRegistry(PARKS_CSV)
    print(f"  Loaded {park_registry.get_record_count()} parks.")
    print()

    print("Loading food assets data...")
    food_registry = FoodAssetRegistry(FOOD_CSV)
    print(f"  Loaded {food_registry.get_record_count()} food assets.")
    print()

    # Generate and print the report
    report = ReportGenerator(park_registry, food_registry)
    report.generate_report()


if __name__ == "__main__":
    main()
