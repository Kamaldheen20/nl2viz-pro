"""
Example usage of NL2Viz Pro.
"""
import sys
from pathlib import Path
import pandas as pd
import numpy as np

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from .api import NL2VizPro, visualize
from .core.input_handler import InputHandler


def example_1_basic_usage():
    """Example 1: Basic usage with CSV file."""
    print("\n" + "=" * 60)
    print("EXAMPLE 1: Basic Usage")
    print("=" * 60)
    
    # Create sample data
    df = create_sample_sales_data()
    df.to_csv('samples/sales_data.csv', index=False)
    
    # Use convenience function
    result = visualize(
        "show total sales by region",
        'samples/sales_data.csv',
        library='matplotlib',
        show=False
    )
    
    print("\n✅ Example 1 complete!")


def example_2_load_and_query():
    """Example 2: Load data once, run multiple queries."""
    print("\n" + "=" * 60)
    print("EXAMPLE 2: Load Once, Query Multiple Times")
    print("=" * 60)
    
    viz = NL2VizPro()
    
    # Load data
    df = create_sample_sales_data()
    df.to_csv('samples/sales_data.csv', index=False)
    viz.load_data('samples/sales_data.csv')
    
    # Get data info
    print("\n📊 Data Information:")
    info = viz.get_data_info()
    print(f"  Shape: {info['shape']}")
    print(f"  Columns: {info['columns']}")
    
    # Multiple queries
    queries = [
        "show total sales by region",
        "trend of profit over time",
        "distribution of quantity",
    ]
    
    for i, query in enumerate(queries, 1):
        print(f"\n📝 Query {i}: {query}")
        try:
            result = viz.visualize(query, show=False, show_insights=False)
            print(f"  ✅ Chart type: {result['intent']['chart_type']}")
        except Exception as e:
            print(f"  ⚠️ Error: {e}")


def example_3_dataframe_input():
    """Example 3: Use pandas DataFrame directly."""
    print("\n" + "=" * 60)
    print("EXAMPLE 3: Pandas DataFrame Input")
    print("=" * 60)
    
    # Create DataFrame
    df = create_sample_sales_data()
    
    viz = NL2VizPro()
    result = viz.visualize(
        "compare profit by product",
        data_source=df,
        library='matplotlib',
        show=False
    )
    
    print("✅ Example 3 complete!")


def example_4_different_libraries():
    """Example 4: Using different visualization libraries."""
    print("\n" + "=" * 60)
    print("EXAMPLE 4: Different Visualization Libraries")
    print("=" * 60)
    
    df = create_sample_sales_data()
    df.to_csv('samples/sales_data.csv', index=False)
    
    libraries = ['matplotlib', 'seaborn', 'plotly']
    
    for lib in libraries:
        print(f"\n📚 Using {lib}...")
        try:
            result = visualize(
                "show sales distribution",
                'samples/sales_data.csv',
                library=lib,
                show=False
            )
            print(f"  ✅ Successfully created {lib} chart")
        except Exception as e:
            print(f"  ⚠️ Error: {e}")


def example_5_advanced_queries():
    """Example 5: Advanced natural language queries."""
    print("\n" + "=" * 60)
    print("EXAMPLE 5: Advanced Queries")
    print("=" * 60)
    
    df = create_sample_sales_data()
    df.to_csv('samples/sales_data.csv', index=False)
    
    viz = NL2VizPro()
    viz.load_data('samples/sales_data.csv')
    
    # Advanced queries
    advanced_queries = [
        "show total revenue by region",
        "analyze profit trend",
        "distribution of sales quantity",
        "compare sales across categories",
    ]
    
    for query in advanced_queries:
        print(f"\n📝 Query: {query}")
        try:
            result = viz.visualize(query, show=False, show_insights=True)
            print("  ✅ Success")
        except Exception as e:
            print(f"  ⚠️ Error: {e}")


def example_6_schema_inspection():
    """Example 6: Inspect data schema."""
    print("\n" + "=" * 60)
    print("EXAMPLE 6: Schema Inspection")
    print("=" * 60)
    
    df = create_sample_sales_data()
    viz = NL2VizPro()
    viz.load_data(df)
    
    print("\n📋 Available Columns:")
    for col in viz.get_columns():
        print(f"  - {col}")
    
    print("\n📊 Schema Summary:")
    summary = viz.get_schema_summary()
    for key, value in summary.items():
        print(f"  {key}: {value}")
    
    print("\n💡 Quick Stats:")
    viz.quick_stats()


def example_7_with_json_data():
    """Example 7: Using JSON data."""
    print("\n" + "=" * 60)
    print("EXAMPLE 7: JSON Data")
    print("=" * 60)
    
    # Create sample JSON
    import json
    data = create_sample_sales_data().to_dict(orient='records')
    
    with open('samples/sales_data.json', 'w') as f:
        json.dump(data, f)
    
    result = visualize(
        "show sales by region",
        'samples/sales_data.json',
        show=False
    )
    
    print("✅ Example 7 complete!")


def create_sample_sales_data() -> pd.DataFrame:
    """Create sample sales dataset."""
    np.random.seed(42)
    
    regions = ['North', 'South', 'East', 'West']
    products = ['Product A', 'Product B', 'Product C', 'Product D']
    
    n_records = 200
    
    data = {
        'Date': pd.date_range('2023-01-01', periods=n_records, freq='D'),
        'Region': np.random.choice(regions, n_records),
        'Product': np.random.choice(products, n_records),
        'Sales': np.random.randint(1000, 10000, n_records),
        'Quantity': np.random.randint(10, 100, n_records),
        'Profit': np.random.randint(100, 2000, n_records),
    }
    
    return pd.DataFrame(data)


def create_sample_directory():
    """Ensure samples directory exists."""
    Path('samples').mkdir(exist_ok=True)


def main():
    """Run all examples."""
    create_sample_directory()
    
    print("\n" + "🎨" * 30)
    print("NL2VIZ PRO - EXAMPLE USAGE")
    print("🎨" * 30)
    
    examples = [
        example_1_basic_usage,
        example_2_load_and_query,
        example_3_dataframe_input,
        example_4_different_libraries,
        example_5_advanced_queries,
        example_6_schema_inspection,
        example_7_with_json_data,
    ]
    
    for example_func in examples:
        try:
            example_func()
        except Exception as e:
            print(f"\n❌ Example failed: {e}")
            import traceback
            traceback.print_exc()
    
    print("\n" + "=" * 60)
    print("✅ All examples complete!")
    print("=" * 60)


if __name__ == '__main__':
    main()
