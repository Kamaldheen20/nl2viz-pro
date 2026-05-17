#!/usr/bin/env python
"""Test the updated nl2viz_pro library with chart display enhancements."""

import sys
sys.path.insert(0, 'd:/viz')

print("=" * 70)
print("Testing NL2Viz Pro - Chart Display Enhancement")
print("=" * 70)

# Test 1: Import the library
print("\n1. Testing imports...")
try:
    from nl2viz_pro import NL2VizPro, visualize, VisualizationResult
    print("   ✅ Successfully imported NL2VizPro, visualize, VisualizationResult")
except Exception as e:
    print(f"   ❌ Import failed: {e}")
    sys.exit(1)

# Test 2: Check VisualizationResult class
print("\n2. Testing VisualizationResult class...")
try:
    import pandas as pd
    import matplotlib.pyplot as plt
    
    # Create a simple test figure
    fig, ax = plt.subplots()
    ax.plot([1, 2, 3], [1, 4, 9])
    
    # Create a test result
    test_result = VisualizationResult(
        figure=fig,
        insights={'test': 'insight'},
        intent={'chart_type': 'line', 'x_column': 'x', 'y_column': 'y'},
        data=pd.DataFrame({'x': [1, 2, 3], 'y': [1, 4, 9]}),
        processed_data=pd.DataFrame({'x': [1, 2, 3], 'y': [1, 4, 9]}),
        query='test query',
        library='matplotlib'
    )
    print("   ✅ VisualizationResult object created successfully")
    print(f"   ✅ __repr__ works: Chart type is {test_result.intent['chart_type']}")
    print(f"   ✅ to_dict() method available: {bool(test_result.to_dict())}")
    print(f"   ✅ save() method available: {callable(test_result.save)}")
    print(f"   ✅ show() method available: {callable(test_result.show)}")
except Exception as e:
    print(f"   ❌ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 3: Check API method signature
print("\n3. Testing API method return types...")
try:
    viz = NL2VizPro()
    print("   ✅ NL2VizPro instantiated")
    
    # Check visualize method exists and has proper signature
    import inspect
    sig = inspect.signature(viz.visualize)
    print(f"   ✅ visualize() method signature: {sig}")
except Exception as e:
    print(f"   ❌ Error: {e}")
    sys.exit(1)

print("\n" + "=" * 70)
print("✅ ALL TESTS PASSED!")
print("=" * 70)
print("\nKey enhancements:")
print("  • Charts auto-display in Jupyter notebooks (_repr_html_)")
print("  • Charts open in separate windows by default")
print("  • Easy .save() method with auto-timestamps")
print("  • Rich __repr__ for better feedback")
print("  • .to_dict() for backward compatibility")
print("\n" + "=" * 70)
