# Quick Reference - NL2Viz Pro Chart Display

## TL;DR - Just Use It!
```python
from nl2viz_pro import visualize

result = visualize("show sales by region", "sales_data.csv")
# ✅ Chart displays automatically!
```

## One-Liner Examples

### Display chart
```python
visualize("show sales by region", "data.csv")
```

### Display and save
```python
result = visualize("show sales by region", "data.csv")
result.save()
```

### Jupyter notebook
```python
result = visualize("correlation matrix", data)
# Chart displays inline automatically
```

## Result Object Methods

| Method | Purpose | Example |
|--------|---------|---------|
| `.save()` | Save with auto-timestamp | `result.save()` |
| `.save(path)` | Save to specific file | `result.save("chart.png")` |
| `.show()` | Show in separate window | `result.show()` |
| `.figure` | Get matplotlib figure | `fig = result.figure` |
| `.data` | Get processed data | `df = result.data` |
| `.insights` | Get insights | `text = result.insights` |
| `.intent` | Get chart metadata | `chart_type = result.intent['chart_type']` |
| `.to_dict()` | Get legacy dict format | `d = result.to_dict()` |

## Display Options

```python
# Don't show in separate window
visualize(..., show_window=False)

# Don't print insights
visualize(..., show_insights=False)

# Auto-save all charts
visualize(..., auto_save=True)

# Save to specific location
visualize(..., save="reports/chart.png")
```

## Common Workflows

### 1. Quick Visualization
```python
visualize("show sales by region", "data.csv")
# Chart displays immediately!
```

### 2. Visualization + Save
```python
result = visualize("show sales by region", "data.csv")
result.save()  # Saves to chart_outputs/bar_20260517_142530.png
```

### 3. Pre-load Data
```python
viz = NL2VizPro()
viz.load_data("data.csv")

viz.visualize("sales by region")
viz.visualize("profit by product")
viz.visualize("trends over time")
```

### 4. Batch Processing
```python
viz = NL2VizPro()
viz.load_data("data.csv")

for query in ["show sales", "show profit", "show trends"]:
    result = viz.visualize(query)
    result.save()  # Auto-timestamps prevent overwrites
```

### 5. Jupyter Exploration
```python
# Cell 1
result = visualize("show sales by region", data)

# Cell 2
result = visualize("profit by product", data)

# Cell 3
result = visualize("sales trend", data)
# All charts display inline automatically!
```

## What Gets Saved

Default save location: `chart_outputs/`

Filename format: `{chart_type}_{YYYYMMDD_HHMMSS}.png`

Examples:
- `bar_20260517_142530.png`
- `line_20260517_142600.png`
- `pie_20260517_142630.png`

## Accessing Data After Visualization

```python
result = visualize("show sales by region", "data.csv")

# Get the figure object
fig = result.figure

# Get processed data used for chart
df = result.data

# Get generated insights
insights = result.insights

# Get chart metadata
chart_type = result.intent['chart_type']
x_axis = result.intent['x_column']
y_axis = result.intent['y_column']

# Get full intent details
print(result.intent)
```

## Environments

### Jupyter Notebooks 📓
```python
result = visualize("show sales", "data.csv")
# Chart displays inline automatically!
```

### Interactive Python 💻
```python
python
>>> from nl2viz_pro import visualize
>>> result = visualize("show sales", "data.csv")
# Chart opens in separate window
```

### Scripts 🖥️
```python
# script.py
from nl2viz_pro import visualize

result = visualize("show sales", "data.csv")
result.save()  # Saves to file
```

## Display Control

### Show everything (default)
```python
result = visualize(..., show_window=True, show_insights=True)
```

### Minimal output
```python
result = visualize(..., show_window=False, show_insights=False)
```

### Auto-save all
```python
result = visualize(..., auto_save=True)
```

## Backward Compatibility

Old code still works:
```python
result = visualize(...)
d = result.to_dict()  # Get dict format
fig = d['figure']
insights = d['insights']
data = d['data']
```

## Troubleshooting

### Chart not showing?
1. **Jupyter**: Should display inline ✅
2. **Terminal**: Should open window ✅
3. **Headless**: Use `result.save()` to save to disk

### Want to suppress display?
```python
result = visualize(..., show_window=False, show_insights=False)
```

### Need the figure object?
```python
result = visualize(...)
fig = result.figure  # Get it here
```

## What You Get

```
✅ Chart automatically displayed
✅ Insights printed to console
✅ Result object returned
✅ Easy .save() method
✅ Full data access
✅ Works in all environments
```

## Key Takeaway

**Just call `visualize()` and your chart appears!** ✨

No extra configuration needed. It just works in notebooks, terminals, and scripts.
