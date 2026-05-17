"""
Input handler for auto-detecting and loading data from various file formats.
"""
import pandas as pd
import json
from pathlib import Path
from typing import Union, Dict, Any, List, Tuple
import sqlite3


class InputHandler:
    """
    Auto-detect and load data from various sources into pandas DataFrame.
    
    Supported formats:
    - CSV
    - Excel (.xlsx, .xls)
    - JSON (flat and nested)
    - SQLite
    - Pandas DataFrame
    """
    
    SUPPORTED_FORMATS = {
        '.csv': 'csv',
        '.xlsx': 'excel',
        '.xls': 'excel',
        '.json': 'json',
        '.sqlite': 'sqlite',
        '.db': 'sqlite',
    }
    
    @staticmethod
    def load(data_source: Union[str, Path, pd.DataFrame]) -> pd.DataFrame:
        """
        Auto-detect format and load data.
        
        Args:
            data_source: File path, DataFrame, or connection string
        
        Returns:
            Loaded pandas DataFrame
        
        Raises:
            ValueError: If format is not supported or file not found
            IOError: If file cannot be read
        """
        # Already a DataFrame
        if isinstance(data_source, pd.DataFrame):
            return data_source.copy()
        
        # Convert to Path object
        if isinstance(data_source, str):
            # Check if it's a file path or connection string
            path = Path(data_source)
            if path.exists():
                return InputHandler._load_file(path)
            elif data_source.startswith('sqlite://'):
                return InputHandler._load_sqlite_connection(data_source)
            else:
                raise FileNotFoundError(f"File not found: {data_source}")
        
        raise ValueError(f"Unsupported data source type: {type(data_source)}")
    
    @staticmethod
    def _load_file(file_path: Path) -> pd.DataFrame:
        """Load from file based on extension."""
        ext = file_path.suffix.lower()
        
        if ext not in InputHandler.SUPPORTED_FORMATS:
            raise ValueError(f"Unsupported file format: {ext}")
        
        format_type = InputHandler.SUPPORTED_FORMATS[ext]
        
        try:
            if format_type == 'csv':
                return InputHandler._load_csv(file_path)
            elif format_type == 'excel':
                return InputHandler._load_excel(file_path)
            elif format_type == 'json':
                return InputHandler._load_json(file_path)
            elif format_type == 'sqlite':
                return InputHandler._load_sqlite_file(file_path)
        except Exception as e:
            raise IOError(f"Error loading file {file_path}: {str(e)}")
    
    @staticmethod
    def _load_csv(file_path: Path) -> pd.DataFrame:
        """Load CSV file."""
        return pd.read_csv(file_path)
    
    @staticmethod
    def _load_excel(file_path: Path) -> pd.DataFrame:
        """Load Excel file."""
        return pd.read_excel(file_path)
    
    @staticmethod
    def _load_json(file_path: Path) -> pd.DataFrame:
        """
        Load JSON file.
        - If flat array of objects, convert directly
        - If nested, flatten it
        """
        with open(file_path, 'r') as f:
            data = json.load(f)
        
        # Handle different JSON structures
        if isinstance(data, list):
            df = pd.DataFrame(data)
        elif isinstance(data, dict):
            # Try to find array in dict
            for key, value in data.items():
                if isinstance(value, list) and len(value) > 0:
                    if isinstance(value[0], dict):
                        df = pd.DataFrame(value)
                        break
            else:
                # Single record - convert to DataFrame
                df = pd.DataFrame([data])
        else:
            raise ValueError("JSON must be array or object")
        
        # Flatten nested columns
        return InputHandler._flatten_dataframe(df)
    
    @staticmethod
    def _load_sqlite_file(file_path: Path) -> pd.DataFrame:
        """Load from SQLite file (returns first table)."""
        conn = sqlite3.connect(file_path)
        
        # Get first table name
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        
        if not tables:
            raise ValueError("SQLite file contains no tables")
        
        table_name = tables[0][0]
        df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)
        conn.close()
        
        return df
    
    @staticmethod
    def _load_sqlite_connection(connection_string: str) -> pd.DataFrame:
        """Load from SQLite connection string (sqlite://path/to/db?table=name)."""
        # Parse connection string
        parts = connection_string.replace('sqlite://', '').split('?')
        db_path = parts[0]
        
        table_name = None
        if len(parts) > 1:
            query_params = parts[1].split('&')
            for param in query_params:
                if param.startswith('table='):
                    table_name = param.replace('table=', '')
        
        conn = sqlite3.connect(db_path)
        
        if not table_name:
            cursor = conn.cursor()
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = cursor.fetchall()
            if tables:
                table_name = tables[0][0]
        
        if not table_name:
            raise ValueError("No table found in SQLite database")
        
        df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)
        conn.close()
        
        return df
    
    @staticmethod
    def _flatten_dataframe(df: pd.DataFrame, sep: str = '_') -> pd.DataFrame:
        """
        Flatten nested columns in DataFrame.
        Converts nested dicts/lists to separate columns.
        """
        def _flatten_dict(d: Dict[str, Any], parent_key: str = '', sep: str = '_') -> Dict:
            items = []
            for k, v in d.items():
                new_key = f"{parent_key}{sep}{k}" if parent_key else k
                if isinstance(v, dict):
                    items.extend(_flatten_dict(v, new_key, sep).items())
                else:
                    items.append((new_key, v))
            return dict(items)
        
        # Flatten each row if needed
        flattened_rows = []
        for idx, row in df.iterrows():
            flat_row = {}
            for col, val in row.items():
                if isinstance(val, dict):
                    flat_row.update(_flatten_dict(val, col, sep))
                else:
                    flat_row[col] = val
            flattened_rows.append(flat_row)
        
        return pd.DataFrame(flattened_rows)
    
    @staticmethod
    def validate_dataframe(df: pd.DataFrame) -> Tuple[bool, str]:
        """
        Validate if DataFrame is suitable for visualization.
        
        Returns:
            Tuple of (is_valid, error_message)
        """
        if df is None or df.empty:
            return False, "DataFrame is empty"
        
        if len(df) > 1000000:
            return False, "DataFrame is too large (>1M rows). Consider filtering."
        
        if len(df.columns) == 0:
            return False, "DataFrame has no columns"
        
        return True, ""
