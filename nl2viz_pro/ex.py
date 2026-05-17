import sys
from pathlib import Path

# Add nl2viz_pro to path so it can be imported
sys.path.insert(0, str(Path(__file__).parent))

from .api import NL2VizPro

# Create visualizer
viz = NL2VizPro()
# Show available chart types
print("\n" + "="*80)
print("📊 AVAILABLE CHART TYPES")
print("="*80)
print("1. bar        - Bar chart (default)")
print("2. line       - Line chart")
print("3. scatter    - Scatter plot")
print("4. pie        - Pie chart")
print("5. histogram  - Histogram")
print("6. box        - Box plot")
print("="*80)

# Get user choice
choice = input("\n🎨 Enter chart type number or name (default: bar): ").strip().lower()

# Map choices to chart types
chart_map = {
    '1': 'bar', 'bar': 'bar',
    '2': 'line', 'line': 'line',
    '3': 'scatter', 'scatter': 'scatter',
    '4': 'pie', 'pie': 'pie',
    '5': 'histogram', 'histogram': 'histogram',
    '6': 'box', 'box': 'box',
}

chart_type = chart_map.get(choice, 'bar')
print(f"\n✅ Selected chart type: {chart_type}")

# Load and visualize with the selected chart type
# Modify the query to include the chart type
query = f"{chart_type} chart of sales by region"

# Opens in separate window with selected chart type
result = viz.visualize(query, "samples/sales_dataset.csv", library='matplotlib')

# Keep the window open until user closes it or presses ENTER
print("\n" + "="*80)
print("📌 Chart is displayed in the separate window above")
print("📌 Close the chart window or press ENTER here to exit...")
print("="*80)
input()  # Wait for user to close window or press ENTER