# 📊 Multi-Dataset Chart Generator - Complete Guide

## Overview

The **Multi-Dataset Chart Generator** allows you to:
✅ Use different CSV datasets
✅ Automatically create folders based on purpose
✅ Generate 10 types of charts automatically
✅ Organize outputs by purpose and date
✅ Track multiple analyses in one system

---

## Quick Start

### Basic Usage

```python
from multi_dataset_generator import create_analysis

# Generate charts with a purpose
create_analysis(
    dataset_key='sales',
    purpose='Q1 2023 Sales Report'
)
```

### Using Your Own CSV File

```python
create_analysis(
    custom_file='path/to/your_data.csv',
    custom_purpose='Your Analysis Purpose'
)
```

---

## Folder Structure

When you run `create_analysis()`, the system automatically creates:

```
analysis_outputs/
├── sales_analysis/                          # Purpose folder
│   ├── sales_sales_20260510_120000/        # Dataset + Timestamp
│   │   ├── 01_bar_by_category.png
│   │   ├── 02_line_trend.png
│   │   ├── 03_pie_distribution.png
│   │   ├── 04_histogram_distribution.png
│   │   ├── 05_scatter_relationship.png
│   │   ├── 06_boxplot_analysis.png
│   │   ├── 07_violin_distribution.png
│   │   ├── 08_heatmap_correlation.png
│   │   ├── 09_area_cumulative.png
│   │   ├── 10_dashboard_summary.png
│   │   └── metadata.txt
│   │
│   └── sales_sales_20260510_130000/        # Another timestamp
│       └── (all charts again)
│
├── regional_performance/
│   └── sales_sales_20260510_140000/
│       └── (all charts)
│
└── product_analysis/
    └── sales_sales_20260510_150000/
        └── (all charts)
```

**Key Features:**
- ✅ **Purpose-based folders** - Organized by analysis purpose
- ✅ **Timestamped subfolders** - Keep multiple analyses separate
- ✅ **Automatic metadata** - Each analysis has metadata.txt
- ✅ **No overwrites** - Each run creates a new timestamped folder

---

## Adding Your Own Datasets

### Step 1: Prepare Your CSV File
```
your_data.csv
├── Column1: Numeric (sales, revenue, etc.)
├── Column2: Numeric (quantity, units, etc.)
├── Column3: Categorical (region, product, etc.)
└── Column4: Date (optional)
```

### Step 2: Add Dataset Configuration
```python
from multi_dataset_generator import DatasetConfig

DatasetConfig.add_dataset(
    key='my_dataset',                    # Unique identifier
    file_path='data/my_data.csv',       # Path to your CSV
    purpose='My Analysis',               # Default purpose
    description='Description of data',   # What the data contains
    numeric_cols=['Sales', 'Profit'],   # Numeric columns to analyze
    categorical_cols=['Region', 'Product'],  # Categorical columns
    date_col='Date'                     # Date column (optional)
)
```

### Step 3: Use the Dataset
```python
create_analysis(
    dataset_key='my_dataset',
    purpose='Q2 Analysis'
)
```

---

## Advanced Usage

### Multiple Analyses from Same Dataset

```python
# Batch process with different purposes
purposes = [
    'Executive Dashboard',
    'Regional Analysis',
    'Product Performance',
    'Customer Insights'
]

for purpose in purposes:
    create_analysis(
        dataset_key='sales',
        purpose=purpose
    )
```

### Working with Multiple Datasets

```python
# Add multiple datasets
DatasetConfig.add_dataset('dataset1', 'file1.csv', 'Purpose1', ...)
DatasetConfig.add_dataset('dataset2', 'file2.csv', 'Purpose2', ...)

# Process each
create_analysis(dataset_key='dataset1', purpose='Q1 Report')
create_analysis(dataset_key='dataset2', purpose='Q1 Report')
```

### Direct CSV Analysis

```python
# No need to add config - analyze directly
create_analysis(
    custom_file='new_data.csv',
    custom_purpose='Quick Analysis'
)
```

---

## Charts Generated (10 Types)

### 1. **Bar Charts** - Categorical comparisons
- Distribution by category
- Totals, averages, or counts
- Best for: Rankings, comparisons

### 2. **Line Charts** - Trends over time
- Time series visualization
- Trend lines and patterns
- Best for: Monitoring trends

### 3. **Pie Charts** - Proportions
- Market share, percentage distribution
- Category breakdown
- Best for: Part-to-whole relationships

### 4. **Histograms** - Distributions
- Frequency distributions
- Mean and median lines
- Best for: Understanding data spread

### 5. **Scatter Plots** - Relationships
- Variable correlations
- Outlier detection
- Best for: Finding relationships

### 6. **Box Plots** - Statistical summary
- Quartiles and outliers
- Distribution comparison
- Best for: Statistical analysis

### 7. **Violin Plots** - Distribution details
- Probability density
- Multiple distributions
- Best for: Detailed distribution analysis

### 8. **Heatmaps** - Correlations
- Variable correlations matrix
- Color-coded relationships
- Best for: Finding patterns

### 9. **Area Charts** - Cumulative trends
- Cumulative values over time
- Stacked areas
- Best for: Cumulative analysis

### 10. **Dashboards** - Summary overview
- 4-panel overview
- Multiple metrics at once
- Best for: Executive summaries

---

## Real-World Examples

### Example 1: Sales Analysis
```python
create_analysis(
    dataset_key='sales',
    purpose='Q1 2023 Sales Performance'
)
# Creates: analysis_outputs/q1_2023_sales_performance/...
```

### Example 2: Marketing Campaign
```python
create_analysis(
    custom_file='campaigns/campaign_data.csv',
    custom_purpose='Campaign ROI Analysis'
)
# Creates: analysis_outputs/campaign_roi_analysis/...
```

### Example 3: HR Metrics
```python
DatasetConfig.add_dataset(
    key='hr_data',
    file_path='hr/employee_data.csv',
    purpose='HR Analytics',
    description='Employee performance and retention',
    numeric_cols=['Salary', 'Performance_Score', 'Tenure'],
    categorical_cols=['Department', 'Role', 'Status'],
    date_col='Start_Date'
)

create_analysis(
    dataset_key='hr_data',
    purpose='Q2 HR Report'
)
```

### Example 4: Monthly Review
```python
# Generate reports for all months
months = ['January', 'February', 'March', 'April', 'May', 'June']

for month in months:
    create_analysis(
        dataset_key='sales',
        purpose=f'{month} 2023 Review'
    )
```

---

## Metadata File

Each analysis creates a `metadata.txt` file:

```
ANALYSIS METADATA
==================================================
dataset: sales
purpose: Q1 2023 Sales Performance
created: 2026-05-10T12:30:45.123456
rows: 200
columns: ['Date', 'Region', 'Product', 'Sales', 'Quantity', 'Profit']
shape: 200 × 6
```

---

## CSV Format Requirements

### Required Columns
- **At least 1 numeric column** (Sales, Revenue, Units, etc.)
- **At least 1 categorical column** (Region, Product, Category, etc.)

### Optional Columns
- **Date column** for trend analysis
- **Multiple numeric columns** for correlation analysis

### Example Valid CSV
```csv
Date,Region,Product,Sales,Quantity,Profit
2023-01-01,East,Product A,5000,50,1000
2023-01-02,West,Product B,6000,60,1200
2023-01-03,North,Product A,5500,55,1100
```

---

## Tips & Best Practices

### 1. Purpose Naming
✅ Good: "Q1 Sales Report", "Monthly Review", "Regional Analysis"
❌ Bad: "analysis", "report", "data"

### 2. Dataset Organization
✅ Keep CSVs in organized folders: `data/sales/`, `data/marketing/`
✅ Use descriptive filenames: `sales_2023.csv`, `campaign_results.csv`

### 3. Batch Processing
✅ Use loops for multiple purposes/datasets
✅ Add timestamps for easy identification

### 4. Performance
✅ Works best with 100-10,000 rows
⚠️ May be slow with 50,000+ rows
ℹ️ Each analysis takes 5-20 seconds

---

## Troubleshooting

### Error: "File not found"
```python
# Check file path exists
import os
os.path.exists('path/to/file.csv')
```

### Error: "No numeric columns found"
```python
# Check column names and types
import pandas as pd
df = pd.read_csv('your_file.csv')
df.dtypes
```

### Error: "No categorical columns found"
```python
# Ensure at least one non-numeric column
# Convert if needed: df['col'] = df['col'].astype('str')
```

---

## Code Reference

### Main Function
```python
create_analysis(
    dataset_key=None,        # Key from DatasetConfig
    purpose=None,            # Custom purpose name
    custom_file=None,        # Path to custom CSV
    custom_purpose=None      # Purpose for custom file
)
```

### Add Dataset
```python
DatasetConfig.add_dataset(
    key,                     # Unique identifier
    file_path,              # CSV file location
    purpose,                # Primary purpose
    description,            # Dataset description
    numeric_cols,           # List of numeric columns
    categorical_cols,       # List of categorical columns
    date_col=None           # Optional date column
)
```

### Folder Manager
```python
from multi_dataset_generator import FolderManager

folder_mgr = FolderManager('base_directory')
output_dir = folder_mgr.create_purpose_folder(purpose, dataset_name)
purpose_folders = folder_mgr.get_purpose_folders()
```

---

## Complete Working Example

```python
from multi_dataset_generator import create_analysis, DatasetConfig

# 1. Add your dataset
DatasetConfig.add_dataset(
    key='my_project',
    file_path='data/project_metrics.csv',
    purpose='Project Metrics',
    description='Monthly project performance data',
    numeric_cols=['Revenue', 'Cost', 'Hours'],
    categorical_cols=['Project', 'Status']
)

# 2. Generate analyses
for quarter in ['Q1', 'Q2', 'Q3', 'Q4']:
    create_analysis(
        dataset_key='my_project',
        purpose=f'{quarter} 2023 Analysis'
    )

# 3. View outputs
folder_manager = FolderManager()
folders = folder_manager.get_purpose_folders()
print(f"Created {len(folders)} analysis folders")
```

---

## Summary

| Feature | Benefit |
|---------|---------|
| **Multi-Dataset Support** | Analyze different data sources |
| **Purpose-Based Organization** | Easy to find analyses |
| **Automatic Folder Creation** | No manual setup needed |
| **10 Chart Types** | Comprehensive visualization |
| **Timestamped Outputs** | Track analysis history |
| **Metadata Tracking** | Document what was analyzed |
| **Batch Processing** | Analyze multiple purposes at once |
| **No Overwrites** | Keep all analyses safe |

---

## Next Steps

1. ✅ Prepare your CSV file
2. ✅ Add it to DatasetConfig
3. ✅ Run `create_analysis()` with your purpose
4. ✅ Open generated charts in `analysis_outputs/`
5. ✅ Share or use in reports

---

**Happy analyzing! 🎉**

*NL2Viz Pro - Multi-Dataset Chart Generator*
*v1.0 - May 2026*
