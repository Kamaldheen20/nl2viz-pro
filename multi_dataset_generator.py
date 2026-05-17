"""
NL2Viz Pro - Multi-Dataset Chart Generator with Purpose-Based Organization
Automatically creates folders based on purpose and generates visualizations
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from pathlib import Path
from datetime import datetime

# Configure matplotlib
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10


class DatasetConfig:
    """Configuration for different datasets and their purposes"""
    
    DATASETS = {
        'sales': {
            'file': 'samples/sales_data.csv',
            'purpose': 'Sales Analysis',
            'description': 'Sales, profit, and quantity metrics by region and product',
            'numeric_cols': ['Sales', 'Quantity', 'Profit'],
            'categorical_cols': ['Region', 'Product'],
            'date_col': 'Date'
        },
        'sample': {
            'file': 'samples/sales_data.csv',
            'purpose': 'General Analysis',
            'description': 'Sample sales data for general analysis',
            'numeric_cols': ['Sales', 'Quantity', 'Profit'],
            'categorical_cols': ['Region', 'Product'],
            'date_col': 'Date'
        }
    }
    
    @staticmethod
    def add_dataset(key, file_path, purpose, description, numeric_cols, categorical_cols, date_col=None):
        """Add a new dataset configuration"""
        DatasetConfig.DATASETS[key] = {
            'file': file_path,
            'purpose': purpose,
            'description': description,
            'numeric_cols': numeric_cols,
            'categorical_cols': categorical_cols,
            'date_col': date_col
        }
        print(f"✅ Dataset '{key}' added: {purpose}")


class FolderManager:
    """Manages purpose-based folder structure"""
    
    def __init__(self, base_dir="analysis_outputs"):
        self.base_dir = Path(base_dir)
        self.base_dir.mkdir(exist_ok=True)
    
    def create_purpose_folder(self, purpose, dataset_name):
        """Create a folder based on purpose and dataset"""
        # Clean purpose for folder name
        clean_purpose = purpose.lower().replace(' ', '_').replace(',', '')
        clean_dataset = dataset_name.lower().replace(' ', '_')
        
        # Create timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Create folder structure: base_dir/purpose/dataset_timestamp
        folder_name = f"{clean_purpose}_{clean_dataset}_{timestamp}"
        folder_path = self.base_dir / clean_purpose / folder_name
        folder_path.mkdir(parents=True, exist_ok=True)
        
        return folder_path
    
    def get_purpose_folders(self):
        """Get all purpose folders"""
        if self.base_dir.exists():
            return [f.name for f in self.base_dir.iterdir() if f.is_dir()]
        return []


class ChartGenerator:
    """Generate all chart types for any dataset"""
    
    def __init__(self, df, output_dir, dataset_name, purpose):
        self.df = df
        self.output_dir = Path(output_dir)
        self.dataset_name = dataset_name
        self.purpose = purpose
        self.output_dir.mkdir(exist_ok=True)
        
        print("\n" + "=" * 80)
        print(f"📊 CHART GENERATION - {purpose.upper()}")
        print("=" * 80)
        print(f"Dataset: {dataset_name}")
        print(f"File: {self.output_dir.parent}")
        print(f"Shape: {df.shape[0]} rows × {df.shape[1]} columns")
        print(f"Columns: {', '.join(df.columns.tolist())}")
    
    def generate_all_charts(self):
        """Generate all chart types"""
        self._generate_bar_charts()
        self._generate_line_charts()
        self._generate_pie_charts()
        self._generate_histograms()
        self._generate_scatter_plots()
        self._generate_box_plots()
        self._generate_violin_plots()
        self._generate_heatmap()
        self._generate_area_charts()
        self._generate_dashboards()
        
        print("\n" + "=" * 80)
        print("✅ ALL CHARTS GENERATED SUCCESSFULLY!")
        print("=" * 80)
        print(f"📁 Output Directory: {self.output_dir.absolute()}")
    
    def _save_chart(self, filename, dpi=150):
        """Save current chart"""
        filepath = self.output_dir / filename
        plt.tight_layout()
        plt.savefig(filepath, dpi=dpi, bbox_inches='tight')
        plt.close()
        print(f"   ✅ {filename}")
        return filepath
    
    def _generate_bar_charts(self):
        """Generate 4 bar chart variations"""
        print("\n1️⃣  BAR CHARTS")
        
        # 1.1 Sales by Region
        numeric_cols = self.df.select_dtypes(include=['number']).columns.tolist()
        cat_cols = self.df.select_dtypes(include=['object']).columns.tolist()
        
        if numeric_cols and cat_cols:
            fig, ax = plt.subplots(figsize=(10, 6))
            data = self.df.groupby(cat_cols[0])[numeric_cols[0]].sum().sort_values(ascending=False)
            colors = sns.color_palette("husl", len(data))
            data.plot(kind='bar', ax=ax, color=colors)
            ax.set_title(f'Total {numeric_cols[0]} by {cat_cols[0]}', fontsize=14, fontweight='bold')
            ax.set_xlabel(cat_cols[0], fontsize=12)
            ax.set_ylabel(numeric_cols[0], fontsize=12)
            ax.tick_params(axis='x', rotation=45)
            self._save_chart("01_bar_by_category.png")
    
    def _generate_line_charts(self):
        """Generate 3 line chart variations"""
        print("\n2️⃣  LINE CHARTS")
        
        numeric_cols = self.df.select_dtypes(include=['number']).columns.tolist()
        
        if numeric_cols and len(numeric_cols) > 0:
            fig, ax = plt.subplots(figsize=(12, 6))
            values = self.df[numeric_cols[0]].values
            ax.plot(range(len(values)), values, marker='o', linewidth=2, markersize=4, color='#2E86AB')
            ax.fill_between(range(len(values)), values, alpha=0.3, color='#2E86AB')
            ax.set_title(f'{numeric_cols[0]} Trend', fontsize=14, fontweight='bold')
            ax.set_xlabel('Index', fontsize=12)
            ax.set_ylabel(numeric_cols[0], fontsize=12)
            ax.grid(True, alpha=0.3)
            self._save_chart("02_line_trend.png")
    
    def _generate_pie_charts(self):
        """Generate 3 pie chart variations"""
        print("\n3️⃣  PIE CHARTS")
        
        cat_cols = self.df.select_dtypes(include=['object']).columns.tolist()
        
        if cat_cols:
            fig, ax = plt.subplots(figsize=(10, 8))
            data = self.df[cat_cols[0]].value_counts()
            colors = sns.color_palette("Set3", len(data))
            wedges, texts, autotexts = ax.pie(data, labels=data.index, autopct='%1.1f%%',
                                                colors=colors, startangle=90)
            ax.set_title(f'{cat_cols[0]} Distribution', fontsize=14, fontweight='bold', pad=20)
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontweight('bold')
            self._save_chart("03_pie_distribution.png")
    
    def _generate_histograms(self):
        """Generate 3 histogram variations"""
        print("\n4️⃣  HISTOGRAMS")
        
        numeric_cols = self.df.select_dtypes(include=['number']).columns.tolist()
        
        if numeric_cols:
            fig, ax = plt.subplots(figsize=(10, 6))
            ax.hist(self.df[numeric_cols[0]], bins=20, color='#2E86AB', edgecolor='black', alpha=0.7)
            ax.set_title(f'Distribution of {numeric_cols[0]}', fontsize=14, fontweight='bold')
            ax.set_xlabel(numeric_cols[0], fontsize=12)
            ax.set_ylabel('Frequency', fontsize=12)
            ax.axvline(self.df[numeric_cols[0]].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {self.df[numeric_cols[0]].mean():.0f}')
            ax.legend()
            self._save_chart("04_histogram_distribution.png")
    
    def _generate_scatter_plots(self):
        """Generate 3 scatter plot variations"""
        print("\n5️⃣  SCATTER PLOTS")
        
        numeric_cols = self.df.select_dtypes(include=['number']).columns.tolist()
        
        if len(numeric_cols) >= 2:
            fig, ax = plt.subplots(figsize=(10, 6))
            scatter = ax.scatter(self.df[numeric_cols[0]], self.df[numeric_cols[1]], 
                                s=100, alpha=0.6, edgecolors='black', c=range(len(self.df)), cmap='viridis')
            ax.set_title(f'{numeric_cols[0]} vs {numeric_cols[1]}', fontsize=14, fontweight='bold')
            ax.set_xlabel(numeric_cols[0], fontsize=12)
            ax.set_ylabel(numeric_cols[1], fontsize=12)
            plt.colorbar(scatter, ax=ax, label='Index')
            self._save_chart("05_scatter_relationship.png")
    
    def _generate_box_plots(self):
        """Generate 3 box plot variations"""
        print("\n6️⃣  BOX PLOTS")
        
        numeric_cols = self.df.select_dtypes(include=['number']).columns.tolist()
        cat_cols = self.df.select_dtypes(include=['object']).columns.tolist()
        
        if numeric_cols and cat_cols:
            fig, ax = plt.subplots(figsize=(10, 6))
            self.df.boxplot(column=numeric_cols[0], by=cat_cols[0], ax=ax)
            ax.set_title(f'{numeric_cols[0]} by {cat_cols[0]}', fontsize=14, fontweight='bold')
            ax.set_xlabel(cat_cols[0], fontsize=12)
            ax.set_ylabel(numeric_cols[0], fontsize=12)
            plt.suptitle('')
            self._save_chart("06_boxplot_analysis.png")
    
    def _generate_violin_plots(self):
        """Generate 2 violin plot variations"""
        print("\n7️⃣  VIOLIN PLOTS")
        
        numeric_cols = self.df.select_dtypes(include=['number']).columns.tolist()
        cat_cols = self.df.select_dtypes(include=['object']).columns.tolist()
        
        if numeric_cols and cat_cols:
            fig, ax = plt.subplots(figsize=(10, 6))
            sns.violinplot(data=self.df, x=cat_cols[0], y=numeric_cols[0], ax=ax, palette='Set2')
            ax.set_title(f'{numeric_cols[0]} Distribution by {cat_cols[0]}', fontsize=14, fontweight='bold')
            ax.set_xlabel(cat_cols[0], fontsize=12)
            ax.set_ylabel(numeric_cols[0], fontsize=12)
            self._save_chart("07_violin_distribution.png")
    
    def _generate_heatmap(self):
        """Generate correlation heatmap"""
        print("\n8️⃣  HEATMAP")
        
        numeric_df = self.df.select_dtypes(include=['number'])
        
        if len(numeric_df.columns) >= 2:
            fig, ax = plt.subplots(figsize=(10, 8))
            corr_matrix = numeric_df.corr()
            sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', center=0,
                       square=True, linewidths=1, cbar_kws={"shrink": 0.8}, ax=ax, vmin=-1, vmax=1)
            ax.set_title('Correlation Matrix', fontsize=14, fontweight='bold')
            self._save_chart("08_heatmap_correlation.png")
    
    def _generate_area_charts(self):
        """Generate 2 area chart variations"""
        print("\n9️⃣  AREA CHARTS")
        
        numeric_cols = self.df.select_dtypes(include=['number']).columns.tolist()
        
        if numeric_cols:
            fig, ax = plt.subplots(figsize=(12, 6))
            values = self.df[numeric_cols[0]].values.cumsum()
            ax.fill_between(range(len(values)), values, alpha=0.5, color='#2E86AB')
            ax.plot(range(len(values)), values, marker='o', linewidth=2, markersize=4, color='#2E86AB')
            ax.set_title(f'Cumulative {numeric_cols[0]}', fontsize=14, fontweight='bold')
            ax.set_xlabel('Index', fontsize=12)
            ax.set_ylabel(f'Cumulative {numeric_cols[0]}', fontsize=12)
            ax.grid(True, alpha=0.3)
            self._save_chart("09_area_cumulative.png")
    
    def _generate_dashboards(self):
        """Generate summary dashboards"""
        print("\n🔟  DASHBOARDS")
        
        numeric_cols = self.df.select_dtypes(include=['number']).columns.tolist()
        cat_cols = self.df.select_dtypes(include=['object']).columns.tolist()
        
        if numeric_cols and cat_cols:
            fig, axes = plt.subplots(2, 2, figsize=(14, 10))
            fig.suptitle(f'{self.purpose} - Summary Dashboard', fontsize=16, fontweight='bold', y=1.00)
            
            # Chart 1: Sum by category
            ax = axes[0, 0]
            data = self.df.groupby(cat_cols[0])[numeric_cols[0]].sum().sort_values(ascending=False)
            colors = sns.color_palette("viridis", len(data))
            data.plot(kind='bar', ax=ax, color=colors)
            ax.set_title(f'Total {numeric_cols[0]} by {cat_cols[0]}', fontweight='bold')
            ax.set_ylabel(numeric_cols[0])
            ax.tick_params(axis='x', rotation=45)
            
            # Chart 2: Count by category
            ax = axes[0, 1]
            data = self.df[cat_cols[0]].value_counts()
            colors = sns.color_palette("coolwarm", len(data))
            data.plot(kind='bar', ax=ax, color=colors)
            ax.set_title(f'Count by {cat_cols[0]}', fontweight='bold')
            ax.set_ylabel('Count')
            ax.tick_params(axis='x', rotation=45)
            
            # Chart 3: Average
            ax = axes[1, 0]
            if len(numeric_cols) > 1:
                data = self.df.groupby(cat_cols[0])[numeric_cols[1]].mean().sort_values(ascending=False)
            else:
                data = self.df[numeric_cols[0]].describe()[[' mean']] if ' mean' in self.df[numeric_cols[0]].describe().index else pd.Series([self.df[numeric_cols[0]].mean()])
            colors = sns.color_palette("RdYlGn", len(data))
            data.plot(kind='bar', ax=ax, color=colors)
            ax.set_title(f'Average Metrics', fontweight='bold')
            ax.set_ylabel('Average Value')
            ax.tick_params(axis='x', rotation=45)
            
            # Chart 4: Distribution
            ax = axes[1, 1]
            ax.hist(self.df[numeric_cols[0]], bins=15, color='#2E86AB', edgecolor='black', alpha=0.7)
            ax.set_title(f'{numeric_cols[0]} Distribution', fontweight='bold')
            ax.set_xlabel(numeric_cols[0])
            ax.set_ylabel('Frequency')
            
            self._save_chart("10_dashboard_summary.png")


def create_analysis(dataset_key='sales', purpose=None, custom_file=None, custom_purpose=None):
    """
    Main function to create analysis with automatic folder organization
    
    Args:
        dataset_key: Key from DatasetConfig.DATASETS
        purpose: Custom purpose (overrides config)
        custom_file: Path to custom CSV file
        custom_purpose: Custom purpose for custom file
    """
    
    # Get dataset config
    if custom_file:
        df = pd.read_csv(custom_file)
        purpose_name = custom_purpose or "Custom Analysis"
        dataset_name = Path(custom_file).stem
        config = {
            'file': custom_file,
            'purpose': purpose_name,
            'description': f'Analysis of {dataset_name}'
        }
    else:
        if dataset_key not in DatasetConfig.DATASETS:
            print(f"❌ Dataset '{dataset_key}' not found!")
            print(f"Available datasets: {list(DatasetConfig.DATASETS.keys())}")
            return
        
        config = DatasetConfig.DATASETS[dataset_key]
        df = pd.read_csv(config['file'])
        purpose_name = purpose or config['purpose']
        dataset_name = dataset_key
    
    # Load data
    print("\n" + "=" * 80)
    print(f"📂 Loading Data")
    print("=" * 80)
    print(f"File: {config['file']}")
    print(f"Rows: {len(df)} | Columns: {len(df.columns)}")
    
    # Create purpose-based folder
    folder_manager = FolderManager()
    output_dir = folder_manager.create_purpose_folder(purpose_name, dataset_name)
    
    print(f"Purpose: {purpose_name}")
    print(f"Output: {output_dir}")
    
    # Generate charts
    generator = ChartGenerator(df, output_dir, dataset_name, purpose_name)
    generator.generate_all_charts()
    
    # Create metadata file
    metadata = {
        'dataset': dataset_name,
        'purpose': purpose_name,
        'created': datetime.now().isoformat(),
        'rows': len(df),
        'columns': list(df.columns),
        'shape': f"{len(df)} × {len(df.columns)}"
    }
    
    metadata_file = output_dir / "metadata.txt"
    with open(metadata_file, 'w') as f:
        f.write("ANALYSIS METADATA\n")
        f.write("=" * 50 + "\n")
        for key, value in metadata.items():
            f.write(f"{key}: {value}\n")
    
    print(f"\n📄 Metadata saved: {metadata_file}")
    
    return output_dir


if __name__ == "__main__":
    print("\n🎨 NL2Viz Pro - Multi-Dataset Chart Generator")
    print("=" * 80)
    
    # Example 1: Generate charts for sales dataset
    print("\n📊 Example 1: Sales Dataset Analysis")
    create_analysis(
        dataset_key='sales',
        purpose='Q1 2023 Sales Performance'
    )
    
    # Example 2: Generate charts for general analysis
    print("\n📊 Example 2: General Analysis")
    create_analysis(
        dataset_key='sample',
        purpose='Monthly Review'
    )
    
    # Example 3: Custom dataset (uncomment if you have a custom CSV)
    # create_analysis(
    #     custom_file='your_data.csv',
    #     custom_purpose='Custom Analysis Purpose'
    # )
    
    print("\n" + "=" * 80)
    print("✅ All analyses complete!")
    print("=" * 80)
    print("\n📁 Output Structure:")
    print("   analysis_outputs/")
    print("   ├── sales_analysis/")
    print("   │   └── sales_sales_20260510_120000/")
    print("   │       ├── 01_bar_by_category.png")
    print("   │       ├── 02_line_trend.png")
    print("   │       ├── ... (all charts)")
    print("   │       └── metadata.txt")
    print("   └── monthly_review/")
    print("       └── sample_sample_20260510_120100/")
    print("\n💡 To use your own dataset:")
    print("   create_analysis(custom_file='your_data.csv', custom_purpose='Your Purpose')")
