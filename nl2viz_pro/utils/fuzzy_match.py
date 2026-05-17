"""
Fuzzy matching utilities for column name matching and typo correction.
"""
from difflib import SequenceMatcher, get_close_matches
from typing import List, Tuple, Optional


def fuzzy_match_column(query_column: str, available_columns: List[str], threshold: float = 0.6) -> Optional[str]:
    """
    Find the best matching column name for a query column using fuzzy matching.
    
    Args:
        query_column: The column name from the query
        available_columns: List of available columns in the dataset
        threshold: Minimum similarity ratio (0-1)
    
    Returns:
        Best matching column name or None if no match found
    """
    # Exact match
    if query_column.lower() in [col.lower() for col in available_columns]:
        for col in available_columns:
            if col.lower() == query_column.lower():
                return col
    
    # Close matches using difflib
    close_matches = get_close_matches(query_column.lower(), [col.lower() for col in available_columns], n=1, cutoff=threshold)
    if close_matches:
        for col in available_columns:
            if col.lower() == close_matches[0]:
                return col
    
    return None


def fuzzy_match_multiple(query_columns: List[str], available_columns: List[str], threshold: float = 0.6) -> dict:
    """
    Match multiple query columns to available columns.
    
    Returns:
        Dictionary mapping query columns to best matches
    """
    matches = {}
    for col in query_columns:
        match = fuzzy_match_column(col, available_columns, threshold)
        if match:
            matches[col] = match
    return matches


def column_similarity(col1: str, col2: str) -> float:
    """
    Calculate similarity ratio between two column names (0-1).
    """
    return SequenceMatcher(None, col1.lower(), col2.lower()).ratio()


def suggest_columns(query_word: str, available_columns: List[str], n: int = 3) -> List[str]:
    """
    Suggest top N matching columns for a query word.
    """
    return get_close_matches(query_word.lower(), [col.lower() for col in available_columns], n=n, cutoff=0.5)


# Column synonym mapping
COLUMN_SYNONYMS = {
    'revenue': ['sales', 'income', 'earnings', 'total_sales', 'amount'],
    'profit': ['net_income', 'earnings', 'net_profit'],
    'date': ['timestamp', 'time', 'datetime', 'day', 'month', 'year'],
    'category': ['type', 'group', 'class'],
    'value': ['amount', 'quantity', 'count', 'total'],
    'count': ['quantity', 'number', 'total', 'n'],
    'region': ['area', 'zone', 'location', 'state', 'country'],
    'product': ['item', 'sku'],
    'customer': ['client', 'user'],
    'price': ['cost', 'rate', 'amount'],
    'percentage': ['percent', 'ratio', 'pct'],
}


def get_synonyms(word: str) -> List[str]:
    """Get synonyms for a word."""
    word_lower = word.lower()
    if word_lower in COLUMN_SYNONYMS:
        return COLUMN_SYNONYMS[word_lower]
    
    # Search across all synonyms
    for key, values in COLUMN_SYNONYMS.items():
        if word_lower in [v.lower() for v in values]:
            return [key] + [v for v in values if v.lower() != word_lower]
    
    return []
