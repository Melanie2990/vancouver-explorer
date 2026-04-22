# Reflection — Milestone 2

## The question I wanted to answer

I started this project with one clear question: **do Vancouver
neighbourhoods with more park space also end up with more
community gardens and food trees, or do those two kinds of "green"
come from very different places?** Parks are usually a city-
planning decision made decades ago, while community gardens grow
bottom-up from residents who want to grow their own food. I
suspected the two would not track as tightly as people might
assume — and the project was a way to put that intuition in front
of real data.

## What the data actually showed

The Pearson correlation between park hectares per neighbourhood
and number of community food asset sites turned out to be only
weakly positive. The scatter plot (`03_parks_vs_food_scatter.png`)
makes the story obvious: **Mount Pleasant** is a clear outlier —
a dense, relatively small-park neighbourhood with *25* food asset
sites, the most in the entire dataset. Meanwhile **West End**,
which has the most park area in the city (over 400 ha, dominated
by Stanley Park), has only a handful of community gardens.

That led to the insight I liked most, and the one that only the
cross-dataset view can produce: the ratio of food assets to park
area is **~150× higher in Mount Pleasant than in the West End**.
So the story is not "parks attract gardens," it is almost the
opposite — community gardens tend to emerge in denser
neighbourhoods where residents *don't* have private yards or large
parks of their own. Community food assets are a response to an
absence, not an abundance, of green space.

The "parks but zero food assets" list (Arbutus-Ridge) and the
decade chart (`04_food_growth_by_decade.png`) reinforced this.
Most food assets were created in the 2000s and 2010s, with the
2010s alone accounting for 88 new sites — a genuine civic wave,
not a long-standing pattern.

## What I learned about structuring code

The class split in `design.md` held up better than I expected.
Adding Milestone 2 (`ChartMaker` and `MapBuilder`) did not require
changing a single line in `Park`, `FoodAsset`, `ParkRegistry`, or
`FoodAssetRegistry`. The registries already exposed the
aggregation methods I needed (`get_total_hectares_by_neighbourhood`,
`get_asset_count_by_neighbourhood`, etc.), so the new classes just
consumed them. That is the payoff of spending the time on
`design.md` before writing code — the boundaries between
responsibilities were already clear.

I also reused `pearson_correlation` and `simple_linear_regression`
from `analyzer.py` inside `ChartMaker` for the regression line on
the scatter plot, which made the chart match the text report
exactly rather than recomputing the statistics a second way.

## What was harder than I expected

- **Neighbourhood name joins.** The two datasets use slightly
  different field names (`NeighbourhoodName` vs. `Geo Local Area`)
  and there is enough variation in casing to need a case-
  insensitive match. If I were doing a bigger project I would
  normalise names once on load rather than re-matching each time.
- **Messy numeric fields.** The food asset dataset contains
  `"Y"` values in numeric columns to mean "yes but unknown count."
  I treat them as zero for aggregation, but this understates
  totals slightly. A more honest approach would be to distinguish
  "missing" from "zero" throughout.
- **Map readability.** With ~250 parks + ~170 food sites plotted,
  the raw map was unreadable. Switching to `MarkerCluster` and
  splitting parks and food assets into separate toggleable layers
  made it usable.

## Where I used AI, and where I didn't

I used Claude for matplotlib and folium boilerplate (axis
formatting, marker cluster setup, the legend overlay HTML) and to
tighten docstrings. I did **not** use AI for: choosing the two
datasets, framing the question, interpreting the scatter plot, or
deciding which insights to surface in the report. Those choices
are what make the project mine, and they are where the
interesting thinking happened.

## What I would do next

Given more time, I would pull in neighbourhood **population** from
the Vancouver Census local-area profiles and recompute food assets
*per capita* rather than per hectare of park. That would separate
two explanations I cannot distinguish with the current data:
"Mount Pleasant has lots of gardens because it is dense" vs.
"Mount Pleasant has lots of gardens because it has an unusually
active gardening community." Adding a third dataset would turn
the current "absence of green space" hypothesis into something I
could actually test.
