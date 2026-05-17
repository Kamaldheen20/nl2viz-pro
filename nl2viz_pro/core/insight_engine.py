"""
Insight engine for generating insights and summary statistics.
"""
import pandas as pd
import numpy as np
from typing import Dict, List, Any


class InsightEngine:
    """
    Generate insights from data:
    - Trends
    - Correlations
    - Outliers
    - Top/Bottom values
    - Summary statistics
    """
    
    @staticmethod
    def generate_insights(df: pd.DataFrame, schema: Dict, intent: Dict) -> Dict[str, Any]:
        """
        Generate comprehensive insights from data.
        
        Returns:
            Dictionary with various insights
        """
        insights = {
            'summary': InsightEngine._generate_summary(df),
            'trends': InsightEngine._detect_trends(df, schema),
            'correlations': InsightEngine._detect_correlations(df, schema),
            'outliers': InsightEngine._detect_outliers(df, schema),
            'top_bottom': InsightEngine._get_top_bottom(df, schema),
            'distributions': InsightEngine._analyze_distributions(df, schema),
        }
        
        return insights
    
    @staticmethod
    def _generate_summary(df: pd.DataFrame) -> Dict[str, Any]:
        """Generate summary statistics."""
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        
        summary = {
            'row_count': len(df),
            'column_count': len(df.columns),
            'missing_values': df.isnull().sum().to_dict(),
            'data_completeness': (1 - df.isnull().sum().sum() / (len(df) * len(df.columns))) * 100,
            'numeric_summary': {},
        }
        
        for col in numeric_cols[:5]:  # Top 5 numeric columns
            summary['numeric_summary'][col] = {
                'mean': float(df[col].mean()),
                'median': float(df[col].median()),
                'std': float(df[col].std()),
                'min': float(df[col].min()),
                'max': float(df[col].max()),
                'range': float(df[col].max() - df[col].min()),
            }
        
        return summary
    
    @staticmethod
    def _detect_trends(df: pd.DataFrame, schema: Dict) -> List[str]:
        """Detect trends in data."""
        trends = []
        datetime_cols = [col for col, info in schema.items() if info['type'] == 'datetime']
        numeric_cols = [col for col, info in schema.items() if info['type'] == 'numeric']
        
        if datetime_cols and numeric_cols:
            dt_col = datetime_cols[0]
            num_col = numeric_cols[0]
            
            df_sorted = df.sort_values(dt_col)
            
            # Check if increasing or decreasing
            first_half = df_sorted.iloc[:len(df_sorted)//2][num_col].mean()
            second_half = df_sorted.iloc[len(df_sorted)//2:][num_col].mean()
            
            if second_half > first_half:
                change_pct = (second_half - first_half) / first_half * 100
                trends.append(f"📈 {num_col} shows an upward trend (+{change_pct:.1f}%)")
            elif second_half < first_half:
                change_pct = (first_half - second_half) / first_half * 100
                trends.append(f"📉 {num_col} shows a downward trend (-{change_pct:.1f}%)")
        
        return trends
    
    @staticmethod
    def _detect_correlations(df: pd.DataFrame, schema: Dict) -> List[str]:
        """Detect correlations between numeric columns."""
        correlations = []
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        
        if len(numeric_cols) < 2:
            return correlations
        
        corr_matrix = df[numeric_cols].corr()
        
        # Find strong correlations
        for i, col1 in enumerate(numeric_cols):
            for col2 in numeric_cols[i+1:]:
                corr = corr_matrix.loc[col1, col2]
                if abs(corr) > 0.7:
                    if corr > 0:
                        correlations.append(f"🔗 Strong positive correlation between {col1} and {col2} ({corr:.2f})")
                    else:
                        correlations.append(f"🔗 Strong negative correlation between {col1} and {col2} ({corr:.2f})")
        
        return correlations
    
    @staticmethod
    def _detect_outliers(df: pd.DataFrame, schema: Dict) -> List[str]:
        """Detect outliers in numeric columns."""
        outliers = []
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        
        for col in numeric_cols[:3]:  # Check first 3 numeric columns
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            
            outlier_count = len(df[(df[col] < Q1 - 1.5 * IQR) | (df[col] > Q3 + 1.5 * IQR)])
            
            if outlier_count > 0:
                outlier_pct = outlier_count / len(df) * 100
                outliers.append(f"⚠️ {col} has {outlier_count} outliers ({outlier_pct:.1f}% of data)")
        
        return outliers
    
    @staticmethod
    def _get_top_bottom(df: pd.DataFrame, schema: Dict) -> Dict[str, List]:
        """Get top and bottom values."""
        top_bottom = {'top': [], 'bottom': []}
        
        categorical_cols = [col for col, info in schema.items() if info['type'] == 'categorical']
        numeric_cols = [col for col, info in schema.items() if info['type'] == 'numeric']
        
        # Top categories
        if categorical_cols:
            col = categorical_cols[0]
            top_vals = df[col].value_counts().head(3)
            for val, count in top_vals.items():
                top_bottom['top'].append(f"Top: {col} = {val} ({count} records)")
        
        # Top numeric values
        if numeric_cols:
            col = numeric_cols[0]
            top_vals = df[col].nlargest(3)
            bottom_vals = df[col].nsmallest(3)
            
            top_bottom['top'].append(f"Top {col}: {top_vals.iloc[0]:.2f}")
            top_bottom['bottom'].append(f"Bottom {col}: {bottom_vals.iloc[0]:.2f}")
        
        return top_bottom
    
    @staticmethod
    def _analyze_distributions(df: pd.DataFrame, schema: Dict) -> Dict[str, str]:
        """Analyze data distributions."""
        distributions = {}
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        
        for col in numeric_cols[:2]:  # Analyze first 2 numeric columns
            skewness = df[col].skew()
            kurtosis = df[col].kurtosis()
            
            if abs(skewness) < 0.5:
                dist = "approximately symmetric"
            elif skewness > 0:
                dist = "right-skewed"
            else:
                dist = "left-skewed"
            
            distributions[col] = f"Distribution is {dist} (skewness: {skewness:.2f})"
        
        return distributions
    
    @staticmethod
    def format_insights(insights: Dict[str, Any]) -> str:
        """Format insights as readable text."""
        output = []
        
        output.append("=" * 60)
        output.append("📊 DATA INSIGHTS")
        output.append("=" * 60)
        
        if 'summary' in insights:
            summary = insights['summary']
            output.append(f"\n📈 SUMMARY")
            output.append(f"  Rows: {summary['row_count']}")
            output.append(f"  Columns: {summary['column_count']}")
            output.append(f"  Data Completeness: {summary['data_completeness']:.1f}%")
        
        if 'trends' in insights and insights['trends']:
            output.append(f"\n🔍 TRENDS")
            for trend in insights['trends']:
                output.append(f"  {trend}")
        
        if 'correlations' in insights and insights['correlations']:
            output.append(f"\n🔗 CORRELATIONS")
            for corr in insights['correlations']:
                output.append(f"  {corr}")
        
        if 'outliers' in insights and insights['outliers']:
            output.append(f"\n⚠️ OUTLIERS")
            for outlier in insights['outliers']:
                output.append(f"  {outlier}")
        
        if 'top_bottom' in insights:
            tb = insights['top_bottom']
            if tb['top']:
                output.append(f"\n⭐ TOP VALUES")
                for val in tb['top'][:3]:
                    output.append(f"  {val}")
            if tb['bottom']:
                output.append(f"\n📉 BOTTOM VALUES")
                for val in tb['bottom'][:3]:
                    output.append(f"  {val}")
        
        output.append("\n" + "=" * 60)
        
        return "\n".join(output)
