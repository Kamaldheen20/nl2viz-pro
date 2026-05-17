#!/usr/bin/env python
"""Quick test to check imports."""
import sys
sys.path.insert(0, 'd:/viz')

print("Testing imports...")
try:
    print("1. Importing NL2VizPro...")
    from nl2viz_pro import NL2VizPro
    print("   ✅ NL2VizPro imported successfully")
except Exception as e:
    print(f"   ❌ Error: {e}")
    import traceback
    traceback.print_exc()

try:
    print("2. Importing InputHandler...")
    from nl2viz_pro.core.input_handler import InputHandler
    print("   ✅ InputHandler imported successfully")
except Exception as e:
    print(f"   ❌ Error: {e}")

try:
    print("3. Loading sample data...")
    csv_path = "d:/viz/samples/sales_data.csv"
    df = InputHandler.load(csv_path)
    print(f"   ✅ Data loaded: {df.shape}")
    print(f"   Columns: {list(df.columns)}")
except Exception as e:
    print(f"   ❌ Error: {e}")
    import traceback
    traceback.print_exc()

print("\n✅ Basic test complete!")
