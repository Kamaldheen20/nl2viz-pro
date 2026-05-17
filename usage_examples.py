"""
NL2Viz Pro - Easy Usage Examples
How to use the multi-dataset generator with different purposes
"""

from multi_dataset_generator import create_analysis, DatasetConfig, FolderManager

# ============================================================================
# QUICK START EXAMPLES
# ============================================================================

print("\n" + "=" * 80)
print("NL2VIZ PRO - MULTI-DATASET GENERATOR - USAGE EXAMPLES")
print("=" * 80)

# ============================================================================
# EXAMPLE 1: Generate charts with default sales dataset
# ============================================================================
print("\n" + "=" * 80)
print("EXAMPLE 1: Default Sales Dataset")
print("=" * 80)

create_analysis(
    dataset_key='sales',
    purpose='Monthly Sales Report'
)

# ============================================================================
# EXAMPLE 2: Use same dataset with different purpose
# ============================================================================
print("\n" + "=" * 80)
print("EXAMPLE 2: Same Dataset - Different Purpose")
print("=" * 80)

create_analysis(
    dataset_key='sales',
    purpose='Regional Performance Analysis'
)

# ============================================================================
# EXAMPLE 3: Using a custom CSV file
# ============================================================================
print("\n" + "=" * 80)
print("EXAMPLE 3: Custom CSV File")
print("=" * 80)

# Uncomment and modify the path to your CSV file
# create_analysis(
#     custom_file='path/to/your_data.csv',
#     custom_purpose='Q2 Marketing Analytics'
# )

# ============================================================================
# EXAMPLE 4: Add a new dataset to the configuration
# ============================================================================
print("\n" + "=" * 80)
print("EXAMPLE 4: Adding New Datasets")
print("=" * 80)

# Add a custom dataset configuration
DatasetConfig.add_dataset(
    key='marketing',
    file_path='samples/sales_data.csv',  # Replace with your actual file
    purpose='Marketing Performance',
    description='Marketing campaign metrics and ROI',
    numeric_cols=['Sales', 'Quantity', 'Profit'],
    categorical_cols=['Region', 'Product'],
    date_col='Date'
)

# Now use the newly added dataset
create_analysis(
    dataset_key='marketing',
    purpose='Q1 Marketing Campaign Analysis'
)

# ============================================================================
# EXAMPLE 5: Generate charts for multiple purposes from same dataset
# ============================================================================
print("\n" + "=" * 80)
print("EXAMPLE 5: Batch Analysis - Multiple Purposes")
print("=" * 80)

purposes = [
    'Sales Dashboard Q1',
    'Regional Performance Metrics',
    'Product Profitability Analysis',
    'Executive Summary Report'
]

for purpose in purposes:
    print(f"\n📊 Generating: {purpose}")
    create_analysis(
        dataset_key='sales',
        purpose=purpose
    )

# ============================================================================
# EXAMPLE 6: View folder structure and available outputs
# ============================================================================
print("\n" + "=" * 80)
print("EXAMPLE 6: Check Generated Folders")
print("=" * 80)

folder_manager = FolderManager()
purpose_folders = folder_manager.get_purpose_folders()

print(f"\n📁 Generated Purpose Folders:")
for folder in purpose_folders:
    print(f"   ├── {folder}/")

# ============================================================================
# CONFIGURATION GUIDE
# ============================================================================

print("\n" + "=" * 80)
print("HOW TO CONFIGURE YOUR OWN DATASETS")
print("=" * 80)

config_guide = """
1. DEFINE A NEW DATASET
   DatasetConfig.add_dataset(
       key='unique_key',                    # Identifier for the dataset
       file_path='path/to/data.csv',       # CSV file location
       purpose='Dataset Purpose',           # Primary purpose
       description='Description',           # Dataset description
       numeric_cols=['col1', 'col2'],      # Numeric columns to analyze
       categorical_cols=['cat1', 'cat2'],  # Categorical columns
       date_col='date_column'              # Date column (if exists)
   )

2. USE THE DATASET
   create_analysis(
       dataset_key='unique_key',
       purpose='Custom Purpose Name'
   )

3. USE A CUSTOM FILE DIRECTLY
   create_analysis(
       custom_file='path/to/data.csv',
       custom_purpose='Analysis Purpose'
   )

4. FOLDER STRUCTURE CREATED
   analysis_outputs/
   └── purpose_name/
       └── dataset_timestamp/
           ├── 01_bar_by_category.png
           ├── 02_line_trend.png
           ├── 03_pie_distribution.png
           ├── 04_histogram_distribution.png
           ├── 05_scatter_relationship.png
           ├── 06_boxplot_analysis.png
           ├── 07_violin_distribution.png
           ├── 08_heatmap_correlation.png
           ├── 09_area_cumulative.png
           ├── 10_dashboard_summary.png
           └── metadata.txt
"""

print(config_guide)

# ============================================================================
# PRACTICAL EXAMPLES FOR DIFFERENT BUSINESS PURPOSES
# ============================================================================

print("\n" + "=" * 80)
print("PRACTICAL EXAMPLES FOR YOUR WORK")
print("=" * 80)

examples = {
    'Financial Analysis': 'Budget vs Actual Performance Analysis',
    'Sales Performance': 'Monthly Sales Forecast Review',
    'Marketing Analytics': 'Campaign ROI and Engagement Metrics',
    'HR Analytics': 'Employee Performance and Retention Analysis',
    'Operations': 'Process Efficiency and Cost Analysis',
    'Customer Analytics': 'Customer Behavior and Segmentation',
    'Product Analysis': 'Product Performance and Feature Usage',
    'Quality Assurance': 'Defect Analysis and Process Quality'
}

print("\nExample purposes you can use:")
for category, purpose in examples.items():
    print(f"   • {category}")
    print(f"     → {purpose}")

print("\n" + "=" * 80)
print("✅ Ready to analyze your data!")
print("=" * 80)
