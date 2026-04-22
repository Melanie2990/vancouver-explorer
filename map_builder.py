"""
MapBuilder class.
Produces an interactive folium HTML map of Vancouver parks and
community food assets. The resulting file can be opened directly
in a browser or deployed to GitHub Pages.
"""

import os
import folium
from folium.plugins import MarkerCluster


# Map styling / layout constants
VANCOUVER_CENTER = (49.2577, -123.1207)
DEFAULT_ZOOM = 12
PARK_MARKER_COLOR = "green"
GARDEN_MARKER_COLOR = "orange"
FOOD_TREE_MARKER_COLOR = "darkred"
PARK_ICON = "tree"
GARDEN_ICON = "leaf"
FOOD_TREE_ICON = "tree"


class MapBuilder:
    """Build an interactive folium map of parks and food assets."""

    def __init__(self, park_registry, food_registry,
                 output_path="docs/index.html"):
        """
        Initialize the MapBuilder.

        Parameters:
            park_registry (ParkRegistry): Loaded parks data.
            food_registry (FoodAssetRegistry): Loaded food data.
            output_path (str): Where the HTML map will be saved.
                Defaults to docs/index.html so it is ready for
                GitHub Pages deployment.
        """
        self.park_registry = park_registry
        self.food_registry = food_registry
        self.output_path = output_path

    def _build_base_map(self):
        """Create the base Leaflet map centred on Vancouver."""
        fmap = folium.Map(
            location=VANCOUVER_CENTER,
            zoom_start=DEFAULT_ZOOM,
            tiles="OpenStreetMap",
        )
        folium.TileLayer(
            "CartoDB positron", name="Light (Positron)").add_to(fmap)
        return fmap

    def _add_parks_layer(self, fmap):
        """Add park markers, clustered, as a toggleable layer."""
        layer = folium.FeatureGroup(name="Parks", show=True)
        cluster = MarkerCluster().add_to(layer)
        added = 0
        for park in self.park_registry.parks:
            if park.latitude == 0.0 and park.longitude == 0.0:
                continue
            popup_html = (
                f"<b>{park.name}</b><br>"
                f"Neighbourhood: {park.neighbourhood}<br>"
                f"Size: {park.hectare:.2f} hectares<br>"
                f"Washrooms: "
                f"{'Yes' if park.has_washroom() else 'No'}"
            )
            folium.Marker(
                location=(park.latitude, park.longitude),
                popup=folium.Popup(popup_html, max_width=280),
                tooltip=park.name,
                icon=folium.Icon(color=PARK_MARKER_COLOR,
                                 icon=PARK_ICON, prefix="fa"),
            ).add_to(cluster)
            added += 1
        layer.add_to(fmap)
        return added

    def _add_food_layer(self, fmap):
        """Add food asset markers, clustered, as a toggleable layer."""
        layer = folium.FeatureGroup(name="Community Food Assets",
                                    show=True)
        cluster = MarkerCluster().add_to(layer)
        added = 0
        for asset in self.food_registry.food_assets:
            if asset.latitude == 0.0 and asset.longitude == 0.0:
                continue

            # Colour/icon based on whether it is a garden or trees
            if asset.is_garden():
                color = GARDEN_MARKER_COLOR
                icon = GARDEN_ICON
                kind = "Community garden"
            elif asset.has_food_trees():
                color = FOOD_TREE_MARKER_COLOR
                icon = FOOD_TREE_ICON
                kind = "Food tree site"
            else:
                color = GARDEN_MARKER_COLOR
                icon = GARDEN_ICON
                kind = "Food asset"

            detail_parts = []
            if asset.num_plots > 0:
                detail_parts.append(f"{asset.num_plots} garden plots")
            if asset.food_tree_count > 0:
                detail_parts.append(
                    f"{asset.food_tree_count} food trees")
            details = (", ".join(detail_parts)
                       if detail_parts else "No plot/tree counts")

            year_text = asset.year if asset.year > 0 else "unknown"
            popup_html = (
                f"<b>{asset.name}</b><br>"
                f"Type: {kind}<br>"
                f"Neighbourhood: {asset.neighbourhood}<br>"
                f"Address: {asset.address}<br>"
                f"Year established: {year_text}<br>"
                f"Details: {details}"
            )
            folium.Marker(
                location=(asset.latitude, asset.longitude),
                popup=folium.Popup(popup_html, max_width=300),
                tooltip=asset.name,
                icon=folium.Icon(color=color, icon=icon,
                                 prefix="fa"),
            ).add_to(cluster)
            added += 1
        layer.add_to(fmap)
        return added

    def _add_title(self, fmap, park_count, food_count):
        """Overlay a title/legend box on the map."""
        title_html = f"""
        <div style="
            position: fixed;
            top: 12px; left: 60px; z-index: 9999;
            background: rgba(255,255,255,0.9);
            padding: 10px 14px; border-radius: 6px;
            font-family: Arial, sans-serif; font-size: 13px;
            box-shadow: 0 1px 4px rgba(0,0,0,0.2);">
          <b>Vancouver Outdoor & Community Food Explorer</b><br>
          <span style="color:#2e8b57;">&#11044;</span>
            {park_count} parks &nbsp;
          <span style="color:#d2691e;">&#11044;</span>
            community gardens &nbsp;
          <span style="color:#8b0000;">&#11044;</span>
            food tree sites<br>
          <span style="font-size:11px; color:#555;">
            Click any marker for details. Use the layer control
            (top right) to toggle layers.</span>
        </div>
        """
        fmap.get_root().html.add_child(folium.Element(title_html))

    def build(self):
        """
        Build the map and save it to the output path.

        Returns:
            str: Full path to the saved HTML file.
        """
        fmap = self._build_base_map()
        park_count = self._add_parks_layer(fmap)
        food_count = self._add_food_layer(fmap)
        self._add_title(fmap, park_count, food_count)
        folium.LayerControl(collapsed=False).add_to(fmap)

        out_dir = os.path.dirname(self.output_path)
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)
        fmap.save(self.output_path)
        return self.output_path
