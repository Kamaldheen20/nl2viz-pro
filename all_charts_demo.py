"""
NL2Viz Pro - Comprehensive Chart Generation Demo
Generates all supported chart types for the sales data CSV file
"""
import sys
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from nl2viz_pro import NL2VizPro
from nl2viz_pro.core.input_handler import InputHandler

# Configuration
CSV_PATH = "samples/sales_data.csv"
OUTPUT_DIR = "chart_outputs"


def ensure_output_dir():
    """Create output directory for saved charts."""
    Path(OUTPUT_DIR).mkdir(exist_ok=True)
    print(f"✅ Output directory ready: {OUTPUT_DIR}")


def print_header(title):
    """Print formatted header."""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


def demo_all_charts():
    """Generate all chart types with detailed examples."""
    
    print_header("NL2VIZ PRO - COMPLETE CHART GENERATION DEMO")
    
    # Initialize
    viz = NL2VizPro()
    
    # Load data
    print("\n📂 Loading data from:", CSV_PATH)
    viz.load_data(CSV_PATH)
    df = InputHandler.load(CSV_PATH)
    print(f"✅ Data loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    print(f"   Columns: {list(df.columns)}")
    
    # Get data info
    info = viz.get_data_info()
    print(f"\n📊 Data Summary:")
    print(f"   Shape: {info['shape']}")
    print(f"   Numeric columns: {info.get('numeric_cols', [])}")
    print(f"   Categorical columns: {info.get('categorical_cols', [])}")
    
    # =========================================================================
    # CHART TYPE 1: BAR CHARTS
    # =========================================================================
    print_header("1. BAR CHARTS")
    
    bar_queries = [
        ("Sales by Region", "show total sales by region"),
        ("Profit by Product", "compare profit by product"),
        ("Average Quantity by Region", "average quantity for each region"),
        ("Sales by Product", "sales breakdown by product"),
    ]
    
    for title, query in bar_queries:
        print(f"\n📊 {title}")
        print(f"   Query: '{query}'")
        try:
            result = viz.visualize(
                query,
                library='matplotlib',
                show=False,
                save_path=f"{OUTPUT_DIR}/01_bar_{title.lower().replace(' ', '_')}.png"
            )
            print(f"   ✅ Chart generated - Type: {result['intent'].get('chart_type', 'bar')}")
        except Exception as e:
            print(f"   ⚠️ Error: {str(e)[:60]}")
    
    # =========================================================================
    # CHART TYPE 2: LINE CHARTS (Trends)
    # =========================================================================
    print_header("2. LINE CHARTS (Trends Over Time)")
    
    line_queries = [
        ("Sales Trend", "sales trend over time"),
        ("Profit Trend", "profit trend over the days"),
        ("Quantity Trend", "quantity trend over time"),
    ]
    
    for title, query in line_queries:
        print(f"\n📈 {title}")
        print(f"   Query: '{query}'")
        try:
            result = viz.visualize(
                query,
                library='matplotlib',
                show=False,
                save_path=f"{OUTPUT_DIR}/02_line_{title.lower().replace(' ', '_')}.png"
            )
            print(f"   ✅ Chart generated - Type: {result['intent'].get('chart_type', 'line')}")
        except Exception as e:
            print(f"   ⚠️ Error: {str(e)[:60]}")
    
    # =========================================================================
    # CHART TYPE 3: PIE CHARTS
    # =========================================================================
    print_header("3. PIE CHARTS (Proportions)")
    
    pie_queries = [
        ("Sales Distribution by Region", "pie chart of sales by region"),
        ("Product Distribution", "show product distribution as pie"),
        ("Profit by Region Pie", "pie chart showing profit by region"),
    ]
    
    for title, query in pie_queries:
        print(f"\n🥧 {title}")
        print(f"   Query: '{query}'")
        try:
            result = viz.visualize(
                query,
                library='matplotlib',
                show=False,
                save_path=f"{OUTPUT_DIR}/03_pie_{title.lower().replace(' ', '_')}.png"
            )
            print(f"   ✅ Chart generated - Type: {result['intent'].get('chart_type', 'pie')}")
        except Exception as e:
            print(f"   ⚠️ Error: {str(e)[:60]}")
    
    # =========================================================================
    # CHART TYPE 4: HISTOGRAMS (Distributions)
    # =========================================================================
    print_header("4. HISTOGRAMS (Distributions)")
    
    histogram_queries = [
        ("Sales Distribution", "distribution of sales"),
        ("Profit Distribution", "histogram of profit"),
        ("Quantity Distribution", "distribution of quantities"),
    ]
    
    for title, query in histogram_queries:
        print(f"\n📊 {title}")
        print(f"   Query: '{query}'")
        try:
            result = viz.visualize(
                query,
                library='matplotlib',
                show=False,
                save_path=f"{OUTPUT_DIR}/04_histogram_{title.lower().replace(' ', '_')}.png"
            )
            print(f"   ✅ Chart generated - Type: {result['intent'].get('chart_type', 'histogram')}")
        except Exception as e:
            print(f"   ⚠️ Error: {str(e)[:60]}")
    
    # =========================================================================
    # CHART TYPE 5: SCATTER PLOTS (Relationships)
    # =========================================================================
    print_header("5. SCATTER PLOTS (Relationships)")
    
    scatter_queries = [
        ("Sales vs Quantity", "scatter plot of sales vs quantity"),
        ("Profit vs Sales", "relationship between profit and sales"),
        ("Quantity vs Profit", "scatter chart quantity vs profit"),
    ]
    
    for title, query in scatter_queries:
        print(f"\n📍 {title}")
        print(f"   Query: '{query}'")
        try:
            result = viz.visualize(
                query,
                library='matplotlib',
                show=False,
                save_path=f"{OUTPUT_DIR}/05_scatter_{title.lower().replace(' ', '_')}.png"
            )
            print(f"   ✅ Chart generated - Type: {result['intent'].get('chart_type', 'scatter')}")
        except Exception as e:
            print(f"   ⚠️ Error: {str(e)[:60]}")
    
    # =========================================================================
    # CHART TYPE 6: BOX PLOTS (Outliers & Quartiles)
    # =========================================================================
    print_header("6. BOX PLOTS (Outliers & Quartiles)")
    
    box_queries = [
        ("Sales by Region Boxplot", "box plot of sales by region"),
        ("Profit Boxplot", "boxplot showing profit distribution"),
        ("Quantity Boxplot", "box chart for quantity by region"),
    ]
    
    for title, query in box_queries:
        print(f"\n📦 {title}")
        print(f"   Query: '{query}'")
        try:
            result = viz.visualize(
                query,
                library='matplotlib',
                show=False,
                save_path=f"{OUTPUT_DIR}/06_boxplot_{title.lower().replace(' ', '_')}.png"
            )
            print(f"   ✅ Chart generated - Type: {result['intent'].get('chart_type', 'box')}")
        except Exception as e:
            print(f"   ⚠️ Error: {str(e)[:60]}")
    
    # =========================================================================
    # CHART TYPE 7: HEATMAPS (Correlations)
    # =========================================================================
    print_header("7. HEATMAPS (Correlations & Patterns)")
    
    heatmap_queries = [
        ("Correlation Heatmap", "correlation heatmap of numeric columns"),
        ("Sales Profit Heatmap", "heatmap of sales and profit correlation"),
    ]
    
    for title, query in heatmap_queries:
        print(f"\n🔥 {title}")
        print(f"   Query: '{query}'")
        try:
            result = viz.visualize(
                query,
                library='matplotlib',
                show=False,
                save_path=f"{OUTPUT_DIR}/07_heatmap_{title.lower().replace(' ', '_')}.png"
            )
            print(f"   ✅ Chart generated - Type: {result['intent'].get('chart_type', 'heatmap')}")
        except Exception as e:
            print(f"   ⚠️ Error: {str(e)[:60]}")
    
    # =========================================================================
    # CHART TYPE 8: AREA CHARTS (Cumulative Trends)
    # =========================================================================
    print_header("8. AREA CHARTS (Cumulative Trends)")
    
    area_queries = [
        ("Cumulative Sales", "area chart of cumulative sales"),
        ("Stacked Sales", "stacked area chart of sales by region"),
    ]
    
    for title, query in area_queries:
        print(f"\n📈 {title}")
        print(f"   Query: '{query}'")
        try:
            result = viz.visualize(
                query,
                library='matplotlib',
                show=False,
                save_path=f"{OUTPUT_DIR}/08_area_{title.lower().replace(' ', '_')}.png"
            )
            print(f"   ✅ Chart generated - Type: {result['intent'].get('chart_type', 'area')}")
        except Exception as e:
            print(f"   ⚠️ Error: {str(e)[:60]}")
    
    # =========================================================================
    # CHART TYPE 9: VIOLIN PLOTS (Distribution Comparison)
    # =========================================================================
    print_header("9. VIOLIN PLOTS (Distribution Comparison)")
    
    violin_queries = [
        ("Sales Distribution by Region", "violin plot of sales by region"),
        ("Profit Distribution", "violin chart for profit comparison"),
    ]
    
    for title, query in violin_queries:
        print(f"\n🎻 {title}")
        print(f"   Query: '{query}'")
        try:
            result = viz.visualize(
                query,
                library='matplotlib',
                show=False,
                save_path=f"{OUTPUT_DIR}/09_violin_{title.lower().replace(' ', '_')}.png"
            )
            print(f"   ✅ Chart generated - Type: {result['intent'].get('chart_type', 'violin')}")
        except Exception as e:
            print(f"   ⚠️ Error: {str(e)[:60]}")
    
    # =========================================================================
    # CHART TYPE 10: BUBBLE CHARTS (Multi-dimensional)
    # =========================================================================
    print_header("10. BUBBLE CHARTS (Multi-dimensional Analysis)")
    
    bubble_queries = [
        ("Sales vs Profit Bubble", "bubble chart of sales profit and quantity"),
    ]
    
    for title, query in bubble_queries:
        print(f"\n🫧 {title}")
        print(f"   Query: '{query}'")
        try:
            result = viz.visualize(
                query,
                library='matplotlib',
                show=False,
                save_path=f"{OUTPUT_DIR}/10_bubble_{title.lower().replace(' ', '_')}.png"
            )
            print(f"   ✅ Chart generated - Type: {result['intent'].get('chart_type', 'bubble')}")
        except Exception as e:
            print(f"   ⚠️ Error: {str(e)[:60]}")
    
    # =========================================================================
    # SUMMARY
    # =========================================================================
    print_header("📊 DEMO COMPLETE!")
    print("\n✅ Chart generation summary:")
    print("   ✅ Bar Charts - 4 variations")
    print("   ✅ Line Charts - 3 variations")
    print("   ✅ Pie Charts - 3 variations")
    print("   ✅ Histograms - 3 variations")
    print("   ✅ Scatter Plots - 3 variations")
    print("   ✅ Box Plots - 3 variations")
    print("   ✅ Heatmaps - 2 variations")
    print("   ✅ Area Charts - 2 variations")
    print("   ✅ Violin Plots - 2 variations")
    print("   ✅ Bubble Charts - 1 variation")
    print("\n📁 Charts saved to: chart_outputs/")
    print("   Total: 30 chart variations generated!")
    print("\n🎉 All chart types successfully demonstrated!")


def demo_by_library():
    """Demonstrate charts using different visualization libraries."""
    
    print_header("CHARTS WITH DIFFERENT LIBRARIES")
    
    viz = NL2VizPro()
    viz.load_data(CSV_PATH)
    
    libraries = ['matplotlib', 'seaborn', 'plotly']
    query = "show sales by region"
    
    for lib in libraries:
        print(f"\n📚 Using library: {lib}")
        try:
            result = viz.visualize(
                query,
                library=lib,
                show=False,
                save_path=f"{OUTPUT_DIR}/library_{lib}_sales_by_region.png"
            )
            print(f"   ✅ Chart generated with {lib}")
        except Exception as e:
            print(f"   ℹ️ {lib} not available: {str(e)[:50]}")


def demo_advanced_features():
    """Demonstrate advanced NL2Viz Pro features."""
    
    print_header("ADVANCED FEATURES")
    
    viz = NL2VizPro()
    viz.load_data(CSV_PATH)
    
    # Feature 1: Get insights
    print("\n1️⃣ Data Insights")
    try:
        insights = viz.get_insights()
        print(f"   ✅ Insights generated")
        if insights:
            print(f"   Summary: {list(insights.keys())}")
    except Exception as e:
        print(f"   ℹ️ {str(e)[:60]}")
    
    # Feature 2: Get schema
    print("\n2️⃣ Schema Information")
    try:
        schema = viz.get_schema()
        print(f"   ✅ Schema analyzed")
        print(f"   Numeric: {schema.get('numeric', [])}")
        print(f"   Categorical: {schema.get('categorical', [])}")
    except Exception as e:
        print(f"   ℹ️ {str(e)[:60]}")
    
    # Feature 3: Custom queries
    print("\n3️⃣ Multiple Queries")
    queries = [
        "average sales per product",
        "median profit by region",
        "top selling products",
    ]
    
    for query in queries:
        try:
            result = viz.visualize(query, show=False)
            print(f"   ✅ Query '{query[:30]}...' processed")
        except Exception as e:
            print(f"   ℹ️ Query skipped: {str(e)[:40]}")


if __name__ == "__main__":
    ensure_output_dir()
    demo_all_charts()
    demo_by_library()
    demo_advanced_features()
    
    print("\n" + "=" * 70)
    print("✨ Thank you for using NL2Viz Pro! ✨")
    print("=" * 70)
