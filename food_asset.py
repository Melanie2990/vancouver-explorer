"""
FoodAsset entity class.
Represents a single community garden or food tree site in Vancouver.
"""


class FoodAsset:
    """Represents a community garden or food tree site."""

    def __init__(self, map_id, name, address, year, num_plots,
                 food_tree_count, neighbourhood, latitude, longitude):
        """
        Initialize a FoodAsset instance.

        Parameters:
            map_id (str): Unique identifier for the food asset.
            name (str): Name of the community garden or food tree site.
            address (str): Street address of the site.
            year (int): Year the site was established (0 if unknown).
            num_plots (int): Number of garden plots at the site.
            food_tree_count (int): Number of food trees at the site.
            neighbourhood (str): Neighbourhood where the site is located.
            latitude (float): Latitude coordinate.
            longitude (float): Longitude coordinate.
        """
        self.map_id = map_id
        self.name = name
        self.address = address
        self.year = year
        self.num_plots = num_plots
        self.food_tree_count = food_tree_count
        self.neighbourhood = neighbourhood
        self.latitude = latitude
        self.longitude = longitude

    def is_garden(self):
        """
        Check if this site has garden plots.

        Returns:
            bool: True if num_plots > 0.
        """
        return self.num_plots > 0

    def has_food_trees(self):
        """
        Check if this site has food trees.

        Returns:
            bool: True if food_tree_count > 0.
        """
        return self.food_tree_count > 0

    def __str__(self):
        """Return a human-readable string representation."""
        parts = []
        if self.num_plots > 0:
            parts.append(f"{self.num_plots} plots")
        if self.food_tree_count > 0:
            parts.append(f"{self.food_tree_count} food trees")
        detail = ", ".join(parts) if parts else "no data"
        return f"{self.name} ({detail}, {self.neighbourhood})"

    def __repr__(self):
        """Return a detailed string for debugging."""
        return (f"FoodAsset(name='{self.name}', "
                f"neighbourhood='{self.neighbourhood}', "
                f"plots={self.num_plots}, trees={self.food_tree_count})")
