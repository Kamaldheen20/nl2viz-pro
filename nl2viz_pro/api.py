"""
Main API for NL2Viz Pro - Natural Language to Visualization Engine.
"""
import sys
from pathlib import Path
from datetime import datetime
import os

import pandas as pd
from typing import Dict, Optional, Any, Union, Tuple
from .core.input_handler import InputHandler
from .core.schema_analyzer import SchemaAnalyzer
from .core.intent_engine import IntentEngine
from .core.processor import DataProcessor
from .core.visualizer import Visualizer
from .core.insight_engine import InsightEngine
from .utils.fuzzy_match import fuzzy_match_column


class VisualizationResult:
    """
    Enhanced result object that displays charts automatically.
    Supports Jupyter notebooks, interactive terminals, and file export.
    """
    
    def __init__(self, figure: Any, insights: Dict, intent: Dict, data: pd.DataFrame, 
                 processed_data: pd.DataFrame, query: str, library: str = 'matplotlib'):
        self.figure = figure
        self.insights = insights
        self.intent = intent
        self.data = data
        self.processed_data = processed_data
        self.query = query
        self.library = library
        self._display_chart()
    
    def _display_chart(self):
        """Auto-display chart in Jupyter or other environments."""
        try:
            # Try to display in Jupyter/IPython
            from IPython.display import display
            display(self.figure)
        except (ImportError, NameError):
            # Not in Jupyter, will be displayed by matplotlib
            pass
    
    def _repr_html_(self) -> str:
        """Support for Jupyter notebook display."""
        try:
            if self.library == 'plotly':
                return self.figure.to_html()
            else:
                # For matplotlib, save as temp image and display
                import io
                import base64
                buf = io.BytesIO()
                self.figure.savefig(buf, format='png', bbox_inches='tight', dpi=100)
                buf.seek(0)
                img_base64 = base64.b64encode(buf.read()).decode()
                return f'<img src="data:image/png;base64,{img_base64}" style="max-width: 100%; height: auto;"/>'
        except Exception as e:
            return f"<p>Chart display not available: {e}</p>"
    
    def __repr__(self) -> str:
        """String representation of the result."""
        return (f"\n{'='*70}\n"
                f"✅ CHART CREATED: {self.intent.get('chart_type', 'visualization').upper()}\n"
                f"{'='*70}\n"
                f"Query: {self.query}\n"
                f"Chart Type: {self.intent.get('chart_type', 'unknown')}\n"
                f"Axes: X={self.intent.get('x_column')}, Y={self.intent.get('y_column')}\n"
                f"Data Points: {len(self.data)} rows\n"
                f"{'='*70}\n"
                f"Use .save() to export the chart to a file.\n"
                f"Access .figure, .insights, .data for detailed data.\n"
                f"{'='*70}\n")
    
    def save(self, filepath: Optional[str] = None) -> str:
        """
        Save the chart to a file.
        
        Args:
            filepath: Path to save. If None, auto-generates with timestamp.
        
        Returns:
            Path to saved file
        """
        if filepath is None:
            os.makedirs('chart_outputs', exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            chart_type = self.intent.get('chart_type', 'chart').lower()
            filepath = f"chart_outputs/{chart_type}_{timestamp}.png"
        
        try:
            Visualizer.save(self.figure, filepath)
            print(f"💾 Chart saved to: {filepath}")
            return filepath
        except Exception as e:
            print(f"⚠️  Error saving chart: {e}")
            return None
    
    def show(self):
        """Display the chart in a separate window."""
        print("[INFO] Opening visualization in separate window...")
        Visualizer.show(self.figure)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary format (for backward compatibility)."""
        return {
            'figure': self.figure,
            'insights': self.insights,
            'intent': self.intent,
            'data': self.data,
            'processed_data': self.processed_data,
        }


class NL2VizPro:
    """
    Main API for Natural Language to Visualization.
    
    Usage:
        viz = NL2VizPro()
        viz.visualize("show sales by region", "data.csv")
        
        # Or load data first
        viz.load_data("data.csv")
        viz.visualize("compare profit by category")
    """
    
    def __init__(self):
        self.df = None
        self.schema = None
        self.last_figure = None
    
    def load_data(self, data_source: Union[str, Path, pd.DataFrame]) -> 'NL2VizPro':
        """
        Load data from various sources.
        
        Args:
            data_source: File path (CSV, Excel, JSON, SQLite) or DataFrame
        
        Returns:
            self for method chaining
        """
        self.df = InputHandler.load(data_source)
        self.schema = SchemaAnalyzer.analyze(self.df)
        print("[INFO] Loaded data: {} rows, {} columns".format(len(self.df), len(self.df.columns)))
        return self
    
    def visualize(self, query: str, data_source: Optional[Union[str, Path, pd.DataFrame]] = None,
                  library: str = 'matplotlib', **kwargs) -> VisualizationResult:
        """
        Main entry point: Convert natural language query to visualization.
        
        Automatically displays the chart and returns a result object with access to 
        figure, insights, and data.
        
        Args:
            query: Natural language query (e.g., "show sales by region")
            data_source: Optional data source (CSV, Excel, JSON, DataFrame, etc.)
            library: Visualization library ('matplotlib', 'seaborn', 'plotly')
            **kwargs: Additional options:
                - show_insights (bool): Print insights (default: True)
                - show_window (bool): Show in separate window (default: True)
                - auto_save (bool): Auto-save chart with timestamp (default: True)
        
        Returns:
            VisualizationResult: Object with figure, insights, data, and save() method
        """
        # Load data if provided
        if data_source is not None:
            self.load_data(data_source)
        
        if self.df is None:
            raise ValueError("No data loaded. Provide data_source or call load_data() first.")
        
        # Parse intent
        intent = IntentEngine.auto_detect_intent(query, list(self.df.columns), self.schema)
        print("[CHART] Detected chart type: {}".format(intent['chart_type']))
        print("[AXES] Columns: X={}, Y={}".format(intent['x_column'], intent['y_column']))
        
        # Process data
        df_processed = DataProcessor.process(self.df, intent)
        df_viz = DataProcessor.prepare_for_visualization(
            df_processed,
            intent['x_column'],
            intent['y_column'],
            intent['group_by']
        )
        
        if len(df_viz) == 0:
            raise ValueError("No data left after processing. Check filters and columns.")
        
        # Create visualization
        fig = Visualizer.create(
            df_viz,
            intent['chart_type'],
            intent['x_column'],
            intent['y_column'],
            intent['group_by'],
            title=query,
            library=library
        )
        self.last_figure = fig
        
        # Generate insights
        insights = InsightEngine.generate_insights(self.df, self.schema, intent)
        
        # Print insights
        if kwargs.get('show_insights', True):
            print(InsightEngine.format_insights(insights))
        
        # Show in separate window if requested
        if kwargs.get('show_window', True):
            try:
                print("\n[INFO] Opening visualization in separate window...")
                Visualizer.show(fig)
            except:
                pass  # Continue even if window display fails
        
        # Create result object
        result = VisualizationResult(
            figure=fig,
            insights=insights,
            intent=intent,
            data=df_viz,
            processed_data=df_processed,
            query=query,
            library=library
        )
        
        # Auto-save if requested
        if kwargs.get('auto_save', False):
            result.save()
        elif kwargs.get('save'):
            result.save(kwargs['save'])
        
        return result
    
    def get_schema_summary(self) -> Dict:
        """Get summary of data schema."""
        if self.schema is None:
            raise ValueError("No data loaded.")
        return SchemaAnalyzer.get_column_summary(self.schema)
    
    def get_columns(self) -> list:
        """Get list of available columns."""
        if self.df is None:
            raise ValueError("No data loaded.")
        return list(self.df.columns)
    
    def suggest_column(self, query_col: str) -> Optional[str]:
        """Suggest matching column for a query column."""
        if self.df is None:
            raise ValueError("No data loaded.")
        return fuzzy_match_column(query_col, self.get_columns())
    
    def get_data_info(self) -> Dict[str, Any]:
        """Get detailed information about loaded data."""
        if self.df is None:
            raise ValueError("No data loaded.")
        
        return {
            'shape': self.df.shape,
            'columns': list(self.df.columns),
            'dtypes': self.df.dtypes.to_dict(),
            'missing_values': self.df.isnull().sum().to_dict(),
            'missing_percentage': (self.df.isnull().sum() / len(self.df) * 100).to_dict(),
            'schema_summary': SchemaAnalyzer.get_column_summary(self.schema) if self.schema else None,
        }
    
    def set_style(self, style: str, palette: str = 'husl', figure_size: Tuple = (12, 6)):
        """Set visualization style settings."""
        Visualizer.STYLE_PARAMS['style'] = style
        Visualizer.STYLE_PARAMS['palette'] = palette
        Visualizer.STYLE_PARAMS['figure_size'] = figure_size
    
    def quick_stats(self) -> None:
        """Print quick statistics about the data."""
        if self.df is None:
            raise ValueError("No data loaded.")
        
        print("\n" + "=" * 60)
        print("📊 QUICK STATISTICS")
        print("=" * 60)
        print(f"Rows: {len(self.df)}")
        print(f"Columns: {len(self.df.columns)}")
        print(f"\nColumn Names: {', '.join(self.df.columns[:10])}")
        if len(self.df.columns) > 10:
            print(f"... and {len(self.df.columns) - 10} more")
        
        print(f"\nData Summary:")
        print(self.df.describe())
        print("\n" + "=" * 60)


# Convenience function
def visualize(query: str, data_source: Union[str, Path, pd.DataFrame] = None,
              library: str = 'matplotlib', **kwargs) -> VisualizationResult:
    """
    Convenience function to quickly visualize data.
    
    Automatically displays the chart in your environment.
    
    Usage:
        result = visualize("show sales by region", "data.xlsx")
        result = visualize("correlation matrix", df)
        result.save("my_chart.png")  # Save to file
    """
    viz = NL2VizPro()
    return viz.visualize(query, data_source, library=library, **kwargs)
