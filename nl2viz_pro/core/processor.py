"""
Data processor for applying filters, aggregations, and transformations.
"""
import pandas as pd
import numpy as np
from typing import Dict, List, Any, Optional, Tuple


class DataProcessor:
    """
    Process DataFrame based on intent:
    - Apply filters
    - Group data
    - Aggregate
    - Handle missing values
    """
    
    @staticmethod
    def process(df: pd.DataFrame, intent: Dict) -> pd.DataFrame:
        """
        Apply all processing steps based on intent.
        
        Steps:
        1. Handle missing values
        2. Apply filters
        3. Group and aggregate if needed
        """
        df_processed = df.copy()
        
        # Handle missing values
        df_processed = DataProcessor._handle_missing_values(df_processed)
        
        # Apply filters
        if intent.get('filters'):
            df_processed = DataProcessor._apply_filters(df_processed, intent['filters'])
        
        # Group and aggregate
        if intent.get('group_by') and intent.get('aggregation'):
            df_processed = DataProcessor._aggregate(df_processed, intent)
        
        return df_processed
    
    @staticmethod
    def _handle_missing_values(df: pd.DataFrame, strategy: str = 'drop') -> pd.DataFrame:
        """
        Handle missing values.
        
        Strategies:
        - drop: Remove rows with missing values
        - forward_fill: Forward fill
        - mean: Fill numeric with mean, categorical with mode
        """
        if strategy == 'drop':
            return df.dropna()
        elif strategy == 'mean':
            df_filled = df.copy()
            for col in df_filled.columns:
                if pd.api.types.is_numeric_dtype(df_filled[col]):
                    df_filled[col].fillna(df_filled[col].mean(), inplace=True)
                else:
                    df_filled[col].fillna(df_filled[col].mode()[0] if not df_filled[col].mode().empty else "Unknown", inplace=True)
            return df_filled
        return df
    
    @staticmethod
    def _apply_filters(df: pd.DataFrame, filters: List[Dict]) -> pd.DataFrame:
        """Apply filter conditions to DataFrame."""
        df_filtered = df.copy()
        
        for filter_cond in filters:
            col = filter_cond['column']
            op = filter_cond['operator']
            val = filter_cond['value']
            
            if col not in df_filtered.columns:
                continue
            
            try:
                if op == '>' or op == 'greater than':
                    df_filtered = df_filtered[df_filtered[col] > float(val)]
                elif op == '<' or op == 'less than':
                    df_filtered = df_filtered[df_filtered[col] < float(val)]
                elif op == '=' or op == 'equal to':
                    df_filtered = df_filtered[df_filtered[col] == val]
                elif op == 'in':
                    values = val.split(',')
                    df_filtered = df_filtered[df_filtered[col].isin(values)]
            except (ValueError, KeyError):
                pass
        
        return df_filtered
    
    @staticmethod
    def _aggregate(df: pd.DataFrame, intent: Dict) -> pd.DataFrame:
        """Apply grouping and aggregation."""
        group_col = intent['group_by']
        agg_col = intent['y_column'] or df.select_dtypes(include=[np.number]).columns[0]
        agg_func = intent['aggregation'] or 'sum'
        
        if group_col not in df.columns or agg_col not in df.columns:
            return df
        
        # Map aggregation function
        agg_map = {
            'sum': 'sum',
            'count': 'count',
            'mean': 'mean',
            'median': 'median',
            'min': 'min',
            'max': 'max',
            'std': 'std',
            'distinct': 'nunique',
        }
        
        agg_func_name = agg_map.get(agg_func, 'sum')
        
        try:
            result = df.groupby(group_col).agg({agg_col: agg_func_name}).reset_index()
            result.columns = [group_col, agg_func_name]
            return result
        except Exception:
            return df
    
    @staticmethod
    def prepare_for_visualization(df: pd.DataFrame, x_col: str, y_col: Optional[str] = None, 
                                   group_col: Optional[str] = None) -> pd.DataFrame:
        """
        Prepare DataFrame for visualization.
        - Select relevant columns
        - Remove nulls from key columns
        - Ensure proper types
        """
        cols_to_keep = [x_col]
        if y_col and y_col in df.columns:
            cols_to_keep.append(y_col)
        if group_col and group_col in df.columns:
            cols_to_keep.append(group_col)
        
        # Select columns
        df_viz = df[[col for col in cols_to_keep if col in df.columns]].copy()
        
        # Remove nulls from x_col (minimal requirement)
        df_viz = df_viz.dropna(subset=[x_col])
        
        # Remove nulls from y_col if present
        if y_col and y_col in df_viz.columns:
            df_viz = df_viz.dropna(subset=[y_col])
        
        return df_viz
    
    @staticmethod
    def handle_large_dataset(df: pd.DataFrame, max_rows: int = 10000) -> Tuple[pd.DataFrame, bool]:
        """
        Handle large datasets by sampling if necessary.
        
        Returns:
            Tuple of (processed_df, was_sampled)
        """
        if len(df) > max_rows:
            return df.sample(n=max_rows, random_state=42), True
        return df, False
    
    @staticmethod
    def get_data_summary(df: pd.DataFrame) -> Dict[str, Any]:
        """Get summary statistics of data."""
        return {
            'rows': len(df),
            'columns': len(df.columns),
            'numeric_cols': len(df.select_dtypes(include=[np.number]).columns),
            'categorical_cols': len(df.select_dtypes(include=['object']).columns),
            'datetime_cols': len(df.select_dtypes(include=['datetime64']).columns),
            'memory_usage_mb': df.memory_usage(deep=True).sum() / 1024 / 1024,
        }
