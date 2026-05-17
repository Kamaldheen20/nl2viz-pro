"""
Command-line interface for NL2Viz Pro.

Usage:
    nl2viz "show sales by region" data.csv
    nl2viz "correlation heatmap" data.xlsx --library plotly --save output.html
    nl2viz "compare profit by category" data.json --no-show
"""
import argparse
import sys
from pathlib import Path
from .api import NL2VizPro
def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='NL2Viz Pro - Natural Language to Visualization Engine',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  nl2viz "show sales by region" data.csv
  nl2viz "correlation heatmap" data.xlsx --library plotly
  nl2viz "analyze profit" data.json --library seaborn --save chart.png
        '''
    )
    
    parser.add_argument('query', help='Natural language query for visualization')
    parser.add_argument('data_path', help='Path to data file (CSV, Excel, JSON, SQLite)')
    parser.add_argument('--library', choices=['matplotlib', 'seaborn', 'plotly'], 
                       default='matplotlib', help='Visualization library')
    parser.add_argument('--save', help='Save chart to file')
    parser.add_argument('--no-show', action='store_true', help='Do not display chart')
    parser.add_argument('--no-insights', action='store_true', help='Do not show insights')
    parser.add_argument('--verbose', action='store_true', help='Verbose output')
    
    args = parser.parse_args()
    
    # Validate input
    data_path = Path(args.data_path)
    if not data_path.exists():
        print(f"❌ Error: File not found: {args.data_path}", file=sys.stderr)
        sys.exit(1)
    
    try:
        # Create visualizer
        viz = NL2VizPro()
        
        if args.verbose:
            print(f"📂 Loading data from: {args.data_path}")
            print(f"📝 Query: {args.query}")
            print(f"🎨 Library: {args.library}")
        
        # Generate visualization
        result = viz.visualize(
            args.query,
            data_source=str(data_path),
            library=args.library,
            show=not args.no_show,
            show_insights=not args.no_insights,
            save=args.save
        )
        
        if args.verbose or args.save:
            if args.save:
                print(f"✅ Chart saved to: {args.save}")
            print("✅ Visualization complete!")
        
        return 0
    
    except Exception as e:
        print(f"❌ Error: {str(e)}", file=sys.stderr)
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())
