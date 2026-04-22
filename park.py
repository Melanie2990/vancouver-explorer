"""
Park entity class.
Represents a single park in the City of Vancouver with its location,
size, and facility information.
"""


class Park:
    """Represents a single Vancouver park."""

    def __init__(self, park_id, name, neighbourhood, hectare,
                 facilities, washrooms, latitude, longitude):
        """
        Initialize a Park instance.

        Parameters:
            park_id (int): Unique identifier for the park.
            name (str): Name of the park.
            neighbourhood (str): Neighbourhood the park belongs to.
            hectare (float): Area of the park in hectares.
            facilities (str): Description of available facilities.
            washrooms (str): Washroom availability info.
            latitude (float): Latitude coordinate.
            longitude (float): Longitude coordinate.
        """
        self.park_id = park_id
        self.name = name
        self.neighbourhood = neighbourhood
        self.hectare = hectare
        self.facilities = facilities
        self.washrooms = washrooms
        self.latitude = latitude
        self.longitude = longitude

    def has_facility(self, facility_name):
        """
        Check if this park has a specific facility.

        Parameters:
            facility_name (str): Facility to search for (case-insensitive).

        Returns:
            bool: True if the facility is found, False otherwise.
        """
        return facility_name.lower() in self.facilities.lower()

    def has_washroom(self):
        """
        Check if this park has washroom facilities.

        Returns:
            bool: True if washroom info is present and not empty.
        """
        return self.washrooms != "" and self.washrooms.lower() != "n"

    def __str__(self):
        """Return a human-readable string representation of the park."""
        return f"{self.name} ({self.hectare} ha, {self.neighbourhood})"

    def __repr__(self):
        """Return a detailed string for debugging."""
        return (f"Park(park_id={self.park_id}, name='{self.name}', "
                f"neighbourhood='{self.neighbourhood}', "
                f"hectare={self.hectare})")
