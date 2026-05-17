# 🪟 Separate Window Visualization - Implementation

## Changes Made

The NL2Viz Pro library has been updated to display visualizations in **separate windows** while keeping insights and output in the terminal.

### 1. **Updated `core/visualizer.py`**

#### Backend Configuration
```python
import matplotlib
# Configure matplotlib to use GUI backend for separate window display
try:
    matplotlib.use('TkAgg')  # Primary: TkAgg (most cross-platform)
except:
    try:
        matplotlib.use('Qt5Agg')  # Fallback: Qt5Agg
    except:
        pass  # Use system default
```

**Benefits:**
- ✅ Ensures matplotlib opens in a native window
- ✅ Cross-platform compatible (Windows, Mac, Linux)
- ✅ Automatic fallback if preferred backend unavailable

#### Updated `show()` Method
```python
@staticmethod
def show(fig):
    """Display figure in a separate window (non-blocking)."""
    if hasattr(fig, 'show'):
        # Plotly: Opens in browser
        fig.show()
    else:
        # Matplotlib/Seaborn: Opens in separate window
        plt.show(block=False)
        # Allow window to render
        try:
            plt.pause(0.001)
        except:
            pass
```

**Key Features:**
- ✅ Non-blocking display (`block=False`)
- ✅ Window opens in background
- ✅ Terminal remains responsive
- ✅ Supports both Matplotlib and Plotly
- ✅ Safe error handling

#### Updated `save()` Method
```python
@staticmethod
def save(fig, file_path: str):
    """Save figure to file."""
    if hasattr(fig, 'write_html'):
        fig.write_html(file_path)
    else:
        fig.savefig(file_path, dpi=300, bbox_inches='tight')
        plt.close(fig)  # Properly close figure after saving
```

### 2. **Updated `api.py`**

Added informative message when opening visualization:
```python
# Show figure in separate window
if kwargs.get('show', True):
    print("\n🪟 Opening visualization in separate window...")
    Visualizer.show(fig)
```

This provides user feedback that the window is opening.

### 3. **New Test File: `test_separate_window.py`**

Created a test script to verify separate window functionality:
- Tests 3 different visualization types
- Shows output in terminal + window separately
- Demonstrates non-blocking behavior

## How It Works Now

### Terminal Output
```
✅ Loaded data: 100 rows, 6 columns
📍 Detected chart type: bar
📊 Columns: X=Region, Y=Sales

============================================================
📊 DATA INSIGHTS
============================================================
📈 SUMMARY
  Rows: 100
  Columns: 6
  Data Completeness: 100.0%
...
============================================================

🪟 Opening visualization in separate window...
```

### Separate Window
- Chart displays in native GUI window
- Window title shows chart type
- Non-blocking - terminal stays responsive
- Multiple charts can be opened at once

## Usage Examples

### Basic Usage (Automatic Separate Window)
```python
from nl2viz_pro import visualize

# Opens in separate window automatically
visualize("show sales by region", "data.csv")
```

### Advanced Usage
```python
from nl2viz_pro import NL2VizPro

viz = NL2VizPro()
viz.load_data("data.csv")

# Opens in separate window
result = viz.visualize(
    "show profit by category",
    library='matplotlib'  # or 'seaborn', 'plotly'
)
```

### Control Display
```python
# Don't display (just process)
result = viz.visualize("show data", show=False, save="chart.png")

# Display with insights
result = viz.visualize("show data", show=True, show_insights=True)

# Display without insights
result = viz.visualize("show data", show=True, show_insights=False)
```

## Backend Details

### Matplotlib Backends Used
- **TkAgg** (Primary) - Built-in to Python, most compatible
- **Qt5Agg** (Fallback) - Advanced, requires Qt5
- **System Default** (Last resort) - Whatever is available

### Behavior by Library

**Matplotlib/Seaborn:**
- Opens in native GUI window (TkAgg or Qt5Agg)
- Non-blocking (`block=False`)
- Multiple windows can be open
- Terminal remains responsive

**Plotly:**
- Opens in default web browser
- Interactive charts
- Same non-blocking behavior

## Testing

Run the test:
```bash
cd d:\viz\nl2viz_pro
python test_separate_window.py
```

This will:
1. ✅ Create sample data
2. ✅ Generate bar chart → separate window
3. ✅ Generate line chart → separate window
4. ✅ Generate scatter plot → browser
5. ✅ Print insights to terminal
6. ✅ Demonstrate non-blocking behavior

## Benefits

✅ **Separate Output** - Insights in terminal, charts in windows
✅ **Non-Blocking** - Terminal remains responsive
✅ **Cross-Platform** - Works on Windows, Mac, Linux
✅ **Multiple Charts** - Open multiple visualizations
✅ **Clean Interface** - No cluttered outputs
✅ **Professional Look** - Native GUI windows
✅ **Backwards Compatible** - All existing code works

## Known Behaviors

1. **Close Window** - Window can be closed anytime, terminal unaffected
2. **Multi-Chart** - Multiple visualizations can be open simultaneously
3. **Plotly** - Automatically opens in default browser (interactive)
4. **Backend** - GUI backend auto-selected based on system availability
5. **Performance** - Non-blocking display means instant terminal response

## Related Files Modified

- `core/visualizer.py` - Backend config + show/save methods
- `api.py` - Added status message for window opening
- `test_separate_window.py` - New test file (created)

---

**Visualizations now display in separate windows while maintaining clean terminal output for insights and status messages!** 🎨✨
