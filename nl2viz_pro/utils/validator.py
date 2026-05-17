"""
Input validation utilities.
"""
import os
from pathlib import Path
from typing import Union, List, Tuple


def validate_file_path(file_path: Union[str, Path]) -> Tuple[bool, str]:
    """
    Validate if a file path exists and is accessible.
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    path = Path(file_path)
    
    if not path.exists():
        return False, f"File not found: {file_path}"
    
    if not path.is_file():
        return False, f"Path is not a file: {file_path}"
    
    if not os.access(str(path), os.R_OK):
        return False, f"File is not readable: {file_path}"
    
    return True, ""


def validate_file_extension(file_path: Union[str, Path], allowed_extensions: List[str]) -> Tuple[bool, str]:
    """
    Validate file extension.
    
    Args:
        file_path: Path to file
        allowed_extensions: List of allowed extensions (e.g., ['csv', 'xlsx', 'json'])
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    path = Path(file_path)
    extension = path.suffix.lower().lstrip('.')
    
    if extension not in allowed_extensions:
        return False, f"Invalid file type: .{extension}. Allowed: {', '.join(allowed_extensions)}"
    
    return True, ""


def validate_query(query: str) -> Tuple[bool, str]:
    """
    Validate if a query is valid (non-empty, reasonable length).
    """
    if not query or not isinstance(query, str):
        return False, "Query must be a non-empty string"
    
    query = query.strip()
    if len(query) < 3:
        return False, "Query is too short (minimum 3 characters)"
    
    if len(query) > 1000:
        return False, "Query is too long (maximum 1000 characters)"
    
    return True, ""


def validate_columns_exist(required_columns: List[str], available_columns: List[str]) -> Tuple[bool, List[str]]:
    """
    Validate if required columns exist in available columns.
    
    Returns:
        Tuple of (all_exist, missing_columns)
    """
    available_lower = [col.lower() for col in available_columns]
    missing = [col for col in required_columns if col.lower() not in available_lower]
    
    return len(missing) == 0, missing


def validate_chart_type(chart_type: str, allowed_types: List[str]) -> Tuple[bool, str]:
    """
    Validate if chart type is supported.
    """
    if chart_type.lower() not in [t.lower() for t in allowed_types]:
        return False, f"Chart type '{chart_type}' not supported. Allowed: {', '.join(allowed_types)}"
    
    return True, ""
