import sys
sys.path.insert(0, 'd:/viz')

print("Step 1: Basic imports...")
try:
    from nl2viz_pro.core.input_handler import InputHandler
    print("✅ InputHandler loaded")
except Exception as e:
    print(f"❌ Error: {e}")
    exit(1)

print("\nStep 2: Load sample data...")
try:
    df = InputHandler.load("d:/viz/samples/sales_data.csv")
    print(f"✅ Data loaded: shape {df.shape}")
    print(f"   Columns: {list(df.columns)}")
except Exception as e:
    print(f"❌ Error: {e}")
    exit(1)

print("\nStep 3: Schema analysis...")
try:
    from nl2viz_pro.core.schema_analyzer import SchemaAnalyzer
    schema = SchemaAnalyzer.analyze(df)
    print(f"✅ Schema analyzed: {len(schema)} columns")
except Exception as e:
    print(f"❌ Error: {e}")
    exit(1)

print("\n✅ ALL TESTS PASSED!")
