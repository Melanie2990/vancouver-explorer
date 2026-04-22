


Final Project - Technical Reference and Resources
Final Project  ·  Reference Page

# Final Project Description

CS 5001 / CS 5003  ·  Spring 2026  ·  Northeastern University Vancouver

## Final Project

Vancouver Outdoor & Community Explorer

**Weight:** 25% of final grade**Points:** 300 total**Collaboration:** Individual**No late submissions**

## What You Are Building

You will build a **Python data analysis application** that loads real, publicly available Metro Vancouver datasets, analyzes them, and communicates what it finds through text reports, charts, and an interactive map. By the end of the project, anyone will be able to visit your live GitHub Pages URL and explore Vancouver's data through the map you created — no Python required on their end.

This is not a toy exercise. You will work with  **the same open data that city planners, journalists, and civic technologists use** . The insights your program surfaces could genuinely help a newcomer find green space near transit, understand how parks are distributed across neighbourhoods, or discover which areas have the best combination of outdoor amenities and air quality.

## What the Finished Program Does

When a user runs `python main.py`, your program will:

📋

Print a text report

A formatted summary of both datasets with statistics and at least three insights — including one that only emerges when the two datasets are combined.

📊

Save chart images

At least three PNG charts (matplotlib or plotly) that visualize meaningful patterns in your data. Each chart answers a specific question.

🗺️

Save an interactive map

A folium HTML map of Metro Vancouver with clickable markers. This file is deployed to GitHub Pages so anyone can open it in a browser.

The program is structured using **object-oriented design** — at least three classes, each with a clear responsibility. This is not a single sprawling script: it is a well-organized codebase that someone else could read, understand, and extend.

## Your Two Datasets

Your application works with **two real, downloadable datasets** that you connect in a meaningful way.

Required — for everyone

🌲 Outdoor & Recreation

Parks, trails, green spaces, community centres, or outdoor amenities in Metro Vancouver. You choose which dataset(s) from a curated list.

Examples: Vancouver Parks CSV, Metro Vancouver Trails, Street Trees dataset

Your choice

🗂 Elective Theme

One additional theme that connects meaningfully with your outdoor data. Choose from air quality, transit, weather, demographics, accessibility, food assets, and more.

Examples: TransLink stops, Environment Canada weather, VPD crime statistics

The  **connection between your two themes is the analytical heart of this project** . It should produce insights that neither dataset could offer alone — for example, which parks are most accessible by transit, or whether neighbourhoods with fewer green spaces also have worse air quality. See the full project spec for the complete dataset list and example connections.

## What This Can Look Like — Some Inspiration

These are illustrative examples to help you picture the scope — not templates to copy. Your project should reflect your own question and curiosity.

🚌 Trail Access by Transit

Combined Metro Vancouver trail data with TransLink stop locations to rank trails by transit accessibility. Map showed transit-accessible trailheads; bar chart compared access scores by municipality.

🌫️ Green Space & Air Quality

Joined park density per neighbourhood with GVRD air quality monitoring data. Scatter plot showed correlation between tree canopy coverage and lower particulate readings near parks.

🏘️ Community Centres & Demographics

Mapped community centre locations against neighbourhood population density from census data. Identified underserved areas; folium map used colour-coded markers by service radius.

🌧️ Parks & Best Visit Times

Combined park facility data with Environment Canada historical weather to generate a "best months to visit" report per park type. Line chart showed seasonal temperature and rainfall patterns.

## Creativity and Best Practices — Both Matter

This project is deliberately open-ended. Within the structure described above,  **there is a large creative space that is entirely yours** . Your dataset choice, the question you decide to answer, the story your charts tell, the design of your map, the insights in your text report — all of these reflect your own thinking and curiosity. Two students working with the same themes should end up with substantially different projects.

At the same time, creativity does not replace craft. Your code will be evaluated against the same professional standards we have practiced all semester. **Both dimensions are graded, and both matter.**

✅ Where to be creative

* Which datasets you combine and why
* The question your project tries to answer
* Which insights your report highlights
* How you design and label your charts
* What information appears in your map popups
* How you structure and name your classes
* The story your reflection tells

📐 Where best practices are required

* Every function and class has a docstring
* Variable and function names are clear and descriptive
* Each class has a single, well-defined responsibility
* No magic numbers — use named constants
* Error handling for missing or malformed data
* Code is readable without needing comments on every line
* README documents how to install and run the project

💡 **The best projects find an interesting question and answer it clearly.** A focused, well-executed project that answers one good question is stronger than an ambitious project with messy code and vague insights. Start with the question, then build toward it.

## Timeline & Deliverables

Timeline & Deliverables| Phase | What you deliver | Points | Due |
| - | - | - | - |
| -------------------------------------------------------------------------------------------- |

| Milestone 1 | Class design document, data loading, text-based reports              | 100 | Week of Apr 6       |
| ----------- | -------------------------------------------------------------------- | --- | ------------------- |
| Code Walk   | In-person walkthrough of your Milestone 1 code & design              | 100 | Scheduled after M1  |
| Milestone 2 | Visualizations, interactive map, GitHub Pages deployment, reflection | 100 | Apr 21, 11:59 PM PT |

Note: Gradescope is set to Eastern Time (Boston). Please be mindful of the time difference when submitting.

## What You Will Learn

Object-Oriented ProgrammingReal-world data loading & cleaningText report generationmatplotlib / plotly chartsInteractive maps with foliumGitHub & GitHub PagesCross-dataset analysis & storytellingResponsible use of AI tools

## AI Tools Policy

For this project, AI tools (Claude, ChatGPT, GitHub Copilot, etc.) are  **permitted and encouraged** . Working alongside AI is a professional skill worth developing now.

Keep in mind:

* You are responsible for **understanding every line of code** you submit. The code walk exists precisely for this.
* AI tools are great for syntax and boilerplate. Your **dataset choice, cross-dataset insights, and design decisions** require your own thinking — and that is where the interesting work is.
* Document significant AI assistance in your README. This is a professional practice, not a penalty.

## Project Pages

Technical Reference & Resources
Datasets  ·  Libraries  ·  OOP Design Guide  ·  Tips  ·  Academic Integrity

Bookmark this page. It contains everything you need to get started and keep going — dataset sources, library installation, OOP design guidance, and practical tips from start to finish.

1. Datasets
   All datasets are freely available as CSV or JSON files from Metro Vancouver open data portals. Download them before you start coding — do not make live API calls in your submission. If you want to use a dataset not on this list, email your instructor for approval before Milestone 1.

🌲 Required — Outdoor & Recreation (choose at least one)

Required
Dataset	Where to find it
Vancouver Parks	opendata.vancouver.caLinks to an external site. → search "Parks"
Park Facilities	opendata.vancouver.caLinks to an external site. → search "Park facilities"
Metro Vancouver Trails	data.surrey.caLinks to an external site. or Metro Vancouver Open Data portal
Community Centres	opendata.vancouver.caLinks to an external site. → search "Community centres"
Street Trees	opendata.vancouver.caLinks to an external site. → search "Street trees"
🗂 Elective — Choose One Theme (must connect meaningfully with your outdoor data)

Elective
Dataset	Theme	Where to find it
Air Quality Monitoring	Health & Environment	data.vancouver.caLinks to an external site. or GVRD open data
Crime Statistics	Safety	geodash.vpd.caLinks to an external site. — Vancouver Police open data
TransLink Stop Data	Transit	developer.translink.caLinks to an external site. — open GTFS data
Historical Weather	Environment	climate.weather.gc.caLinks to an external site. — Environment Canada
Neighbourhood Demographics	Community	opendata.vancouver.caLinks to an external site. → Census local area profiles
Accessibility Amenities	Accessibility	opendata.vancouver.caLinks to an external site. → Accessibility features
Food Assets	Community	opendata.vancouver.caLinks to an external site. → Community gardens & markets
Business Licences	Urban Life	opendata.vancouver.caLinks to an external site. → Business licences
💡 Want to use a different dataset? Email your instructor for approval before Milestone 1. Proposals are welcome — just make sure the data is publicly downloadable as a CSV or JSON file.

2. Python Libraries
   Install the core libraries with a single command. Run this in your terminal once before you start:

pip install folium matplotlib plotly pandas
folium

Generates interactive Leaflet maps as self-contained HTML files. Used for your Milestone 2 map output.

python-visualization.github.io/foliumLinks to an external site.

matplotlib

The standard Python plotting library. Great for bar charts, line charts, scatter plots, and histograms saved as PNG files.

matplotlib.orgLinks to an external site.

plotly

Produces interactive charts (hover tooltips, zoom, etc.). A strong alternative or complement to matplotlib. Use plotly.express for the simplest API.

plotly.com/pythonLinks to an external site.

pandas

Not required, but highly recommended for loading and filtering CSV files. If you haven't used it before, this is a great project to learn it — AI tools can help you get started quickly.

pandas.pydata.orgLinks to an external site.

You are welcome to use additional libraries if they help your project — just document them in your README so your grader can install them. Some useful extras:

seaborn — nicer statistical charts built on matplotlib
geopandas — advanced geospatial data handling
requests — fetch supplementary data from a URL
csv — built-in Python module, no install needed
json — built-in Python module, no install needed
3. Object-Oriented Design Guide
Your program must define at least three classes, each with a clear, single responsibility. Here is how to think about structuring them.

Entity class

Models a single real-world item from your data. Its attributes mirror the fields in your dataset.

Park, Trail, WeatherRecord,
TransitStop, TreeRecord

Data loader / registry class

Responsible for reading a CSV or JSON file, creating entity objects, and storing them. Handles cleaning and validation.

ParkRegistry, WeatherLoader,
DatasetLoader

Analysis / report class

Computes statistics, finds cross-dataset insights, and generates output — text reports, chart data, or map content.

ReportGenerator, Analyser,
MapBuilder, ChartMaker

Design principles to follow:

Each class should model a real concept in your data domain — not just be a container for functions. Think about what data and behaviour naturally belong together.
Use instance methods and attributes. Avoid classes where everything is a standalone function with no shared state.
Inheritance is not required, but use it if it fits your design naturally. A clear, simple design is always valued over complexity for its own sake.
Write your design.md before you write most of your code. Good design comes first.
Minimal working example structure:

class Park:
    """Represents a single park from the Vancouver Parks dataset."""
    def __init__(self, name, neighbourhood, area_hectares, facilities):
        self.name = name
        ...

class ParkRegistry:
    """Loads and stores all Park objects from a CSV file."""
    def load_from_csv(self, filepath): ...
    def get_parks_in_neighbourhood(self, name): ...

class ReportGenerator:
    """Produces text reports and chart data from loaded datasets."""
    def print_summary(self, registry): ...
    def cross_dataset_insight(self, parks, weather): ...
4. Tips for Success
📂
Start with the data, not the code

Download your datasets and open them in a spreadsheet or text editor before writing a single line of Python. What columns exist? What is missing or messy? What does a typical row look like? Understanding the data first makes everything easier.

✏️
Design before you code

The design.md document is not busywork. Students who spend time thinking about their class structure before writing code consistently produce cleaner, faster projects. Sketch your classes on paper first if it helps.

🔗
Plan your cross-dataset insight from day one

This is the hardest part to bolt on at the last minute. Know from the start what question your two datasets will answer together. If you can't articulate the connection clearly in a sentence, rethink your dataset choice before you invest too much time.

🗂
Test with a small subset first

If your dataset has 10,000 rows, develop and test with the first 100. Faster feedback loops mean you catch bugs earlier. Switch to the full dataset once your logic is solid.

🗺️
Get a basic map working early

A folium map with a single marker is five lines of code. Get something on screen in your first session, then improve it incrementally. A working simple map is always worth more than a broken ambitious one.

🤖
Use AI tools strategically

AI is great for: understanding library documentation, debugging tricky errors, and generating boilerplate. AI is not great for: knowing what your specific data looks like, deciding which insights are meaningful, or making design decisions. Treat generated code as a starting point — real data is messy in ways AI won't anticipate.

📊
Every chart should answer a specific question

Before making any chart, write a comment in your code stating the question it answers — for example: "Which neighbourhoods have the most park area per resident?" If you can't write that comment, the chart isn't ready yet.

5. Academic Integrity
   This is an individual project. You may discuss high-level ideas with classmates, but all code must be written by you (with AI assistance as described in the project overview). The following are violations of the academic integrity policy:

Sharing code with another student, or using code shared by one
Copying code from online sources and submitting it as your own
Submitting work from a previous semester of this or any other course
Having someone else write significant portions of your project
When in doubt, ask before you act — it is always better to check than to guess. Post a private question on Piazza or email your instructor.
