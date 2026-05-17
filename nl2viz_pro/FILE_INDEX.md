# 📂 NL2Viz Pro - Complete File Index

## Project Structure

```
nl2viz_pro/
│
├── 📘 Documentation
│   ├── README.md                    # Main documentation & API reference
│   ├── GETTING_STARTED.md          # Quick start guide & tutorials
│   ├── ARCHITECTURE.md             # System design & implementation details
│   ├── PROJECT_SUMMARY.md          # Project completion summary
│   └── FILE_INDEX.md              # This file
│
├── 🧠 Core Modules (core/)
│   ├── __init__.py                 # Core package exports
│   ├── input_handler.py            # Data loading & format detection
│   ├── schema_analyzer.py          # Column type detection & analysis
│   ├── intent_engine.py            # Natural language query parsing
│   ├── processor.py                # Data processing & aggregation
│   ├── visualizer.py               # Chart creation (matplotlib, seaborn, plotly)
│   └── insight_engine.py           # Insight generation & analysis
│
├── 🛠️ Utilities (utils/)
│   ├── __init__.py                 # Utils package exports
│   ├── fuzzy_match.py              # Fuzzy matching & column suggestions
│   └── validator.py                # Input validation utilities
│
├── 🔌 Connectors (connectors/)
│   └── __init__.py                 # Connectors package
│
├── 📚 Sample Data (samples/)
│   └── sales_data.csv              # Sample dataset for testing
│
├── 📦 Package Files
│   ├── __init__.py                 # Main package init
│   ├── api.py                      # Main API (NL2VizPro class & visualize function)
│   ├── cli.py                      # Command-line interface
│   ├── example.py                  # 7 complete working examples
│   ├── setup.py                    # Package installation setup
│   └── requirements.txt            # Python dependencies
```

## Core Module Reference

### 1. Core Modules

#### `core/input_handler.py` (183 lines)
**Purpose:** Auto-detect and load data from various sources

**Key Classes:**
- `InputHandler` - Main data loading interface

**Key Methods:**
- `load(data_source)` - Auto-detect format and load
- `_load_csv()`, `_load_excel()`, `_load_json()`, `_load_sqlite_file()`
- `_flatten_dataframe()` - Flatten nested JSON
- `validate_dataframe()` - Ensure data validity

**Supports:**
- CSV files
- Excel (.xlsx, .xls)
- JSON (flat and nested)
- SQLite databases
- Pandas DataFrames

---

#### `core/schema_analyzer.py` (208 lines)
**Purpose:** Analyze DataFrame schema and detect column types

**Key Classes:**
- `SchemaAnalyzer` - Schema analysis engine

**Key Methods:**
- `analyze(df)` - Full schema analysis
- `_analyze_column()` - Per-column type inference
- `_is_datetime_column()` - DateTime detection
- `get_*_columns()` - Get columns by type
- `convert_types()` - Type conversion
- `get_column_summary()` - Schema statistics

**Detects:**
- Numeric (Integer, Float)
- Categorical (String with low cardinality)
- DateTime (Various formats)
- Empty (All nulls)

---

#### `core/intent_engine.py` (320 lines)
**Purpose:** Parse natural language queries into visualization intent

**Key Classes:**
- `IntentEngine` - NLP query parser

**Key Methods:**
- `parse(query, available_columns)` - Main parser
- `_extract_chart_type()` - Chart type detection
- `_extract_columns()` - Column fuzzy matching
- `_extract_aggregation()` - Aggregation function
- `_extract_grouping()` - Group by clause
- `_extract_filters()` - Filter conditions
- `_suggest_chart_type()` - Auto-select chart
- `auto_detect_intent()` - Smart detection

**Extracts from Query:**
- Chart type (bar, line, pie, scatter, etc.)
- Column references
- Aggregation (sum, count, mean, etc.)
- Grouping
- Filters (>, <, =, in)
- Auto-detected when vague

---

#### `core/processor.py` (174 lines)
**Purpose:** Transform data according to intent

**Key Classes:**
- `DataProcessor` - Data transformation pipeline

**Key Methods:**
- `process(df, intent)` - Full processing pipeline
- `_handle_missing_values()` - NaN handling
- `_apply_filters()` - WHERE clause execution
- `_aggregate()` - GROUP BY + aggregation
- `prepare_for_visualization()` - Column selection
- `handle_large_dataset()` - Sampling support
- `get_data_summary()` - Data statistics

**Capabilities:**
- Handle missing values
- Apply filters
- Aggregate & group
- Prepare for visualization
- Auto-sampling for large datasets

---

#### `core/visualizer.py` (334 lines)
**Purpose:** Create charts using multiple libraries

**Key Classes:**
- `Visualizer` - Multi-library chart creator

**Key Methods:**
- `create(df, chart_type, ...)` - Main entry point
- `_create_matplotlib_chart()` - Matplotlib wrapper
- `_create_seaborn_chart()` - Seaborn wrapper
- `_create_plotly_chart()` - Plotly wrapper
- `_plot_*_*library*()` - Individual chart types
- `show()` - Display figure
- `save()` - Export to file

**Supported Charts:**
- Bar, Line, Pie, Histogram, Scatter, Box
- Heatmap, Violin, Area, Bubble, Pairplot

**Supported Libraries:**
- Matplotlib (static, publication-quality)
- Seaborn (statistical, advanced)
- Plotly (interactive, web-ready)

---

#### `core/insight_engine.py` (289 lines)
**Purpose:** Generate insights from data

**Key Classes:**
- `InsightEngine` - Insight generation engine

**Key Methods:**
- `generate_insights(df, schema, intent)` - Full analysis
- `_generate_summary()` - Basic statistics
- `_detect_trends()` - Time-based trends
- `_detect_correlations()` - Correlation analysis
- `_detect_outliers()` - Outlier detection
- `_get_top_bottom()` - Extreme values
- `_analyze_distributions()` - Distribution analysis
- `format_insights()` - Pretty formatting

**Generates:**
- Summary statistics
- Trends (upward/downward)
- Correlations (strong relationships)
- Outliers (IQR-based)
- Top/bottom values
- Distribution shape

### 2. Utility Modules

#### `utils/fuzzy_match.py` (85 lines)
**Purpose:** Fuzzy matching for column names and typo correction

**Key Functions:**
- `fuzzy_match_column()` - Find best column match
- `fuzzy_match_multiple()` - Match multiple columns
- `column_similarity()` - Similarity ratio
- `suggest_columns()` - Top N suggestions
- `get_synonyms()` - Get column synonyms

**Features:**
- Difflib-based fuzzy matching
- Built-in synonym dictionary
- Typo correction
- Similarity scoring

---

#### `utils/validator.py` (74 lines)
**Purpose:** Input validation utilities

**Key Functions:**
- `validate_file_path()` - File existence & access
- `validate_file_extension()` - Format validation
- `validate_query()` - Query format validation
- `validate_columns_exist()` - Column existence
- `validate_chart_type()` - Chart type validation

**Validates:**
- File paths
- File formats
- Query strings
- Column names
- Chart types

### 3. Main API

#### `api.py` (215 lines)
**Purpose:** Main API interface

**Key Classes:**
- `NL2VizPro` - Main visualization class

**Key Methods:**
- `load_data(data_source)` - Load data
- `visualize(query, ...)` - Main entry point
- `get_columns()` - List columns
- `suggest_column()` - Typo correction
- `get_data_info()` - Data information
- `get_schema_summary()` - Schema info
- `quick_stats()` - Summary statistics
- `set_style()` - Configure style

**Functions:**
- `visualize()` - Convenience one-liner

#### `cli.py` (74 lines)
**Purpose:** Command-line interface

**Usage:**
```bash
nl2viz <query> <data_path> [options]
nl2viz "show sales by region" data.csv
nl2viz "correlation heatmap" data.xlsx --library plotly --save output.html
```

### 4. Examples & Documentation

#### `example.py` (305 lines)
**Purpose:** Complete working examples

**Includes 7 Examples:**
1. Basic usage with CSV
2. Load once, query multiple times
3. Pandas DataFrame input
4. Different visualization libraries
5. Advanced natural language queries
6. Schema inspection
7. JSON data handling

#### Documentation Files

| File | Lines | Purpose |
|------|-------|---------|
| README.md | 350 | Feature overview, API reference, quick start |
| GETTING_STARTED.md | 350 | Tutorials, common tasks, troubleshooting |
| ARCHITECTURE.md | 400 | System design, module breakdown, patterns |
| PROJECT_SUMMARY.md | 250 | Completion summary, statistics, highlights |
| setup.py | 50 | Package installation configuration |
| requirements.txt | 7 | Python dependencies |

## File Usage Guide

### For Quick Start
1. Start with: **README.md**
2. Try examples: **example.py**
3. Run CLI: **cli.py**

### For Understanding Design
1. Read: **ARCHITECTURE.md**
2. Study: **core/intent_engine.py**
3. Review: **core/processor.py**

### For API Development
1. Import from: **api.py**
2. Use: `NL2VizPro` or `visualize()`
3. Check: **GETTING_STARTED.md** for examples

### For Extending Features
1. Study: **ARCHITECTURE.md** (Extensibility section)
2. Review: Relevant core module
3. Add: New functionality following patterns

### For Data Work
1. Use: `InputHandler` (core/input_handler.py)
2. Analyze: `SchemaAnalyzer` (core/schema_analyzer.py)
3. Process: `DataProcessor` (core/processor.py)

## Quick Reference

### Import Examples

```python
# Main API
from nl2viz_pro import visualize, NL2VizPro

# Core modules
from nl2viz_pro.core import InputHandler, SchemaAnalyzer, IntentEngine

# Utils
from nl2viz_pro.utils import fuzzy_match_column, validate_file_path
```

### Common Tasks

| Task | File | Method |
|------|------|--------|
| Load data | api.py | `NL2VizPro.load_data()` |
| Create chart | api.py | `NL2VizPro.visualize()` |
| Parse query | core/intent_engine.py | `IntentEngine.parse()` |
| Generate insights | core/insight_engine.py | `InsightEngine.generate_insights()` |
| Find column match | utils/fuzzy_match.py | `fuzzy_match_column()` |

## Statistics

| Metric | Value |
|--------|-------|
| Total files | 21 |
| Total lines of code | 2,081 |
| Core modules | 6 |
| Utility modules | 2 |
| Documentation files | 6 |
| Classes | 7 |
| Methods/Functions | 90+ |
| Supported chart types | 12 |
| Supported data formats | 5 |
| Visualization libraries | 3 |

## Navigation Map

```
User Input
    ↓
README.md (Learn what it does)
    ↓
GETTING_STARTED.md (Learn how to use)
    ↓
example.py (See it in action)
    ↓
api.py (Use the library)
    ↓
ARCHITECTURE.md (Understand the design)
    ↓
core/* (Deep dive into modules)
```

---

**For questions or exploration, this file provides a complete roadmap of the NL2Viz Pro project.**
