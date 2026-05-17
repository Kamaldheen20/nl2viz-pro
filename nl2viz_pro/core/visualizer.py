"""
Visualization engine for generating charts with multiple libraries.
"""
import pandas as pd
import numpy as np
import matplotlib
# Use a GUI backend for separate window display
try:
    matplotlib.use('TkAgg')  # Try TkAgg first (most compatible)
except:
    try:
        matplotlib.use('Qt5Agg')  # Fallback to Qt5Agg
    except:
        pass  # Use system default if neither available
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from typing import Dict, Optional, Tuple, Any
import warnings
warnings.filterwarnings('ignore')


class Visualizer:
    """
    Generate charts from processed data using matplotlib, seaborn, and plotly.
    
    Supports: Bar, Line, Pie, Histogram, Scatter, Box, Heatmap, Pairplot, Area, Violin, Bubble, Correlation
    """
    
    # Default style settings
    STYLE_PARAMS = {
        'figure_size': (12, 6),
        'dpi': 100,
        'style': 'whitegrid',
        'palette': 'husl',
    }
    
    @staticmethod
    def create(df: pd.DataFrame, chart_type: str, x_col: Optional[str] = None, 
               y_col: Optional[str] = None, group_col: Optional[str] = None, 
               title: str = '', library: str = 'matplotlib') -> Any:
        """
        Create a visualization.
        
        Args:
            df: Processed DataFrame
            chart_type: Type of chart (bar, line, pie, etc.)
            x_col: X-axis column
            y_col: Y-axis column
            group_col: Column to group by
            title: Chart title
            library: 'matplotlib', 'seaborn', or 'plotly'
        
        Returns:
            Figure object (matplotlib) or plotly Figure
        """
        chart_type = chart_type.lower()
        
        if library == 'plotly':
            return Visualizer._create_plotly_chart(df, chart_type, x_col, y_col, group_col, title)
        elif library == 'seaborn':
            return Visualizer._create_seaborn_chart(df, chart_type, x_col, y_col, group_col, title)
        else:  # matplotlib
            return Visualizer._create_matplotlib_chart(df, chart_type, x_col, y_col, group_col, title)
    
    @staticmethod
    def _create_matplotlib_chart(df: pd.DataFrame, chart_type: str, x_col: Optional[str], 
                                  y_col: Optional[str], group_col: Optional[str], title: str) -> plt.Figure:
        """Create chart using matplotlib."""
        fig, ax = plt.subplots(figsize=Visualizer.STYLE_PARAMS['figure_size'], 
                               dpi=Visualizer.STYLE_PARAMS['dpi'])
        
        try:
            if chart_type == 'bar':
                Visualizer._plot_bar_matplotlib(ax, df, x_col, y_col, title)
            elif chart_type == 'line':
                Visualizer._plot_line_matplotlib(ax, df, x_col, y_col, title)
            elif chart_type == 'pie':
                Visualizer._plot_pie_matplotlib(ax, df, x_col, y_col, title)
            elif chart_type == 'histogram':
                Visualizer._plot_histogram_matplotlib(ax, df, x_col, title)
            elif chart_type == 'scatter':
                Visualizer._plot_scatter_matplotlib(ax, df, x_col, y_col, group_col, title)
            elif chart_type == 'box':
                Visualizer._plot_box_matplotlib(ax, df, x_col, y_col, title)
            elif chart_type == 'area':
                Visualizer._plot_area_matplotlib(ax, df, x_col, y_col, title)
            else:
                ax.text(0.5, 0.5, f'Chart type {chart_type} not supported', 
                       ha='center', va='center', transform=ax.transAxes)
        except Exception as e:
            ax.text(0.5, 0.5, f'Error: {str(e)}', ha='center', va='center', transform=ax.transAxes)
        
        fig.suptitle(title, fontsize=14, fontweight='bold')
        plt.tight_layout()
        return fig
    
    @staticmethod
    def _plot_bar_matplotlib(ax, df: pd.DataFrame, x_col: str, y_col: Optional[str], title: str):
        """Plot bar chart."""
        if y_col:
            # Group and aggregate
            data = df.groupby(x_col)[y_col].sum()
        else:
            # Count
            data = df[x_col].value_counts()
        
        data.plot(kind='bar', ax=ax, color='steelblue')
        ax.set_xlabel(x_col)
        ax.set_ylabel(y_col or 'Count')
        ax.set_title(title or f'{y_col or "Count"} by {x_col}')
    
    @staticmethod
    def _plot_line_matplotlib(ax, df: pd.DataFrame, x_col: str, y_col: Optional[str], title: str):
        """Plot line chart."""
        if y_col:
            df_sorted = df.sort_values(x_col)
            ax.plot(df_sorted[x_col], df_sorted[y_col], marker='o', linewidth=2, markersize=4)
            ax.set_xlabel(x_col)
            ax.set_ylabel(y_col)
        ax.set_title(title or f'{y_col or ""} over {x_col}')
        ax.grid(True, alpha=0.3)
    
    @staticmethod
    def _plot_pie_matplotlib(ax, df: pd.DataFrame, x_col: str, y_col: Optional[str], title: str):
        """Plot pie chart."""
        if y_col:
            data = df.groupby(x_col)[y_col].sum()
        else:
            data = df[x_col].value_counts()
        
        ax.pie(data, labels=data.index, autopct='%1.1f%%', startangle=90)
        ax.set_title(title or f'Distribution of {x_col}')
    
    @staticmethod
    def _plot_histogram_matplotlib(ax, df: pd.DataFrame, x_col: str, title: str):
        """Plot histogram."""
        ax.hist(df[x_col].dropna(), bins=30, color='steelblue', edgecolor='black', alpha=0.7)
        ax.set_xlabel(x_col)
        ax.set_ylabel('Frequency')
        ax.set_title(title or f'Distribution of {x_col}')
    
    @staticmethod
    def _plot_scatter_matplotlib(ax, df: pd.DataFrame, x_col: str, y_col: Optional[str], 
                                  group_col: Optional[str], title: str):
        """Plot scatter chart."""
        if not y_col:
            y_col = df.select_dtypes(include=[np.number]).columns[0] if len(df.select_dtypes(include=[np.number]).columns) > 0 else None
        
        if y_col:
            if group_col and group_col in df.columns:
                for group in df[group_col].unique():
                    mask = df[group_col] == group
                    ax.scatter(df[mask][x_col], df[mask][y_col], label=group, alpha=0.6, s=50)
                ax.legend()
            else:
                ax.scatter(df[x_col], df[y_col], alpha=0.6, s=50)
            
            ax.set_xlabel(x_col)
            ax.set_ylabel(y_col)
        ax.set_title(title or f'{y_col or ""} vs {x_col}')
        ax.grid(True, alpha=0.3)
    
    @staticmethod
    def _plot_box_matplotlib(ax, df: pd.DataFrame, x_col: Optional[str], y_col: Optional[str], title: str):
        """Plot box chart."""
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        if numeric_cols:
            df[numeric_cols].plot(kind='box', ax=ax)
        ax.set_title(title or 'Box Plot')
    
    @staticmethod
    def _plot_area_matplotlib(ax, df: pd.DataFrame, x_col: str, y_col: Optional[str], title: str):
        """Plot area chart."""
        if y_col:
            df_sorted = df.sort_values(x_col)
            ax.fill_between(range(len(df_sorted)), df_sorted[y_col], alpha=0.5, color='steelblue')
            ax.plot(df_sorted[x_col], df_sorted[y_col], linewidth=2, color='steelblue')
        ax.set_xlabel(x_col)
        ax.set_ylabel(y_col or 'Value')
        ax.set_title(title or f'Area Chart: {y_col or ""}')
    
    @staticmethod
    def _create_seaborn_chart(df: pd.DataFrame, chart_type: str, x_col: Optional[str], 
                              y_col: Optional[str], group_col: Optional[str], title: str) -> plt.Figure:
        """Create chart using seaborn."""
        sns.set_style(Visualizer.STYLE_PARAMS['style'])
        fig, ax = plt.subplots(figsize=Visualizer.STYLE_PARAMS['figure_size'], 
                               dpi=Visualizer.STYLE_PARAMS['dpi'])
        
        try:
            if chart_type == 'heatmap':
                Visualizer._plot_heatmap_seaborn(fig, ax, df, title)
            elif chart_type == 'violin':
                Visualizer._plot_violin_seaborn(ax, df, x_col, y_col, title)
            elif chart_type == 'box':
                Visualizer._plot_box_seaborn(ax, df, x_col, y_col, group_col, title)
            elif chart_type == 'bar':
                sns.barplot(data=df, x=x_col, y=y_col, ax=ax)
                ax.set_title(title or f'{y_col or "Count"} by {x_col}')
            else:
                ax.text(0.5, 0.5, f'Chart type {chart_type} not supported in seaborn', 
                       ha='center', va='center', transform=ax.transAxes)
        except Exception as e:
            ax.text(0.5, 0.5, f'Error: {str(e)}', ha='center', va='center', transform=ax.transAxes)
        
        fig.suptitle(title, fontsize=14, fontweight='bold')
        plt.tight_layout()
        return fig
    
    @staticmethod
    def _plot_heatmap_seaborn(fig, ax, df: pd.DataFrame, title: str):
        """Plot correlation heatmap."""
        numeric_df = df.select_dtypes(include=[np.number])
        if len(numeric_df.columns) > 1:
            sns.heatmap(numeric_df.corr(), annot=True, fmt='.2f', cmap='coolwarm', ax=ax)
            ax.set_title(title or 'Correlation Heatmap')
    
    @staticmethod
    def _plot_violin_seaborn(ax, df: pd.DataFrame, x_col: Optional[str], y_col: Optional[str], title: str):
        """Plot violin chart."""
        if y_col:
            sns.violinplot(data=df, x=x_col, y=y_col, ax=ax)
            ax.set_title(title or f'{y_col} Distribution by {x_col}')
    
    @staticmethod
    def _plot_box_seaborn(ax, df: pd.DataFrame, x_col: Optional[str], y_col: Optional[str], 
                         group_col: Optional[str], title: str):
        """Plot box chart with seaborn."""
        sns.boxplot(data=df, x=x_col, y=y_col, hue=group_col, ax=ax)
        ax.set_title(title or f'Box Plot: {y_col or ""}')
    
    @staticmethod
    def _create_plotly_chart(df: pd.DataFrame, chart_type: str, x_col: Optional[str], 
                             y_col: Optional[str], group_col: Optional[str], title: str) -> go.Figure:
        """Create interactive chart using Plotly."""
        try:
            if chart_type == 'bar':
                fig = px.bar(df, x=x_col, y=y_col, title=title or f'{y_col} by {x_col}')
            elif chart_type == 'line':
                fig = px.line(df, x=x_col, y=y_col, title=title or f'{y_col} over {x_col}')
            elif chart_type == 'pie':
                if y_col:
                    fig = px.pie(df, names=x_col, values=y_col, title=title or f'Distribution')
                else:
                    fig = px.pie(df, names=x_col, title=title or f'Distribution')
            elif chart_type == 'scatter':
                fig = px.scatter(df, x=x_col, y=y_col, color=group_col, title=title)
            elif chart_type == 'histogram':
                fig = px.histogram(df, x=x_col, title=title or f'Distribution of {x_col}')
            elif chart_type == 'box':
                fig = px.box(df, x=x_col, y=y_col, title=title or 'Box Plot')
            elif chart_type == 'bubble':
                fig = px.scatter(df, x=x_col, y=y_col, size=y_col, title=title or 'Bubble Chart')
            elif chart_type == 'area':
                fig = px.area(df, x=x_col, y=y_col, title=title or 'Area Chart')
            else:
                fig = go.Figure()
                fig.add_annotation(text=f'Chart type {chart_type} not supported')
            
            fig.update_layout(height=600, hovermode='closest')
            return fig
        except Exception as e:
            fig = go.Figure()
            fig.add_annotation(text=f'Error: {str(e)}')
            return fig
    
    @staticmethod
    def show(fig):
        """Display figure in a separate window."""
        if hasattr(fig, 'show'):
            # Plotly figure - opens in browser
            fig.show()
        else:
            # Matplotlib figure - open in separate window and keep it open until user closes
            plt.show(block=True)
    
    @staticmethod
    def save(fig, file_path: str):
        """Save figure to file."""
        if hasattr(fig, 'write_html'):
            fig.write_html(file_path)
        else:
            fig.savefig(file_path, dpi=300, bbox_inches='tight')
            plt.close(fig)
