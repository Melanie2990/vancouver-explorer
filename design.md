# Design Document — Vancouver Parks & Community Food Assets Explorer

## Project Overview

This project explores the relationship between parks and community food assets (community gardens and food trees) across Vancouver neighbourhoods. By combining the City of Vancouver's Parks dataset with the Community Gardens and Food Trees dataset, the program analyzes whether neighbourhoods with more green park space also have more food-growing resources available to residents. The program loads both datasets, computes statistics per neighbourhood, generates a formatted text report with insights, and prints it to the console.

## Datasets

1. **Vancouver Parks** (Required — Outdoor & Recreation)
   - Source: City of Vancouver Open Data Portal
   - Download: https://opendata.vancouver.ca/explore/dataset/parks/export/
   - Format: CSV (semicolon-delimited)
   - Key fields: ParkID, Name, Hectare, NeighbourhoodName, Facilities, Washrooms, geo_point_2d

2. **Community Gardens and Food Trees** (Elective — Community / Food Assets)
   - Source: City of Vancouver Open Data Portal
   - Download: https://opendata.vancouver.ca/explore/dataset/community-gardens-and-food-trees/export/
   - Format: CSV (semicolon-delimited)
   - Key fields: MAPID, NAME, ADDRESS, YEAR, NUMBER_OF_PLOTS, FOOD_TREE_COUNT, NEIGHBOURHOOD, geo_point_2d

## Class Design

### 1. `Park` (Entity Class) — `park.py`

**Responsibility:** Represents a single park in Vancouver. Stores the park's identifying information, location, size, and available facilities.

**Key Attributes:**
- `park_id` (int): Unique identifier for the park
- `name` (str): Name of the park
- `neighbourhood` (str): The neighbourhood the park belongs to
- `hectare` (float): Area of the park in hectares
- `facilities` (str): Description of available facilities
- `washrooms` (str): Washroom availability information
- `latitude` (float): Latitude coordinate
- `longitude` (float): Longitude coordinate

**Key Methods:**
- `__init__(self, ...)`: Initializes a Park instance with all attributes.
- `has_facility(self, facility_name)`: Returns True if the park contains the given facility (case-insensitive).
- `has_washroom(self)`: Returns True if the park has washroom facilities.
- `__str__(self)`: Returns a human-readable string like "Stanley Park (115.6 ha, West End)".

### 2. `FoodAsset` (Entity Class) — `food_asset.py`

**Responsibility:** Represents a single community garden or food tree site in Vancouver. Stores the site's name, location, number of garden plots, food tree count, and the year it was established.

**Key Attributes:**
- `map_id` (str): Unique identifier for the food asset
- `name` (str): Name of the community garden or food tree site
- `address` (str): Street address
- `year` (int): Year the site was established
- `num_plots` (int): Number of garden plots at the site
- `food_tree_count` (int): Number of food trees at the site
- `neighbourhood` (str): Neighbourhood where the site is located
- `latitude` (float): Latitude coordinate
- `longitude` (float): Longitude coordinate

**Key Methods:**
- `__init__(self, ...)`: Initializes a FoodAsset instance.
- `is_garden(self)`: Returns True if the site has garden plots (num_plots > 0).
- `has_food_trees(self)`: Returns True if the site has food trees (food_tree_count > 0).
- `__str__(self)`: Returns a readable string like "Strathcona Community Garden (45 plots, Strathcona)".

### 3. `ParkRegistry` (Data Loader Class) — `data_loader.py`

**Responsibility:** Loads the Vancouver Parks CSV file, creates Park objects, and provides methods to query and aggregate park data.

**Key Attributes:**
- `parks` (list of Park): All loaded Park objects
- `file_path` (str): Path to the parks CSV file

**Key Methods:**
- `__init__(self, file_path)`: Initializes the registry and triggers data loading.
- `load_data(self)`: Reads the CSV, cleans data, parses coordinates, and creates Park objects.
- `get_parks_by_neighbourhood(self, neighbourhood)`: Returns parks in the given neighbourhood.
- `get_all_neighbourhoods(self)`: Returns sorted list of unique neighbourhood names.
- `get_park_count_by_neighbourhood(self)`: Returns dict mapping neighbourhood to park count.
- `get_total_hectares_by_neighbourhood(self)`: Returns dict mapping neighbourhood to total park hectares.
- `get_record_count(self)`: Returns total number of parks.

### 4. `FoodAssetRegistry` (Data Loader Class) — `data_loader.py`

**Responsibility:** Loads the Community Gardens and Food Trees CSV file, creates FoodAsset objects, and provides methods to query and aggregate food asset data.

**Key Attributes:**
- `food_assets` (list of FoodAsset): All loaded FoodAsset objects
- `file_path` (str): Path to the food assets CSV file

**Key Methods:**
- `__init__(self, file_path)`: Initializes the registry and triggers data loading.
- `load_data(self)`: Reads the CSV, cleans data, parses numeric fields, and creates FoodAsset objects.
- `get_assets_by_neighbourhood(self, neighbourhood)`: Returns food assets in the given neighbourhood.
- `get_all_neighbourhoods(self)`: Returns sorted list of unique neighbourhood names.
- `get_asset_count_by_neighbourhood(self)`: Returns dict mapping neighbourhood to food asset count.
- `get_total_plots_by_neighbourhood(self)`: Returns dict mapping neighbourhood to total garden plots.
- `get_record_count(self)`: Returns total number of food assets.

### 5. `ReportGenerator` (Analysis Class) — `analyzer.py`

**Responsibility:** Takes a ParkRegistry and a FoodAssetRegistry, performs cross-dataset analysis, computes statistics, and generates formatted console output.

**Key Attributes:**
- `park_registry` (ParkRegistry): The loaded parks data
- `food_registry` (FoodAssetRegistry): The loaded food assets data
- `shared_neighbourhoods` (list of str): Neighbourhoods present in both datasets

**Key Methods:**
- `__init__(self, park_registry, food_registry)`: Initializes the analyzer and identifies shared neighbourhoods.
- `find_shared_neighbourhoods(self)`: Returns neighbourhoods appearing in both datasets.
- `compute_parks_summary(self)`: Returns summary statistics for parks.
- `compute_food_summary(self)`: Returns summary statistics for food assets.
- `compute_cross_dataset_insight(self)`: Analyzes the correlation between park area and food assets per neighbourhood.
- `compute_food_growth_insight(self)`: Analyzes how community gardens have grown over time.
- `compute_underserved_insight(self)`: Identifies neighbourhoods lacking food assets despite having parks.
- `generate_report(self)`: Prints the full formatted text report to the console.

## How the Classes Interact

1. `text_report.py` (the main script) creates a `ParkRegistry` and a `FoodAssetRegistry`, each loading their respective CSV files.
2. Both registries parse the raw CSV rows into `Park` and `FoodAsset` entity objects.
3. A `ReportGenerator` is created with both registries.
4. The `ReportGenerator` calls methods on both registries to aggregate data by neighbourhood, then computes insights by comparing park distribution with food asset distribution.
5. It prints the formatted report with both dataset summaries, three insights, and the cross-dataset connection.

The entity classes (`Park`, `FoodAsset`) are independent. The registry classes depend on their respective entity classes. The `ReportGenerator` depends on both registries and coordinates the analysis.
