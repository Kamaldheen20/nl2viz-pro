"""
NL2Viz Pro - Chart Display Example
Shows how users now see charts automatically when using the library.
"""

from nl2viz_pro import NL2VizPro, visualize
import sys
sys.path.insert(0, 'd:/viz')

print("\n" + "=" * 80)
print("✨ NL2VIZ PRO - CHART DISPLAY IMPROVEMENTS ✨")
print("=" * 80)

# ============================================================================
# Method 1: Quick one-liner with automatic chart display
# ============================================================================
print("\n📍 METHOD 1: Quick One-Liner")
print("-" * 80)
print("Code: result = visualize('show sales by region', 'samples/sales_data.csv')")
print("\nWhat happens:")
print("  ✅ Chart is automatically created")
print("  ✅ Chart displays in separate window (matplotlib)")
print("  ✅ Chart displays inline in Jupyter notebooks")
print("  ✅ Insights are printed to console")
print("  ✅ Result object is returned for further use")

# ============================================================================
# Method 2: Initialize and visualize with pre-loaded data
# ============================================================================
print("\n📍 METHOD 2: Pre-loaded Data")
print("-" * 80)
print("Code:")
print("  viz = NL2VizPro()")
print("  viz.load_data('sales_data.csv')")
print("  result = viz.visualize('compare profit by product')")
print("\nWhat happens:")
print("  ✅ Data is loaded once")
print("  ✅ Multiple charts can be created from same data")
print("  ✅ Each chart auto-displays without extra code")

# ============================================================================
# Method 3: Access result features
# ============================================================================
print("\n📍 METHOD 3: Using Result Features")
print("-" * 80)
print("Code:")
print("  result = visualize('show sales by region', 'data.csv')")
print("  result.save()  # Auto-saves with timestamp")
print("  result.save('my_chart.png')  # Save with custom name")
print("  result.show()  # Show in separate window")
print("  data = result.data  # Access processed data")
print("  insights = result.insights  # Access insights")
print("\nWhat happens:")
print("  ✅ Save charts with one method call")
print("  ✅ Auto-timestamps prevent file overwrites")
print("  ✅ Easy access to underlying data and insights")

# ============================================================================
# Key Improvements
# ============================================================================
print("\n" + "=" * 80)
print("🎯 KEY IMPROVEMENTS FOR USERS")
print("=" * 80)

improvements = [
    ("Auto-Display", "Charts display automatically in your environment"),
    ("Jupyter Support", "Charts show inline in notebooks with _repr_html_()"),
    ("Easy Save", "result.save() with auto-timestamps"),
    ("Clear Feedback", "Rich repr showing what chart was created"),
    ("Data Access", "Easy access to figure, data, and insights"),
    ("Flexible Control", "show_window, show_insights, auto_save options"),
    ("Backward Compatible", "result.to_dict() for legacy code"),
]

for title, description in improvements:
    print(f"  ✅ {title:20} → {description}")

# ============================================================================
# Usage Comparison
# ============================================================================
print("\n" + "=" * 80)
print("📊 BEFORE vs AFTER")
print("=" * 80)

print("\n❌ BEFORE (User might not see chart):")
print("   result = viz.visualize('show sales')")
print("   # Chart only visible if show=True was set")
print("   # User might not realize a chart was created")

print("\n✅ AFTER (Chart is guaranteed to display):")
print("   result = viz.visualize('show sales')")
print("   # Chart automatically displays!")
print("   # Insights printed to console")
print("   # Result object ready to use")
print("   # Users see exactly what was created")

# ============================================================================
# Display Options
# ============================================================================
print("\n" + "=" * 80)
print("⚙️  DISPLAY CONTROL OPTIONS")
print("=" * 80)

options = [
    ("show_window=True", "Display chart in separate window (default)"),
    ("show_window=False", "Skip separate window display"),
    ("show_insights=True", "Print generated insights (default)"),
    ("show_insights=False", "Skip insight printing"),
    ("auto_save=True", "Auto-save with timestamp"),
    ("save='path.png'", "Save to specific file"),
]

for option, description in options:
    print(f"  • {option:25} → {description}")

print("\n" + "=" * 80)
print("🚀 READY TO USE!")
print("=" * 80)
print("\nJust call visualize() and your charts will display automatically!")
print("No extra configuration needed. It just works.")
print("=" * 80 + "\n")
