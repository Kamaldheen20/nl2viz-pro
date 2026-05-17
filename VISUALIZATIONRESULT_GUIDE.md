# VisualizationResult - Chart Output Object

## Overview
The `VisualizationResult` is the object returned by `visualize()`. It automatically displays your chart and provides convenient methods for saving and accessing data.

## Key Features

### 1. **Auto-Display** 🎨
Charts automatically display in your environment:
- **Jupyter Notebooks**: Displays inline using `_repr_html_()`
- **Interactive Python**: Opens in separate matplotlib window
- **Scripts**: Figure object available for further use

### 2. **Rich Representation** 📋
When printed or viewed in console, shows a clear summary:
```
===================================================================
✅ CHART CREATED: BAR
===================================================================
Query: show sales by region
Chart Type: bar
Axes: X=Region, Y=Sales
Data Points: 15 rows
===================================================================
Use .save() to export the chart to a file.
Access .figure, .insights, .data for detailed data.
===================================================================
```

### 3. **Easy File Export** 💾
```python
# Auto-save with timestamp
result.save()
# → Saves to: chart_outputs/bar_20260517_142530.png

# Custom path
result.save("my_chart.png")
# → Saves to: my_chart.png
```

## Properties and Methods

### Properties
```python
result.figure          # Matplotlib or Plotly figure object
result.insights        # Generated insights dictionary
result.intent          # Chart metadata (type, columns, etc.)
result.data           # Processed DataFrame used for visualization
result.processed_data # Original processed data before visualization
result.query          # The natural language query used
result.library        # Visualization library used ('matplotlib', 'plotly', etc.)
```

### Methods
```python
result.save(filepath=None)     # Save chart to file
result.show()                  # Display in separate window
result.to_dict()              # Convert to dictionary (legacy)
result._repr_html_()          # HTML representation (Jupyter)
```

## Usage Examples

### Example 1: Simple Visualization
```python
from nl2viz_pro import visualize

# Chart displays automatically!
result = visualize("show sales by region", "sales_data.csv")

# Save the chart
result.save("region_analysis.png")
```

### Example 2: Jupyter Notebook
```python
# In a Jupyter cell
result = visualize("correlation matrix", df)

# Chart displays inline automatically
# Save for reference
result.save("correlations.png")
```

### Example 3: Batch Processing
```python
from nl2viz_pro import NL2VizPro

viz = NL2VizPro()
viz.load_data("data.csv")

queries = [
    "show sales by region",
    "profit trend",
    "product distribution",
]

for query in queries:
    result = viz.visualize(query)
    result.save()  # Auto-timestamps prevent overwrites
    # Continue to next visualization
```

### Example 4: Access Underlying Data
```python
result = visualize("sales by region", "data.csv")

# Get the processed data
sales_data = result.data
print(sales_data.head())

# Get insights
print(result.insights)

# Get chart metadata
print(f"Chart type: {result.intent['chart_type']}")
print(f"X axis: {result.intent['x_column']}")
print(f"Y axis: {result.intent['y_column']}")
```

### Example 5: Suppress Automatic Display
```python
# Control display behavior
result = visualize(
    "show sales",
    data_source="data.csv",
    show_window=False,      # Don't open separate window
    show_insights=False     # Don't print insights
)

# Still have access to everything
print(result)           # Shows summary
result.save("chart.png") # Save manually
```

## How It Works

### Auto-Display Flow
1. **Create Chart**: `visualize()` processes data and creates figure
2. **Create Result**: Wraps figure in `VisualizationResult` object
3. **Display**: 
   - Jupyter: Calls `_repr_html_()` for inline display
   - Terminal: Opens matplotlib window automatically
   - IPython: Uses IPython display module
4. **Return**: Result object ready for further use

### File Saving
- **Auto-timestamp**: Prevents overwriting with format `chart_type_YYYYMMDD_HHMMSS.png`
- **Custom paths**: Support any file path and format supported by matplotlib
- **Safe**: Creates `chart_outputs/` directory if it doesn't exist

## Backward Compatibility

If you need the old dictionary format:
```python
result = visualize("show sales", "data.csv")

# Convert to dictionary (for legacy code)
result_dict = result.to_dict()

# Access like before
fig = result_dict['figure']
insights = result_dict['insights']
```

## Common Patterns

### Pattern 1: Quick Visualization + Save
```python
result = visualize("show top products", "data.csv")
result.save("top_products_analysis.png")
```

### Pattern 2: Notebook Exploration
```python
# Each cell creates a new visualization
result = visualize("sales by region", data)      # Displays
result = visualize("profit trend", data)         # Displays
result = visualize("customer segments", data)    # Displays
```

### Pattern 3: Production Batch Processing
```python
viz = NL2VizPro()
viz.load_data("production_data.csv")

for report_name, query in report_configs:
    result = viz.visualize(query, auto_save=True)
    # Charts saved automatically
```

### Pattern 4: Custom Figure Handling
```python
result = visualize("show sales", "data.csv")

# Get the figure for custom modifications
fig = result.figure

# Add custom elements if needed
fig.suptitle("Custom Title", fontsize=16)

# Save modified figure
result.save("custom_chart.png")
```

## Troubleshooting

### Chart not displaying?
1. **Jupyter**: Should display inline automatically
2. **Terminal**: Check matplotlib backend
3. **Headless**: Use `result.save()` to save to file

### Want to suppress display?
```python
result = visualize(..., show_window=False, show_insights=False)
```

### Need the raw figure?
```python
result = visualize(...)
fig = result.figure  # Get matplotlib/plotly figure object
```

## Summary

`VisualizationResult` makes charts **just work**:
- ✅ Auto-display in your environment
- ✅ Easy saving with auto-timestamps  
- ✅ Access to figure, data, and insights
- ✅ Works everywhere (notebooks, terminal, scripts)
- ✅ Backward compatible with old code
