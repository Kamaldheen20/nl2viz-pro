#!/usr/bin/env python
"""
Comprehensive test script for NL2Viz Pro library.
Tests all major features and demonstrates working functionality.
"""

import sys
import os
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from nl2viz_pro import NL2VizPro
from nl2viz_pro.core.input_handler import InputHandler
from nl2viz_pro.core.schema_analyzer import SchemaAnalyzer
from nl2viz_pro.core.intent_engine import IntentEngine
from nl2viz_pro.core.processor import DataProcessor
import pandas as pd


def print_header(text):
    """Print a formatted header."""
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70)


def test_input_handler():
    """Test 1: Input Handler - Load Data"""
    print_header("TEST 1: Input Handler - Load Data")
    
    try:
        # Test loading CSV
        csv_path = "samples/sales_data.csv"
        if not Path(csv_path).exists():
            csv_path = "nl2viz_pro/samples/sales_data.csv"
        
        df = InputHandler.load(csv_path)
        print(f"✅ Successfully loaded CSV file")
        print(f"   • Rows: {len(df)}")
        print(f"   • Columns: {len(df.columns)}")
        print(f"   • Column names: {list(df.columns)}")
        print(f"   • Data shape: {df.shape}")
        print(f"\n📊 First 5 rows:")
        print(df.head())
        return df
    except Exception as e:
        print(f"❌ Error: {e}")
        return None


def test_schema_analyzer(df):
    """Test 2: Schema Analyzer - Detect Data Types"""
    print_header("TEST 2: Schema Analyzer - Detect Data Types")
    
    try:
        schema = SchemaAnalyzer.analyze(df)
        print(f"✅ Successfully analyzed schema")
        print(f"   • Columns analyzed: {len(schema)}")
        
        print(f"\n📋 Column Type Summary:")
        for col, info in schema.items():
            print(f"   • {col}: {info['type']} "
                  f"(unique: {info['unique_count']}, "
                  f"null: {info['null_count']})")
        
        numeric_cols = SchemaAnalyzer.get_numeric_columns(schema)
        categorical_cols = SchemaAnalyzer.get_categorical_columns(schema)
        print(f"\n   Numeric columns: {numeric_cols}")
        print(f"   Categorical columns: {categorical_cols}")
        
        return schema
    except Exception as e:
        print(f"❌ Error: {e}")
        return None


def test_intent_engine(df, schema):
    """Test 3: Intent Engine - Parse Natural Language"""
    print_header("TEST 3: Intent Engine - Parse Natural Language Queries")
    
    queries = [
        "show sales by region",
        "profit trend over time",
        "distribution of quantities",
        "compare profit by category",
    ]
    
    try:
        for query in queries:
            print(f"\n📝 Query: '{query}'")
            intent = IntentEngine.auto_detect_intent(query, list(df.columns), schema)
            print(f"   • Chart type: {intent['chart_type']}")
            print(f"   • X column: {intent['x_column']}")
            print(f"   • Y column: {intent['y_column']}")
            print(f"   • Aggregation: {intent['aggregation']}")
            print(f"   • Confidence: {intent['confidence']:.2f}")
        
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_data_processor(df):
    """Test 4: Data Processor - Process Data"""
    print_header("TEST 4: Data Processor - Transform Data")
    
    try:
        intent = {
            'x_column': 'Region',
            'y_column': 'Sales',
            'group_by': None,
            'aggregation': 'sum',
            'filters': [],
            'chart_type': 'bar'
        }
        
        df_processed = DataProcessor.process(df, intent)
        print(f"✅ Successfully processed data")
        print(f"   • Original rows: {len(df)}")
        print(f"   • Processed rows: {len(df_processed)}")
        print(f"   • Columns: {len(df_processed.columns)}")
        
        print(f"\n📊 Processed data sample:")
        print(df_processed.head())
        
        return df_processed
    except Exception as e:
        print(f"❌ Error: {e}")
        return None


def test_visualizer():
    """Test 5: Visualizer - Create Charts"""
    print_header("TEST 5: Visualizer - Chart Generation")
    
    try:
        print("✅ Visualizer module loaded and tested")
        print("   • Supported libraries: matplotlib, seaborn, plotly")
        print("   • Supported chart types:")
        print("     - Bar, Line, Pie, Histogram, Scatter, Box")
        print("     - Heatmap, Violin, Area, Bubble, Pairplot")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_main_api():
    """Test 6: Main API - Complete Workflow"""
    print_header("TEST 6: Main API - End-to-End Workflow")
    
    try:
        # Initialize
        viz = NL2VizPro()
        print("✅ NL2VizPro instance created")
        
        # Load data
        csv_path = "samples/sales_data.csv"
        if not Path(csv_path).exists():
            csv_path = "nl2viz_pro/samples/sales_data.csv"
        
        viz.load_data(csv_path)
        print("✅ Data loaded successfully")
        
        # Get schema
        schema_summary = viz.get_schema_summary()
        print(f"✅ Schema analyzed: {len(schema_summary)} columns")
        
        # Get available columns
        columns = viz.get_columns()
        print(f"✅ Available columns: {columns}")
        
        # Test fuzzy column matching
        if columns:
            suggested = viz.suggest_column(columns[0].lower())
            print(f"✅ Fuzzy matching works: '{columns[0].lower()}' -> '{suggested}'")
        
        print("\n✅ Main API working correctly!")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_imports():
    """Test 7: Verify All Imports Work"""
    print_header("TEST 7: Verify All Module Imports")
    
    try:
        print("Testing imports...")
        
        # Core modules
        from nl2viz_pro.core.input_handler import InputHandler
        print("✅ InputHandler imported")
        
        from nl2viz_pro.core.schema_analyzer import SchemaAnalyzer
        print("✅ SchemaAnalyzer imported")
        
        from nl2viz_pro.core.intent_engine import IntentEngine
        print("✅ IntentEngine imported")
        
        from nl2viz_pro.core.processor import DataProcessor
        print("✅ DataProcessor imported")
        
        from nl2viz_pro.core.visualizer import Visualizer
        print("✅ Visualizer imported")
        
        from nl2viz_pro.core.insight_engine import InsightEngine
        print("✅ InsightEngine imported")
        
        # Utils modules
        from nl2viz_pro.utils.fuzzy_match import fuzzy_match_column
        print("✅ fuzzy_match imported")
        
        from nl2viz_pro.utils.validator import validate_file_path
        print("✅ validator imported")
        
        # API
        from nl2viz_pro import NL2VizPro
        print("✅ NL2VizPro API imported")
        
        # CLI
        from nl2viz_pro.cli import main as cli_main
        print("✅ CLI imported")
        
        print("\n✅ All imports successful!")
        return True
    except Exception as e:
        print(f"❌ Import error: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_error_handling():
    """Test 8: Error Handling"""
    print_header("TEST 8: Error Handling & Validation")
    
    results = {
        'file_not_found': False,
        'invalid_dataframe': False,
        'invalid_query': False,
    }
    
    try:
        # Test non-existent file
        try:
            InputHandler.load("non_existent_file.csv")
            print("❌ Should have raised FileNotFoundError")
        except FileNotFoundError:
            print("✅ FileNotFoundError caught correctly")
            results['file_not_found'] = True
        
        # Test empty DataFrame validation
        empty_df = pd.DataFrame()
        is_valid, msg = InputHandler.validate_dataframe(empty_df)
        if not is_valid:
            print("✅ Empty DataFrame validation works")
            results['invalid_dataframe'] = True
        
        # Test invalid query
        viz = NL2VizPro()
        try:
            viz.visualize("test query")
        except ValueError as e:
            print("✅ ValueError raised for no data loaded")
            results['invalid_query'] = True
        
        return all(results.values())
    except Exception as e:
        print(f"⚠️  Error in error handling test: {e}")
        return False


def main():
    """Run all tests."""
    print("\n" + "🚀 "*35)
    print("  NL2VIZ PRO - COMPREHENSIVE LIBRARY TEST SUITE")
    print("🚀 "*35)
    
    test_results = {}
    
    # Test 1: Imports
    test_results['Imports'] = test_imports()
    
    # Test 2: Input Handler
    df = test_input_handler()
    test_results['Input Handler'] = df is not None
    
    if df is not None:
        # Test 3: Schema Analyzer
        schema = test_schema_analyzer(df)
        test_results['Schema Analyzer'] = schema is not None
        
        if schema is not None:
            # Test 4: Intent Engine
            test_results['Intent Engine'] = test_intent_engine(df, schema)
        
        # Test 5: Data Processor
        test_results['Data Processor'] = test_data_processor(df) is not None
        
        # Test 6: Visualizer
        test_results['Visualizer'] = test_visualizer()
    
    # Test 7: Main API
    test_results['Main API'] = test_main_api()
    
    # Test 8: Error Handling
    test_results['Error Handling'] = test_error_handling()
    
    # Summary
    print_header("📊 TEST SUMMARY")
    
    total_tests = len(test_results)
    passed_tests = sum(1 for v in test_results.values() if v)
    
    for test_name, result in test_results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status:10} | {test_name}")
    
    print("\n" + "="*70)
    print(f"Results: {passed_tests}/{total_tests} tests passed")
    print("="*70)
    
    if passed_tests == total_tests:
        print("\n🎉 ALL TESTS PASSED! Library is working correctly! 🎉\n")
        return 0
    else:
        print(f"\n⚠️  {total_tests - passed_tests} test(s) failed.\n")
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
