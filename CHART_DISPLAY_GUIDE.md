# 🎨 Chart Display Guide - NL2Viz Pro

## Overview
When users call `visualize()`, charts are **automatically displayed** and ready to use. No extra steps needed!

## Basic Usage

### 1️⃣ Simple Visualization (Charts Auto-Display!)
```python
from nl2viz_pro import NL2VizPro

viz = NL2VizPro()
result = viz.visualize("show sales by region", "sales_data.csv")

# ✅ Chart is automatically displayed!
# ✅ Insights are printed to console
```

### 2️⃣ Quick Function
```python
from nl2viz_pro import visualize

result = visualize("show sales by region", "sales_data.csv")
# 🎯 Same as above - chart auto-displays!
```

### 3️⃣ Load Data First
```python
from nl2viz_pro import NL2VizPro

viz = NL2VizPro()
viz.load_data("sales_data.csv")

result = viz.visualize("compare profit by product")
# ✅ Works with pre-loaded data too!
```

## What You Get

When you call `visualize()`, you get a `VisualizationResult` object with:

```python
result = viz.visualize("show sales by region", "data.csv")

# 📊 Access the figure
fig = result.figure

# 📈 Access generated insights
insights = result.insights

# 📋 Access the processed data
data = result.data

# 💾 Save the chart
result.save()  # Auto-saves with timestamp
result.save("my_chart.png")  # Save with custom name

# 🎯 Show in separate window
result.show()

# 📄 Get chart metadata
print(result.intent)  # Chart type, columns, etc.
print(result)  # Summary of what was created
```

## Display Options

### Control Chart Display
```python
# Show chart in separate window (default: True)
result = viz.visualize("...", show_window=True)

# Show insights (default: True)
result = viz.visualize("...", show_insights=True)

# Auto-save the chart
result = viz.visualize("...", auto_save=True)

# Custom save location
result = viz.visualize("...", save="charts/my_chart.png")
```

## Environment Support

### 📓 Jupyter Notebooks
Charts automatically display inline in notebooks using `_repr_html_()` method.

### 💻 Interactive Python / IPython
Charts open in a separate window using matplotlib backend.

### 🖥️ Command Line / Scripts
Use `result.save()` to save charts to disk.

## Examples

### Example 1: Interactive Exploration
```python
from nl2viz_pro import NL2VizPro

viz = NL2VizPro()
viz.load_data("sales_data.csv")

# Each visualization displays automatically
viz.visualize("total sales by region")
viz.visualize("profit trend over time")
viz.visualize("product distribution pie chart")
```

### Example 2: Jupyter Notebook
```python
from nl2viz_pro import visualize

# Inline display in notebook
result = visualize("correlation matrix", "data.csv")

# Save for later
result.save("correlation_analysis.png")
```

### Example 3: Batch Processing
```python
from nl2viz_pro import NL2VizPro

viz = NL2VizPro()
viz.load_data("data.csv")

queries = [
    "show sales by region",
    "profit by product",
    "sales trend over time"
]

for query in queries:
    result = viz.visualize(query, auto_save=True)
    # Charts are saved automatically
    # and displayed in separate windows
```

## Return Value Features

The `VisualizationResult` object is smart:

- **Auto-Display**: Shows chart immediately in your environment
- **Backward Compatible**: Use `result.to_dict()` for legacy code
- **Rich Repr**: Shows summary when printed with `print(result)`
- **Save Easy**: One line to save with `result.save()`
- **Data Access**: Full access to processed data and insights

## Troubleshooting

### Chart not appearing?
1. **Jupyter**: Charts should display inline automatically
2. **Script**: Check that matplotlib backend is set (usually automatic)
3. **Save instead**: Use `result.save()` to save to file

### Want to suppress display?
```python
# Don't show insights
result = viz.visualize("...", show_insights=False)

# Don't open in separate window
result = viz.visualize("...", show_window=False)
```

## Summary

✅ **Charts auto-display** - No manual show() calls needed
✅ **Works everywhere** - Jupyter, scripts, interactive Python
✅ **Easy access** - Save, show, and access data with one object
✅ **Flexible** - Customize display behavior as needed
