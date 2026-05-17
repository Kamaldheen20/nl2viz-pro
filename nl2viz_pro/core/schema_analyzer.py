"""
Schema analyzer for detecting data types and normalizing columns.
"""
import pandas as pd
import numpy as np
from typing import Dict, List, Set
from datetime import datetime


class SchemaAnalyzer:
    """
    Analyze DataFrame schema and detect column data types and relationships.
    """
    
    DATETIME_FORMATS = [
        '%Y-%m-%d', '%Y-%m-%d %H:%M:%S', '%Y/%m/%d', '%d-%m-%Y',
        '%d/%m/%Y', '%m-%d-%Y', '%m/%d/%Y', '%Y-%m-%d %H:%M:%S.%f',
        '%B %d, %Y', '%b %d, %Y', '%d %B %Y', '%d %b %Y',
    ]
    
    @staticmethod
    def analyze(df: pd.DataFrame) -> Dict[str, Dict]:
        """
        Analyze DataFrame and return schema information.
        
        Returns:
            Dictionary with column name as key and analysis as value
        """
        schema = {}
        
        for col in df.columns:
            schema[col] = SchemaAnalyzer._analyze_column(df[col], col)
        
        return schema
    
    @staticmethod
    def _analyze_column(series: pd.Series, col_name: str) -> Dict:
        """Analyze a single column."""
        non_null_count = series.notna().sum()
        null_count = series.isna().sum()
        
        info = {
            'name': col_name,
            'dtype': str(series.dtype),
            'original_dtype': str(series.dtype),
            'type': 'unknown',
            'null_count': null_count,
            'null_percentage': null_count / len(series) * 100,
            'non_null_count': non_null_count,
            'unique_count': series.nunique(),
            'unique_percentage': series.nunique() / len(series) * 100 if len(series) > 0 else 0,
        }
        
        # Skip if all null
        if null_count == len(series):
            info['type'] = 'empty'
            return info
        
        # Get non-null values for analysis
        non_null_series = series.dropna()
        
        if len(non_null_series) == 0:
            info['type'] = 'empty'
            return info
        
        # Check for datetime
        if pd.api.types.is_datetime64_any_dtype(series):
            info['type'] = 'datetime'
            info['min_date'] = series.min()
            info['max_date'] = series.max()
            return info
        
        # Try to parse as datetime if object type
        if series.dtype == 'object':
            if SchemaAnalyzer._is_datetime_column(non_null_series):
                info['type'] = 'datetime'
                info['min_date'] = pd.to_datetime(non_null_series).min()
                info['max_date'] = pd.to_datetime(non_null_series).max()
                return info
        
        # Check for numeric
        if pd.api.types.is_numeric_dtype(series):
            info['type'] = 'numeric'
            info['min'] = series.min()
            info['max'] = series.max()
            info['mean'] = series.mean()
            info['median'] = series.median()
            info['std'] = series.std()
            
            # Check if integer-like
            if pd.api.types.is_integer_dtype(series):
                info['subtype'] = 'integer'
            else:
                info['subtype'] = 'float'
            
            return info
        
        # Check for categorical (limited unique values)
        unique_ratio = series.nunique() / len(series)
        if unique_ratio < 0.05 or (series.dtype == 'object' and series.nunique() < 50):
            info['type'] = 'categorical'
            info['unique_values'] = series.unique()[:10].tolist()  # Top 10
            info['top_values'] = series.value_counts().head(5).to_dict()
            return info
        
        # Default to categorical for object types
        if series.dtype == 'object':
            info['type'] = 'categorical'
            info['unique_values'] = series.unique()[:10].tolist()
            info['top_values'] = series.value_counts().head(5).to_dict()
            return info
        
        return info
    
    @staticmethod
    def _is_datetime_column(series: pd.Series, threshold: float = 0.8) -> bool:
        """Check if a column can be parsed as datetime."""
        if series.dtype != 'object':
            return False
        
        sample = series.sample(min(100, len(series)))
        parsed_count = 0
        
        for value in sample:
            if pd.isna(value):
                parsed_count += 1
                continue
            
            for fmt in SchemaAnalyzer.DATETIME_FORMATS:
                try:
                    datetime.strptime(str(value), fmt)
                    parsed_count += 1
                    break
                except (ValueError, TypeError):
                    pass
        
        return parsed_count / len(sample) >= threshold
    
    @staticmethod
    def get_numeric_columns(schema: Dict[str, Dict]) -> List[str]:
        """Get list of numeric columns."""
        return [col for col, info in schema.items() if info['type'] == 'numeric']
    
    @staticmethod
    def get_categorical_columns(schema: Dict[str, Dict]) -> List[str]:
        """Get list of categorical columns."""
        return [col for col, info in schema.items() if info['type'] == 'categorical']
    
    @staticmethod
    def get_datetime_columns(schema: Dict[str, Dict]) -> List[str]:
        """Get list of datetime columns."""
        return [col for col, info in schema.items() if info['type'] == 'datetime']
    
    @staticmethod
    def convert_types(df: pd.DataFrame, schema: Dict[str, Dict]) -> pd.DataFrame:
        """Convert columns to appropriate types based on schema analysis."""
        df_converted = df.copy()
        
        for col, info in schema.items():
            if col not in df_converted.columns:
                continue
            
            try:
                if info['type'] == 'datetime':
                    df_converted[col] = pd.to_datetime(df_converted[col], errors='coerce')
                elif info['type'] == 'numeric':
                    df_converted[col] = pd.to_numeric(df_converted[col], errors='coerce')
                elif info['type'] == 'categorical':
                    df_converted[col] = df_converted[col].astype('category')
            except Exception:
                # Keep original if conversion fails
                pass
        
        return df_converted
    
    @staticmethod
    def get_column_summary(schema: Dict[str, Dict]) -> Dict:
        """Get summary of column types in schema."""
        summary = {
            'total_columns': len(schema),
            'numeric_columns': len(SchemaAnalyzer.get_numeric_columns(schema)),
            'categorical_columns': len(SchemaAnalyzer.get_categorical_columns(schema)),
            'datetime_columns': len(SchemaAnalyzer.get_datetime_columns(schema)),
            'empty_columns': len([col for col, info in schema.items() if info['type'] == 'empty']),
        }
        return summary
