"""
NL2Viz Pro - Natural Language to Visualization Engine

A production-grade Python library for converting natural language queries 
into beautiful, insightful visualizations.

Quick start:
    from nl2viz_pro import visualize
    visualize("show sales by region", "data.csv")
"""

__version__ = "1.0.0"
__author__ = "AI Systems"
__email__ = "dev@nl2viz.com"

# Import main API
from .api import NL2VizPro, visualize

# Import core modules for advanced usage
from .core import (
    InputHandler,
    SchemaAnalyzer,
    IntentEngine,
    DataProcessor,
    Visualizer,
    InsightEngine,
)

__all__ = [
    'NL2VizPro',
    'visualize',
    'InputHandler',
    'SchemaAnalyzer',
    'IntentEngine',
    'DataProcessor',
    'Visualizer',
    'InsightEngine',
]
