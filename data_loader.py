"""
Data loader classes for parks and community food assets datasets.
ParkRegistry loads Vancouver Parks CSV into Park objects.
FoodAssetRegistry loads Community Gardens and Food Trees CSV
into FoodAsset objects.
"""

import csv
from park import Park
from food_asset import FoodAsset


def parse_int_safe(value):
    """
    Safely parse an integer from a string.
    Returns 0 if the value is empty, non-numeric, or 'Y'.

    Parameters:
        value (str): The string to parse.

    Returns:
        int: The parsed integer, or 0 if parsing fails.
    """
    if not value or value.strip().upper() == "Y":
        return 0
    try:
        return int(float(value.strip()))
    except (ValueError, TypeError):
        return 0


def parse_float_safe(value):
    """
    Safely parse a float from a string. Returns 0.0 on failure.

    Parameters:
        value (str): The string to parse.

    Returns:
        float: The parsed float, or 0.0 if parsing fails.
    """
    if not value:
        return 0.0
    try:
        return float(value.strip())
    except (ValueError, TypeError):
        return 0.0


def parse_geo_point(geo_string):
    """
    Parse latitude and longitude from a geo_point_2d string.
    Expected format: 'latitude, longitude'.

    Parameters:
        geo_string (str): The geo_point_2d field value.

    Returns:
        tuple: (latitude, longitude) as floats, or (0.0, 0.0).
    """
    if not geo_string or "," not in geo_string:
        return 0.0, 0.0
    try:
        parts = geo_string.split(",")
        lat = float(parts[0].strip())
        lon = float(parts[1].strip())
        return lat, lon
    except (ValueError, IndexError):
        return 0.0, 0.0


class ParkRegistry:
    """Loads and stores Vancouver Parks data from a CSV file."""

    def __init__(self, file_path):
        """
        Initialize the ParkRegistry and load data from CSV.

        Parameters:
            file_path (str): Path to the Vancouver Parks CSV file.
        """
        self.file_path = file_path
        self.parks = []
        self.load_data()

    def load_data(self):
        """
        Read the parks CSV file, clean data, and create Park objects.
        Vancouver Open Data Portal exports CSV with semicolons.
        Skips rows with missing name or neighbourhood.
        """
        with open(self.file_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter=";")
            for row in reader:
                row = {k.strip(): (v.strip() if v else "")
                       for k, v in row.items()}

                name = row.get("Name", "")
                neighbourhood = row.get("NeighbourhoodName", "")
                if not name or not neighbourhood:
                    continue

                park_id = parse_int_safe(row.get("ParkID", ""))
                hectare = parse_float_safe(row.get("Hectare", ""))
                facilities = row.get("Facilities", "")
                washrooms = row.get("Washrooms", "")

                # Try geo_point_2d first, then GoogleMapDest
                lat, lon = parse_geo_point(row.get("geo_point_2d", ""))
                if lat == 0.0 and lon == 0.0:
                    lat, lon = parse_geo_point(
                        row.get("GoogleMapDest", ""))

                park = Park(park_id, name, neighbourhood, hectare,
                            facilities, washrooms, lat, lon)
                self.parks.append(park)

    def get_parks_by_neighbourhood(self, neighbourhood):
        """
        Get all parks in a specific neighbourhood.

        Parameters:
            neighbourhood (str): Neighbourhood name.

        Returns:
            list of Park: Parks in that neighbourhood.
        """
        return [p for p in self.parks
                if p.neighbourhood.lower() == neighbourhood.lower()]

    def get_all_neighbourhoods(self):
        """
        Get sorted list of unique neighbourhood names.

        Returns:
            list of str: Sorted neighbourhood names.
        """
        nbs = set()
        for park in self.parks:
            if park.neighbourhood:
                nbs.add(park.neighbourhood)
        return sorted(nbs)

    def get_park_count_by_neighbourhood(self):
        """
        Count parks per neighbourhood.

        Returns:
            dict: Neighbourhood name -> park count.
        """
        counts = {}
        for park in self.parks:
            nb = park.neighbourhood
            if nb:
                counts[nb] = counts.get(nb, 0) + 1
        return counts

    def get_total_hectares_by_neighbourhood(self):
        """
        Sum total park area per neighbourhood.

        Returns:
            dict: Neighbourhood name -> total hectares.
        """
        hectares = {}
        for park in self.parks:
            nb = park.neighbourhood
            if nb:
                hectares[nb] = hectares.get(nb, 0.0) + park.hectare
        return hectares

    def get_record_count(self):
        """Return total number of parks loaded."""
        return len(self.parks)


class FoodAssetRegistry:
    """Loads and stores community gardens and food trees data."""

    def __init__(self, file_path):
        """
        Initialize the FoodAssetRegistry and load data from CSV.

        Parameters:
            file_path (str): Path to the food assets CSV file.
        """
        self.file_path = file_path
        self.food_assets = []
        self.load_data()

    def load_data(self):
        """
        Read the food assets CSV file, clean data, and create
        FoodAsset objects. Skips the special pre-2010 survey row
        and rows with missing name or neighbourhood.
        """
        with open(self.file_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter=";")
            for row in reader:
                row = {k.strip(): (v.strip() if v else "")
                       for k, v in row.items()}

                name = row.get("NAME", "")

                # Skip the special aggregate row
                if "Private Developments" in name:
                    continue

                # Neighbourhood field is "Geo Local Area"
                neighbourhood = row.get("Geo Local Area", "")
                if not neighbourhood:
                    neighbourhood = row.get("NEIGHBOURHOOD", "")

                if not name or not neighbourhood:
                    continue

                map_id = row.get("MAPID", "")
                address = row.get("MERGED_ADDRESS", "")
                year = parse_int_safe(row.get("YEAR_CREATED", ""))
                num_plots = parse_int_safe(
                    row.get("NUMBER_OF_PLOTS", ""))
                food_tree_count = parse_int_safe(
                    row.get("NUMBER_OF_FOOD_TREES", ""))

                lat, lon = parse_geo_point(
                    row.get("geo_point_2d", ""))

                asset = FoodAsset(map_id, name, address, year,
                                  num_plots, food_tree_count,
                                  neighbourhood, lat, lon)
                self.food_assets.append(asset)

    def get_assets_by_neighbourhood(self, neighbourhood):
        """
        Get all food assets in a specific neighbourhood.

        Parameters:
            neighbourhood (str): Neighbourhood name.

        Returns:
            list of FoodAsset: Food assets in that neighbourhood.
        """
        return [a for a in self.food_assets
                if a.neighbourhood.lower() == neighbourhood.lower()]

    def get_all_neighbourhoods(self):
        """
        Get sorted list of unique neighbourhood names.

        Returns:
            list of str: Sorted neighbourhood names.
        """
        nbs = set()
        for asset in self.food_assets:
            if asset.neighbourhood:
                nbs.add(asset.neighbourhood)
        return sorted(nbs)

    def get_asset_count_by_neighbourhood(self):
        """
        Count food assets per neighbourhood.

        Returns:
            dict: Neighbourhood name -> food asset count.
        """
        counts = {}
        for asset in self.food_assets:
            nb = asset.neighbourhood
            if nb:
                counts[nb] = counts.get(nb, 0) + 1
        return counts

    def get_total_plots_by_neighbourhood(self):
        """
        Sum total garden plots per neighbourhood.

        Returns:
            dict: Neighbourhood name -> total plot count.
        """
        plots = {}
        for asset in self.food_assets:
            nb = asset.neighbourhood
            if nb:
                plots[nb] = plots.get(nb, 0) + asset.num_plots
        return plots

    def get_record_count(self):
        """Return total number of food assets loaded."""
        return len(self.food_assets)
