# Vancouver Outdoor & Community Food Explorer

A Python data analysis application that explores the relationship
between **parks** and **community food assets** (community gardens
and food trees) across Vancouver neighbourhoods. It produces:

- a formatted **text report** with cross-dataset insights,
- at least **four PNG charts** (answering specific questions), and
- an **interactive folium map** of every park and food asset, which
  is deployed to GitHub Pages so anyone can browse the data in
  their browser — no Python required on their end.

## Live Map (GitHub Pages)

Once deployed, the interactive map is available at:

```text
https://<your-github-username>.github.io/<your-repo-name>/
```

The deployed file is `docs/index.html`, which the included `main.py`
regenerates on every run.

## Datasets

Both datasets are real, publicly available CSV files from the City
of Vancouver Open Data Portal.

### 1. Vancouver Parks (Required — Outdoor & Recreation)

- **Source:** City of Vancouver Open Data Portal
- **Download:** [opendata.vancouver.ca — Parks](https://opendata.vancouver.ca/explore/dataset/parks/export/)
  (select **CSV** format)
- **Save as:** `parks.csv` in the project root.

### 2. Community Gardens and Food Trees (Elective — Community)

- **Source:** City of Vancouver Open Data Portal
- **Download:** [opendata.vancouver.ca — Community Gardens & Food Trees](https://opendata.vancouver.ca/explore/dataset/community-gardens-and-food-trees/export/)
  (select **CSV** format)
- **Save as:** `community-gardens-and-food-trees.csv` in the project
  root.

Both files use **semicolon (`;`) delimiters** — this is handled
automatically by the loader.

## Installation

1. Install Python 3.9 or newer.
2. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```

   `requirements.txt` contains:

   - `folium` — interactive Leaflet maps
   - `matplotlib` — PNG chart generation

3. Place both CSV files in the project root (see above).

## How to Run

```bash
python main.py
```

Running `main.py` will:

1. Load and clean both datasets.
2. Print the full text report to the console.
3. Save four PNG charts to `charts/`.
4. Save the interactive map to `docs/index.html`.

Open `docs/index.html` in any web browser to explore the map
locally.

### Optional utilities

- `python check_csv.py` — quickly verify the CSV headers match
  what the loaders expect.
- `python text_report.py` — Milestone 1 entry point; prints only
  the text report.

## Project Structure

```text
├── main.py              # Main entry point (text report + charts + map)
├── text_report.py       # Milestone 1 entry point (report only)
├── check_csv.py         # Utility to inspect CSV headers
│
├── park.py              # Park entity class
├── food_asset.py        # FoodAsset entity class
├── data_loader.py       # ParkRegistry and FoodAssetRegistry loaders
├── analyzer.py          # ReportGenerator analysis class
├── charts.py            # ChartMaker visualisation class
├── map_builder.py       # MapBuilder folium map class
│
├── charts/              # Generated PNG charts (output)
├── docs/                # GitHub Pages folder: contains index.html map
│
├── parks.csv                                  # Dataset 1 (download)
├── community-gardens-and-food-trees.csv       # Dataset 2 (download)
│
├── requirements.txt     # Python library dependencies
├── design.md            # Class design document (Milestone 1)
├── reflection.md        # Milestone 2 reflection
└── README.md            # This file
```

## Class Overview

- **Entity classes** — `Park`, `FoodAsset`
- **Loader / registry classes** — `ParkRegistry`, `FoodAssetRegistry`
- **Analysis classes** — `ReportGenerator`, `ChartMaker`, `MapBuilder`

Each class has a single, clearly documented responsibility. See
[design.md](design.md) for the full design.

## Charts Produced

Every chart answers a specific question:

1. **Top park neighbourhoods** — Which neighbourhoods have the most
   total park area?
2. **Top food-asset neighbourhoods** — Where are community gardens
   and food trees concentrated?
3. **Park area vs. food assets (scatter + regression)** —
   *Cross-dataset.* Do neighbourhoods with more park space also
   have more community food assets?
4. **Food asset growth by decade** — When did Vancouver's community
   food network grow the most?

## Insights in the Text Report

The report includes three analytical insights, one of which only
emerges from combining the two datasets:

1. **Pearson correlation + linear regression** between park area
   and food-asset count per neighbourhood.
2. **Decade-by-decade growth** of community food assets.
3. **Food-asset density + underserved areas** (cross-dataset) —
   food sites per 10 hectares of park space, plus a list of
   neighbourhoods that have parks but *zero* community food assets.

## Deploying the Map to GitHub Pages

### A. First-time setup (if this folder is not a git repo yet)

Run these commands in the project root:

```bash
git init
git add .
git commit -m "Initial final project submission"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo-name>.git
git push -u origin main
```

If you already have a git repo, you can skip this section.

### B. Generate the latest map output

```bash
python main.py
```

This regenerates `docs/index.html` (the file GitHub Pages serves).

### C. Enable GitHub Pages

1. Open your repository on GitHub.
2. Go to **Settings → Pages**.
3. Under **Build and deployment**, set **Source** to
  **Deploy from a branch**.
4. Set **Branch** to **main** and folder to **/docs**.
5. Click **Save**.
6. Wait 1-3 minutes, then refresh the Pages section.

Your live map URL will look like:

```text
https://<your-username>.github.io/<your-repo-name>/
```

### D. Update the live map after code/data changes

Each time you change analysis, charts, or data:

```bash
python main.py
git add .
git commit -m "Update map and analysis outputs"
git push
```

Because `main.py` writes directly to `docs/index.html`, pushing those
changes updates the deployed map.

### E. Quick troubleshooting

- If the URL shows 404, confirm Pages is set to **main /docs**.
- Confirm the deployed file is named exactly `docs/index.html`.
- If the site looks old, wait a minute and hard refresh the browser.

## Known Limitations

- Both Vancouver Open Data portal exports use semicolon delimiters
  — the loaders hard-code that assumption.
- Neighbourhood names may differ slightly between datasets. The
  program uses case-insensitive matching to join them.
- The food assets dataset lists some `NUMBER_OF_PLOTS` or
  `NUMBER_OF_FOOD_TREES` values as `"Y"` (meaning "yes, but exact
  count unknown"). These are treated as `0` in numeric sums.
- The aggregate row `"0 - Private Developments - Community Shared
  (pre-2010)"` is filtered out during loading.
- Records with missing coordinates are skipped on the map but
  still counted in the text report.

## AI Assistance Disclosure

Claude (Anthropic) was used to help scaffold the class structure,
generate boilerplate for folium and matplotlib, and write
docstrings. All dataset choices, cross-dataset questions, design
decisions, and the interpretation of results were the author's
own. All code was reviewed, tested, and understood before
submission.
