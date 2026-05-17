# 🚀 Getting Started with NL2Viz Pro

## Installation

### 1. Clone/Download Repository

```bash
cd nl2viz_pro
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Or manually:
```bash
pip install pandas numpy matplotlib seaborn plotly openpyxl gradio
```

### 3. Install Package

```bash
pip install -e .
```

## Your First Visualization

### Option 1: CLI (Quickest)

```bash
# Create sample data (optional)
python example.py

# Visualize
nl2viz "show sales by region" samples/sales_data.csv
```

### Option 2: Python Script

Create `my_viz.py`:

```python
from nl2viz_pro import visualize

# One-liner
visualize("show sales by region", "data.csv")
```

Run:
```bash
python my_viz.py
```

### Option 3: Jupyter Notebook

```python
from nl2viz_pro import NL2VizPro

# Create instance
viz = NL2VizPro()

# Load data
viz.load_data("data.csv")

# Visualize
result = viz.visualize("show revenue by category")

# Access components
figure = result['figure']
insights = result['insights']
```

## Common Tasks

### Load Multiple File Formats

```python
from nl2viz_pro import NL2VizPro

viz = NL2VizPro()

# CSV
viz.load_data("sales.csv")

# Excel
viz.load_data("data.xlsx")

# JSON
viz.load_data("records.json")

# SQLite
viz.load_data("database.db")

# Pandas DataFrame
import pandas as pd
df = pd.read_csv("data.csv")
viz.load_data(df)
```

### Handle Different Chart Types

```python
# Bar chart (default for categories)
viz.visualize("show total by category")

# Line chart (for time series)
viz.visualize("trend over time")

# Pie chart
viz.visualize("pie chart of distribution")

# Scatter plot
viz.visualize("relationship between x and y")

# Histogram
viz.visualize("distribution of values")

# Box plot
viz.visualize("box plot of data")

# Heatmap
viz.visualize("correlation heatmap")
```

### Use Different Visualization Libraries

```python
# Matplotlib (default, static)
viz.visualize("show data", library='matplotlib')

# Seaborn (statistical, publication-quality)
viz.visualize("show data", library='seaborn')

# Plotly (interactive, web-ready)
viz.visualize("show data", library='plotly')
```

### Save Visualizations

```python
# Matplotlib → PNG
result = viz.visualize(
    "show data",
    save="output.png"
)

# Plotly → HTML (interactive)
result = viz.visualize(
    "show data",
    library='plotly',
    save="output.html"
)
```

### Get Column Information

```python
viz.load_data("data.csv")

# List all columns
print(viz.get_columns())
# Output: ['Date', 'Region', 'Sales', 'Profit', ...]

# Get column suggestion
print(viz.suggest_column("revenu"))
# Output: 'revenue' (typo corrected)

# Get data info
info = viz.get_data_info()
print(info['shape'])      # (100, 5)
print(info['dtypes'])     # {...}

# Quick stats
viz.quick_stats()
```

### Batch Process Multiple Files

```python
from pathlib import Path

viz = NL2VizPro()

for csv_file in Path("data/").glob("*.csv"):
    print(f"Processing {csv_file.name}...")
    
    viz.load_data(csv_file)
    
    result = viz.visualize(
        "show summary",
        save=f"output/{csv_file.stem}.png"
    )
    
    print(f"  Rows: {result['data'].shape}")
    print(f"  Chart: {result['intent']['chart_type']}")
```

### Handle Errors Gracefully

```python
from nl2viz_pro import NL2VizPro

viz = NL2VizPro()

try:
    viz.load_data("nonexistent.csv")
except FileNotFoundError as e:
    print(f"File error: {e}")
    # Handle...

try:
    result = viz.visualize("show invalid_column")
except ValueError as e:
    print(f"Column error: {e}")
    # Suggest alternatives
    match = viz.suggest_column("invalid_column")
    print(f"Did you mean: {match}?")
```

## Tips & Tricks

### 1. Chain Methods

```python
result = viz.load_data("data.csv").visualize("show data")
```

### 2. Reuse Loaded Data

```python
viz.load_data("large_file.csv")  # Load once

# Query multiple times (fast!)
viz.visualize("show sales by region")
viz.visualize("profit trend")
viz.visualize("distribution of quantities")
```

### 3. Disable Auto-Features

```python
result = viz.visualize(
    "show data",
    show=False,           # Don't display
    show_insights=False   # Don't print insights
)

# Access results programmatically
figure = result['figure']
data = result['data']
```

### 4. Customize Visualization Style

```python
viz.set_style(
    style='darkgrid',
    palette='husl',
    figure_size=(14, 8)
)

viz.visualize("show data")  # Uses custom style
```

### 5. Use Fuzzy Column Matching

```python
# These all match correctly:
viz.visualize("show revenu by category")      # typo corrected
viz.visualize("earnings by region")           # synonym matched
viz.visualize("sales_data by area")           # fuzzy match
```

## Troubleshooting

### Issue: "File not found"

```python
# Check file exists
import os
if os.path.exists("data.csv"):
    viz.load_data("data.csv")
else:
    print("File not found!")
```

### Issue: "Column not found"

```python
viz.load_data("data.csv")

# List available columns
print(viz.get_columns())

# Get suggestion
print(viz.suggest_column("your_typo"))
```

### Issue: "Empty data after processing"

```python
# Check what was processed
result = viz.visualize("show data", show=False)
print(f"Rows in result: {len(result['data'])}")
print(f"Columns: {result['data'].columns}")
```

### Issue: Chart not displaying

```python
# Use save instead
result = viz.visualize(
    "show data",
    show=False,
    save="output.png"
)
print("Saved to output.png")
```

### Issue: Slow performance

```python
# Use seaborn instead of default
result = viz.visualize(
    "show data",
    library='seaborn'  # Faster for large datasets
)

# Or enable sampling
from nl2viz_pro.core import DataProcessor
sampled_df, was_sampled = DataProcessor.handle_large_dataset(df)
```

## Example Workflows

### Workflow 1: Quick Data Exploration

```python
from nl2viz_pro import visualize

# Quick checks
visualize("distribution of data", "data.csv")
visualize("correlation heatmap", "data.csv")
visualize("summary statistics", "data.csv")
```

### Workflow 2: Report Generation

```python
from nl2viz_pro import NL2VizPro

viz = NL2VizPro()
viz.load_data("quarterly_sales.csv")

# Generate multiple visualizations
queries = [
    "total sales by region",
    "profit trend",
    "top products",
    "correlation between price and quantity",
]

for i, query in enumerate(queries, 1):
    result = viz.visualize(
        query,
        save=f"report_chart_{i}.png"
    )
    print(f"Chart {i}: {result['intent']['chart_type']}")
```

### Workflow 3: Batch Analysis

```python
from pathlib import Path
from nl2viz_pro import visualize

output_dir = Path("analysis_output")
output_dir.mkdir(exist_ok=True)

for data_file in Path("data_files/").glob("*.csv"):
    result = visualize(
        "summary analysis",
        str(data_file),
        save=str(output_dir / f"{data_file.stem}_analysis.png")
    )
```

### Workflow 4: Interactive Exploration

```python
from nl2viz_pro import NL2VizPro

viz = NL2VizPro()
viz.load_data("data.csv")

# Print available columns
viz.quick_stats()

# Interactive queries
while True:
    query = input("\n📝 Enter query (or 'quit'): ")
    if query.lower() == 'quit':
        break
    
    try:
        viz.visualize(query)
    except Exception as e:
        print(f"❌ Error: {e}")
```

## Next Steps

1. **Run Examples:** `python example.py`
2. **Read Full Docs:** See [README.md](README.md)
3. **Understand Architecture:** See [ARCHITECTURE.md](ARCHITECTURE.md)
4. **Explore Code:** Check individual modules in `core/`
5. **Build Custom Features:** Extend as needed

---

**Happy visualizing! 📊✨**
