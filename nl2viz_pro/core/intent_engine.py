"""
Intent engine for parsing natural language queries and extracting visualization intent.
"""
import re
from typing import Dict, List, Optional, Tuple
from ..utils.fuzzy_match import fuzzy_match_column, get_synonyms, fuzzy_match_multiple


class IntentEngine:
    """
    Parse natural language queries to extract:
    - Chart type
    - Relevant columns
    - Filters
    - Aggregations
    - Grouping
    """
    
    # Chart type keywords
    CHART_KEYWORDS = {
        'bar': ['bar', 'barchart', 'bars', 'column'],
        'line': ['line', 'trend', 'time series', 'timeline', 'over time'],
        'pie': ['pie', 'piechart', 'donut', 'doughnut'],
        'histogram': ['histogram', 'distribution', 'hist'],
        'scatter': ['scatter', 'scatterplot', 'relationship'],
        'box': ['box', 'boxplot', 'box plot', 'quartile'],
        'heatmap': ['heatmap', 'heat map', 'correlation'],
        'area': ['area', 'stacked area'],
        'violin': ['violin', 'violinplot'],
        'bubble': ['bubble', 'bubbleplot'],
        'pairplot': ['pairplot', 'pairwise', 'scatter matrix'],
    }
    
    # Aggregation keywords
    AGGREGATION_KEYWORDS = {
        'sum': ['sum', 'total', 'add', 'summation'],
        'count': ['count', 'number', 'total count', 'frequency'],
        'mean': ['average', 'mean', 'avg'],
        'median': ['median', 'mid'],
        'min': ['minimum', 'min', 'lowest'],
        'max': ['maximum', 'max', 'highest'],
        'std': ['standard deviation', 'std', 'variance'],
        'distinct': ['unique', 'distinct', 'unique count'],
    }
    
    # Grouping keywords
    GROUPING_KEYWORDS = ['group', 'by', 'per', 'each', 'grouped', 'split', 'separate']
    
    # Filtering keywords
    FILTER_KEYWORDS = {
        'greater': ['greater than', '>', 'above', 'exceeds'],
        'less': ['less than', '<', 'below', 'under'],
        'equal': ['equal to', '=', 'is', 'equals'],
        'between': ['between', 'range'],
        'in': ['in', 'contains', 'one of'],
        'not': ['not', 'exclude', "isn't", 'doesnt', "doesn't"],
    }
    
    @staticmethod
    def parse(query: str, available_columns: List[str]) -> Dict:
        """
        Parse a natural language query and extract intent.
        
        Args:
            query: Natural language query string
            available_columns: List of columns in the dataset
        
        Returns:
            Dictionary containing parsed intent
        """
        intent = {
            'chart_type': None,
            'x_column': None,
            'y_column': None,
            'group_by': None,
            'filters': [],
            'aggregation': None,
            'title': query,
            'confidence': 0.5,
            'raw_query': query,
        }
        
        query_lower = query.lower()
        
        # Extract chart type
        intent['chart_type'] = IntentEngine._extract_chart_type(query_lower)
        
        # Extract column references
        columns = IntentEngine._extract_columns(query_lower, available_columns)
        if columns:
            intent['x_column'] = columns[0]
            if len(columns) > 1:
                intent['y_column'] = columns[1]
        
        # Extract aggregation
        intent['aggregation'] = IntentEngine._extract_aggregation(query_lower)
        
        # Extract grouping
        intent['group_by'] = IntentEngine._extract_grouping(query_lower, available_columns)
        
        # Extract filters
        intent['filters'] = IntentEngine._extract_filters(query_lower, available_columns)
        
        # Generate appropriate chart type if not specified
        if not intent['chart_type']:
            intent['chart_type'] = IntentEngine._suggest_chart_type(intent, available_columns)
        
        return intent
    
    @staticmethod
    def _extract_chart_type(query: str) -> Optional[str]:
        """Extract explicit chart type from query."""
        query_lower = query.lower()
        
        for chart_type, keywords in IntentEngine.CHART_KEYWORDS.items():
            for keyword in keywords:
                if keyword in query_lower:
                    return chart_type
        
        return None
    
    @staticmethod
    def _extract_columns(query: str, available_columns: List[str]) -> List[str]:
        """Extract column references from query."""
        extracted = []
        
        # Word-based approach: look for words that might be column names
        words = re.findall(r'\b\w+\b', query.lower())
        
        for word in words:
            # Skip common words
            skip_words = {'by', 'the', 'and', 'or', 'of', 'in', 'to', 'a', 'is', 'for', 'on', 'with', 
                         'compare', 'show', 'plot', 'chart', 'analyze', 'get', 'what', 'how', 'when'}
            if word in skip_words:
                continue
            
            # Try fuzzy match
            match = fuzzy_match_column(word, available_columns, threshold=0.6)
            if match and match not in extracted:
                extracted.append(match)
                if len(extracted) >= 2:
                    break
        
        return extracted
    
    @staticmethod
    def _extract_aggregation(query: str) -> Optional[str]:
        """Extract aggregation function from query."""
        query_lower = query.lower()
        
        for agg_type, keywords in IntentEngine.AGGREGATION_KEYWORDS.items():
            for keyword in keywords:
                if keyword in query_lower:
                    return agg_type
        
        return None
    
    @staticmethod
    def _extract_grouping(query: str, available_columns: List[str]) -> Optional[str]:
        """Extract grouping column from query."""
        query_lower = query.lower()
        
        # Look for "group by" pattern
        groupby_match = re.search(r'group\s+by\s+(\w+)', query_lower)
        if groupby_match:
            group_col = groupby_match.group(1)
            match = fuzzy_match_column(group_col, available_columns)
            if match:
                return match
        
        # Look for "per" or "each" pattern
        for pattern in [r'per\s+(\w+)', r'each\s+(\w+)', r'by\s+(\w+)']:
            match = re.search(pattern, query_lower)
            if match:
                col = match.group(1)
                col_match = fuzzy_match_column(col, available_columns)
                if col_match and col_match not in IntentEngine.GROUPING_KEYWORDS:
                    return col_match
        
        return None
    
    @staticmethod
    def _extract_filters(query: str, available_columns: List[str]) -> List[Dict]:
        """Extract filter conditions from query."""
        filters = []
        
        # Look for patterns like "where column > value"
        where_match = re.search(r'where\s+(\w+)\s*([><=]+)\s*(\w+)', query.lower())
        if where_match:
            col, op, val = where_match.groups()
            col_match = fuzzy_match_column(col, available_columns)
            if col_match:
                filters.append({
                    'column': col_match,
                    'operator': op,
                    'value': val,
                })
        
        return filters
    
    @staticmethod
    def _suggest_chart_type(intent: Dict, available_columns: List[str]) -> str:
        """
        Suggest appropriate chart type based on intent and schema.
        """
        x_col = intent.get('x_column')
        y_col = intent.get('y_column')
        
        # No columns - use bar
        if not x_col:
            return 'bar'
        
        # Single column - use bar
        if not y_col:
            return 'bar'
        
        # Two columns - default to bar (more common for category x value)
        # Scatter is less common for NL queries
        return 'bar'
    
    @staticmethod
    def auto_detect_intent(query: str, available_columns: List[str], schema: Dict) -> Dict:
        """
        Auto-detect visualization intent from schema and query.
        
        When query is vague (e.g., "analyze data"), use schema to suggest visualization.
        """
        intent = IntentEngine.parse(query, available_columns)
        
        # If chart type not specified and columns not found, auto-detect from schema
        if not intent['chart_type']:
            numeric_cols = [col for col, info in schema.items() if info['type'] == 'numeric']
            datetime_cols = [col for col, info in schema.items() if info['type'] == 'datetime']
            cat_cols = [col for col, info in schema.items() if info['type'] == 'categorical']
            
            # Suggest based on schema
            if datetime_cols and numeric_cols:
                intent['chart_type'] = 'line'
                intent['x_column'] = datetime_cols[0]
                intent['y_column'] = numeric_cols[0]
            elif len(numeric_cols) >= 2:
                intent['chart_type'] = 'scatter'
                intent['x_column'] = numeric_cols[0]
                intent['y_column'] = numeric_cols[1]
            elif cat_cols and numeric_cols:
                intent['chart_type'] = 'bar'
                intent['x_column'] = cat_cols[0]
                intent['y_column'] = numeric_cols[0]
            elif cat_cols:
                intent['chart_type'] = 'bar'
                intent['x_column'] = cat_cols[0]
            else:
                intent['chart_type'] = 'bar'
        
        return intent
