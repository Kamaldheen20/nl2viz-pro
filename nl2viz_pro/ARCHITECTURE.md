# NL2Viz Pro - Architecture & Implementation Guide

## 📐 Architecture Overview

### System Design

**NL2Viz Pro** follows a modular, pipeline-based architecture that transforms natural language queries into visualizations through several processing stages.

```
User Query + Data
    ↓
Input Handler (Load Data)
    ↓
Schema Analyzer (Detect Types)
    ↓
Intent Engine (Parse Query)
    ↓
Data Processor (Prepare Data)
    ↓
Visualizer (Create Chart)
    ↓
Insight Engine (Generate Insights)
    ↓
Output (Chart + Insights)
```

## 🏗️ Module Breakdown

### 1. **Input Handler** (`core/input_handler.py`)

**Responsibility:** Auto-detect and load data from various sources

**Supported Formats:**
- CSV (pandas.read_csv)
- Excel (.xlsx, .xls with openpyxl)
- JSON (flat and nested, auto-flattened)
- SQLite (queries first table)
- Pandas DataFrame (direct)

**Key Methods:**
- `load(data_source)` - Auto-detect format and load
- `_load_csv()`, `_load_excel()`, `_load_json()`, `_load_sqlite_file()`
- `_flatten_dataframe()` - Flatten nested JSON structures
- `validate_dataframe()` - Check data validity

**Design Pattern:** Factory pattern for format detection

### 2. **Schema Analyzer** (`core/schema_analyzer.py`)

**Responsibility:** Analyze DataFrame structure and detect column types

**Type Detection:**
- **Numeric:** Integer, Float
- **Categorical:** Low-cardinality strings
- **Datetime:** Dates, timestamps
- **Empty:** All null columns

**Key Methods:**
- `analyze(df)` - Full schema analysis
- `_analyze_column()` - Per-column type inference
- `_is_datetime_column()` - Datetime detection with 80% threshold
- `get_numeric_columns()`, `get_categorical_columns()`, etc.
- `convert_types()` - Type conversion
- `get_column_summary()` - Schema statistics

**Type Inference Logic:**
1. Check pandas dtype first (fast path)
2. For objects, try datetime parsing (multiple formats)
3. Check numeric conversion
4. Fall back to categorical
5. Handle empty columns

### 3. **Intent Engine** (`core/intent_engine.py`)

**Responsibility:** Parse natural language queries into visualization intent

**Extracted Intent:**
- `chart_type` - What kind of visualization
- `x_column`, `y_column` - Which columns to plot
- `group_by` - Grouping column
- `aggregation` - Sum, mean, count, etc.
- `filters` - Where conditions
- `title` - Query as title

**Key Methods:**
- `parse(query, available_columns)` - Main parser
- `_extract_chart_type()` - Identifies bar, line, pie, etc.
- `_extract_columns()` - Fuzzy-matches column names
- `_extract_aggregation()` - Finds sum, count, mean, etc.
- `_extract_grouping()` - Finds "group by" clauses
- `_extract_filters()` - Parses where conditions
- `_suggest_chart_type()` - Auto-selects if not specified
- `auto_detect_intent()` - Smart detection from schema

**Query Examples Parsed:**
```
"show sales by region" 
→ chart_type=bar, x=region, y=sales, agg=sum

"profit trend over time"
→ chart_type=line, x=date, y=profit

"distribution of quantities"
→ chart_type=histogram, x=quantity

"correlation heatmap"
→ chart_type=heatmap (no columns needed)
```

### 4. **Data Processor** (`core/processor.py`)

**Responsibility:** Transform data according to intent

**Processing Steps:**
1. Handle missing values (drop/forward-fill/mean)
2. Apply filters (>, <, =, in operators)
3. Group and aggregate
4. Prepare for visualization

**Key Methods:**
- `process(df, intent)` - Full pipeline
- `_handle_missing_values()` - NaN strategies
- `_apply_filters()` - WHERE clause execution
- `_aggregate()` - GROUP BY + aggregation
- `prepare_for_visualization()` - Select and filter columns
- `handle_large_dataset()` - Sampling for >10K rows
- `get_data_summary()` - Data statistics

**Aggregation Functions Supported:**
- sum, count, mean, median, min, max, std, distinct

### 5. **Visualizer** (`core/visualizer.py`)

**Responsibility:** Create charts using multiple libraries

**Libraries:**
- **Matplotlib** - Static, publication-quality
- **Seaborn** - Statistical visualizations
- **Plotly** - Interactive, web-ready

**Supported Charts:**
- Bar, Line, Pie, Histogram, Scatter, Box
- Heatmap, Violin, Area, Bubble, Pairplot

**Key Methods:**
- `create(df, chart_type, x_col, y_col, library)` - Main entry
- `_create_matplotlib_chart()` - Matplotlib wrapper
- `_create_seaborn_chart()` - Seaborn wrapper
- `_create_plotly_chart()` - Plotly wrapper
- `_plot_*_*library*()` - Individual chart methods
- `show()` - Display figure
- `save()` - Export to file

**Chart Selection Logic:**
- Matplotlib for default static charts
- Seaborn for statistical plots (heatmap, violin)
- Plotly for interactive charts

### 6. **Insight Engine** (`core/insight_engine.py`)

**Responsibility:** Generate meaningful insights from data

**Insight Types:**
1. **Summary** - Basic statistics (mean, median, etc.)
2. **Trends** - Upward/downward movement over time
3. **Correlations** - Strong positive/negative relationships
4. **Outliers** - IQR-based outlier detection
5. **Top/Bottom** - Extreme values in data
6. **Distributions** - Skewness and distribution shape

**Key Methods:**
- `generate_insights(df, schema, intent)` - Full analysis
- `_generate_summary()` - Descriptive statistics
- `_detect_trends()` - Time-based analysis
- `_detect_correlations()` - Pearson correlation (>0.7)
- `_detect_outliers()` - IQR method
- `_get_top_bottom()` - Extreme values
- `_analyze_distributions()` - Skewness analysis
- `format_insights()` - Pretty-print insights

### 7. **Utility Modules**

#### `utils/fuzzy_match.py`
- `fuzzy_match_column()` - Find best column match
- `get_synonyms()` - Column synonyms (revenue→sales, etc.)
- `suggest_columns()` - Top N suggestions
- `column_similarity()` - Similarity ratio

#### `utils/validator.py`
- `validate_file_path()` - File existence/access
- `validate_file_extension()` - Format checking
- `validate_query()` - Query length/format
- `validate_columns_exist()` - Column existence

### 8. **Main API** (`api.py`)

**Class: `NL2VizPro`**
- `load_data()` - Load from any source
- `visualize()` - Main query→visualization
- `get_schema_summary()` - Schema info
- `get_data_info()` - Detailed data info
- `suggest_column()` - Typo correction
- `quick_stats()` - Summary statistics

**Function: `visualize()`**
- Convenience one-liner

### 9. **CLI** (`cli.py`)

**Command Options:**
```
nl2viz <query> <data> [--library] [--save] [--no-show] [--verbose]
```

## 🔄 Processing Pipeline Example

**Input:** 
```
Query: "show total sales by region"
Data:  sales.csv (100 rows, 5 columns)
```

**Step 1: Input Handler**
- Detect CSV format
- Load into DataFrame
- Validate (non-empty, readable)

**Step 2: Schema Analyzer**
- Region → categorical
- Sales → numeric
- Date → datetime
- Other columns → analyze

**Step 3: Intent Engine**
- Extract "bar" chart type
- Map "sales" → 'Sales' column
- Map "region" → 'Region' column
- Detect aggregation: 'sum'

**Step 4: Data Processor**
- Drop NaN rows
- Apply no filters
- Group by Region
- Aggregate: sum(Sales)
- Result: 4 rows (one per region)

**Step 5: Visualizer (Matplotlib)**
- Create bar chart
- X-axis: Region names
- Y-axis: Total sales
- Title: "show total sales by region"

**Step 6: Insight Engine**
- Detect top region
- Calculate total revenue
- Check for outliers
- Format insights

**Output:**
```
Figure: Bar chart
Insights:
  📈 Summary: 4 regions, 100 records
  ⭐ Top: Region=West, Sales=45000
  📉 Bottom: Region=East, Sales=12000
```

## 🎨 Design Patterns Used

1. **Pipeline Pattern** - Sequential processing stages
2. **Factory Pattern** - InputHandler format detection
3. **Strategy Pattern** - Different chart creators (matplotlib, seaborn, plotly)
4. **Template Method** - Visualizer base flow with library-specific implementations
5. **Decorator Pattern** - Method chaining in API (load_data().visualize())

## 🔒 Error Handling

**Validation Layers:**
1. File validation (exists, readable, format)
2. Data validation (non-empty, proper structure)
3. Column validation (exist, proper type)
4. Query validation (non-empty, reasonable length)

**Error Messages:**
- Clear, actionable error messages
- Suggestions for fixes (typo corrections, column suggestions)
- Graceful degradation (missing data handling)

## 📊 Data Flow Example

```
User Input
    ↓
CLI/API receives query + data
    ↓
NL2VizPro.visualize()
    ├─ InputHandler.load() → DataFrame
    ├─ SchemaAnalyzer.analyze() → Schema info
    ├─ IntentEngine.parse() → Intent dict
    ├─ DataProcessor.process() → Processed DataFrame
    ├─ Visualizer.create() → Figure object
    ├─ InsightEngine.generate() → Insights dict
    └─ Return {figure, insights, data, ...}
    ↓
Output to user
    ├─ Display chart (if show=True)
    ├─ Print insights (if show_insights=True)
    ├─ Save file (if save specified)
    └─ Return result dict
```

## 🚀 Performance Considerations

**Optimization Techniques:**
1. **Lazy loading** - Only analyze columns as needed
2. **Type inference caching** - Schema cached after first analysis
3. **Efficient filtering** - Early row elimination
4. **Smart sampling** - Auto-sample for >10K rows
5. **Library selection** - Fast matplotlib default, specialized seaborn/plotly for specific charts

**Time Complexity:**
- Schema analysis: O(n) - one pass through data
- Intent parsing: O(m * k) - m columns, k keywords
- Data processing: O(n) - one pass plus aggregation
- Visualization: O(n) - depends on library
- **Total:** O(n) per query

## 🔧 Extensibility

**Adding New Chart Types:**
```python
# 1. Add keyword to IntentEngine.CHART_KEYWORDS
# 2. Add _plot_newchart_matplotlib()
# 3. Add _plot_newchart_seaborn()
# 4. Add case to _create_plotly_chart()
```

**Adding New Data Formats:**
```python
# 1. Add extension to InputHandler.SUPPORTED_FORMATS
# 2. Add _load_newformat() method
# 3. Return DataFrame
```

**Adding New Aggregations:**
```python
# 1. Add keyword to IntentEngine.AGGREGATION_KEYWORDS
# 2. Add mapping to agg_map in DataProcessor._aggregate()
```

## 📈 Testing Strategy

**Unit Tests (Not included but recommended):**
- InputHandler: Test each format load
- SchemaAnalyzer: Test type detection
- IntentEngine: Test query parsing
- DataProcessor: Test aggregations/filters
- Visualizer: Test chart generation
- InsightEngine: Test insight generation

**Integration Tests:**
- End-to-end query→visualization
- Round-trip data consistency

**Example Test Case:**
```python
def test_sales_by_region():
    data = create_test_csv()
    result = visualize("show sales by region", data)
    
    assert result['intent']['chart_type'] == 'bar'
    assert result['intent']['x_column'] == 'Region'
    assert result['intent']['y_column'] == 'Sales'
    assert len(result['data']) > 0
    assert result['figure'] is not None
```

## 🎯 Key Design Decisions

1. **Modular Architecture** - Separates concerns, enables testing
2. **Pandas-centric** - Standard for data science, great ecosystem
3. **Multiple Viz Libraries** - Users choose their tool
4. **Fuzzy Matching** - Real-world data has typos/synonyms
5. **Auto-detection** - Works without explicit parameters
6. **Pipeline Pattern** - Clear data flow, easy to debug
7. **No pseudo-code** - All modules fully implemented

---

**This architecture supports production use with scalability, maintainability, and extensibility.**
