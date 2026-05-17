"""
NL2Viz Pro - Direct Chart Visualization Generator
Generates all chart types with visual output from sales data
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from pathlib import Path

# Configure matplotlib for better output
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

# Setup output directory
OUTPUT_DIR = Path("chart_outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

# Load data
CSV_PATH = "samples/sales_data.csv"
df = pd.read_csv(CSV_PATH)

print("=" * 80)
print("NL2VIZ PRO - CHART VISUALIZATION OUTPUT")
print("=" * 80)
print(f"\n📂 Data: {CSV_PATH}")
print(f"📊 Shape: {df.shape[0]} rows × {df.shape[1]} columns")
print(f"📋 Columns: {', '.join(df.columns.tolist())}\n")

# ============================================================================
# 1. BAR CHARTS
# ============================================================================
print("\n" + "=" * 80)
print("1️⃣  BAR CHARTS")
print("=" * 80)

# 1.1 Sales by Region
print("\n📊 Chart 1.1: Sales by Region")
fig, ax = plt.subplots(figsize=(10, 6))
sales_by_region = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
colors = sns.color_palette("husl", len(sales_by_region))
sales_by_region.plot(kind='bar', ax=ax, color=colors)
ax.set_title('Total Sales by Region', fontsize=14, fontweight='bold')
ax.set_xlabel('Region', fontsize=12)
ax.set_ylabel('Sales ($)', fontsize=12)
ax.tick_params(axis='x', rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "01_bar_sales_by_region.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 01_bar_sales_by_region.png")
plt.close()

# 1.2 Profit by Product
print("\n📊 Chart 1.2: Profit by Product")
fig, ax = plt.subplots(figsize=(10, 6))
profit_by_product = df.groupby('Product')['Profit'].sum().sort_values(ascending=False)
colors = sns.color_palette("Set2", len(profit_by_product))
profit_by_product.plot(kind='bar', ax=ax, color=colors)
ax.set_title('Total Profit by Product', fontsize=14, fontweight='bold')
ax.set_xlabel('Product', fontsize=12)
ax.set_ylabel('Profit ($)', fontsize=12)
ax.tick_params(axis='x', rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "02_bar_profit_by_product.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 02_bar_profit_by_product.png")
plt.close()

# 1.3 Average Quantity by Region
print("\n📊 Chart 1.3: Average Quantity by Region")
fig, ax = plt.subplots(figsize=(10, 6))
qty_by_region = df.groupby('Region')['Quantity'].mean().sort_values(ascending=False)
colors = sns.color_palette("coolwarm", len(qty_by_region))
qty_by_region.plot(kind='bar', ax=ax, color=colors)
ax.set_title('Average Quantity by Region', fontsize=14, fontweight='bold')
ax.set_xlabel('Region', fontsize=12)
ax.set_ylabel('Average Quantity', fontsize=12)
ax.tick_params(axis='x', rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "03_bar_avg_quantity_by_region.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 03_bar_avg_quantity_by_region.png")
plt.close()

# 1.4 Sales Count by Product
print("\n📊 Chart 1.4: Sales Count by Product")
fig, ax = plt.subplots(figsize=(10, 6))
count_by_product = df.groupby('Product').size().sort_values(ascending=False)
colors = sns.color_palette("viridis", len(count_by_product))
count_by_product.plot(kind='bar', ax=ax, color=colors)
ax.set_title('Number of Sales by Product', fontsize=14, fontweight='bold')
ax.set_xlabel('Product', fontsize=12)
ax.set_ylabel('Count', fontsize=12)
ax.tick_params(axis='x', rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "04_bar_sales_count_by_product.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 04_bar_sales_count_by_product.png")
plt.close()

# ============================================================================
# 2. LINE CHARTS
# ============================================================================
print("\n" + "=" * 80)
print("2️⃣  LINE CHARTS (Trends)")
print("=" * 80)

# 2.1 Sales Trend over Time
print("\n📈 Chart 2.1: Sales Trend Over Time")
fig, ax = plt.subplots(figsize=(12, 6))
df_sorted = df.sort_values('Date')
daily_sales = df_sorted.groupby('Date')['Sales'].sum()
ax.plot(range(len(daily_sales)), daily_sales.values, marker='o', linewidth=2, markersize=4, color='#2E86AB')
ax.fill_between(range(len(daily_sales)), daily_sales.values, alpha=0.3, color='#2E86AB')
ax.set_title('Sales Trend Over Time', fontsize=14, fontweight='bold')
ax.set_xlabel('Days', fontsize=12)
ax.set_ylabel('Daily Sales ($)', fontsize=12)
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "05_line_sales_trend.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 05_line_sales_trend.png")
plt.close()

# 2.2 Profit Trend
print("\n📈 Chart 2.2: Profit Trend Over Time")
fig, ax = plt.subplots(figsize=(12, 6))
daily_profit = df_sorted.groupby('Date')['Profit'].sum()
ax.plot(range(len(daily_profit)), daily_profit.values, marker='s', linewidth=2, markersize=4, color='#A23B72')
ax.fill_between(range(len(daily_profit)), daily_profit.values, alpha=0.3, color='#A23B72')
ax.set_title('Profit Trend Over Time', fontsize=14, fontweight='bold')
ax.set_xlabel('Days', fontsize=12)
ax.set_ylabel('Daily Profit ($)', fontsize=12)
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "06_line_profit_trend.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 06_line_profit_trend.png")
plt.close()

# 2.3 Quantity Trend
print("\n📈 Chart 2.3: Quantity Trend Over Time")
fig, ax = plt.subplots(figsize=(12, 6))
daily_qty = df_sorted.groupby('Date')['Quantity'].sum()
ax.plot(range(len(daily_qty)), daily_qty.values, marker='^', linewidth=2, markersize=4, color='#F18F01')
ax.fill_between(range(len(daily_qty)), daily_qty.values, alpha=0.3, color='#F18F01')
ax.set_title('Quantity Trend Over Time', fontsize=14, fontweight='bold')
ax.set_xlabel('Days', fontsize=12)
ax.set_ylabel('Daily Quantity', fontsize=12)
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "07_line_quantity_trend.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 07_line_quantity_trend.png")
plt.close()

# ============================================================================
# 3. PIE CHARTS
# ============================================================================
print("\n" + "=" * 80)
print("3️⃣  PIE CHARTS (Proportions)")
print("=" * 80)

# 3.1 Sales Distribution by Region
print("\n🥧 Chart 3.1: Sales Distribution by Region")
fig, ax = plt.subplots(figsize=(10, 8))
sales_by_region = df.groupby('Region')['Sales'].sum()
colors = sns.color_palette("Set3", len(sales_by_region))
wedges, texts, autotexts = ax.pie(sales_by_region, labels=sales_by_region.index, autopct='%1.1f%%',
                                    colors=colors, startangle=90, textprops={'fontsize': 11})
ax.set_title('Sales Distribution by Region', fontsize=14, fontweight='bold', pad=20)
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontweight('bold')
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "08_pie_sales_by_region.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 08_pie_sales_by_region.png")
plt.close()

# 3.2 Product Distribution
print("\n🥧 Chart 3.2: Product Distribution")
fig, ax = plt.subplots(figsize=(10, 8))
product_dist = df.groupby('Product').size()
colors = sns.color_palette("husl", len(product_dist))
wedges, texts, autotexts = ax.pie(product_dist, labels=product_dist.index, autopct='%1.1f%%',
                                    colors=colors, startangle=90, textprops={'fontsize': 11})
ax.set_title('Product Distribution', fontsize=14, fontweight='bold', pad=20)
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontweight('bold')
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "09_pie_product_distribution.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 09_pie_product_distribution.png")
plt.close()

# 3.3 Profit by Region Pie
print("\n🥧 Chart 3.3: Profit Distribution by Region")
fig, ax = plt.subplots(figsize=(10, 8))
profit_by_region = df.groupby('Region')['Profit'].sum()
colors = sns.color_palette("coolwarm", len(profit_by_region))
wedges, texts, autotexts = ax.pie(profit_by_region, labels=profit_by_region.index, autopct='%1.1f%%',
                                    colors=colors, startangle=90, textprops={'fontsize': 11})
ax.set_title('Profit Distribution by Region', fontsize=14, fontweight='bold', pad=20)
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontweight('bold')
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "10_pie_profit_by_region.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 10_pie_profit_by_region.png")
plt.close()

# ============================================================================
# 4. HISTOGRAMS
# ============================================================================
print("\n" + "=" * 80)
print("4️⃣  HISTOGRAMS (Distributions)")
print("=" * 80)

# 4.1 Sales Distribution
print("\n📊 Chart 4.1: Sales Distribution")
fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(df['Sales'], bins=20, color='#2E86AB', edgecolor='black', alpha=0.7)
ax.set_title('Distribution of Sales', fontsize=14, fontweight='bold')
ax.set_xlabel('Sales Amount ($)', fontsize=12)
ax.set_ylabel('Frequency', fontsize=12)
ax.axvline(df['Sales'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: ${df["Sales"].mean():.0f}')
ax.axvline(df['Sales'].median(), color='green', linestyle='--', linewidth=2, label=f'Median: ${df["Sales"].median():.0f}')
ax.legend()
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "11_histogram_sales_distribution.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 11_histogram_sales_distribution.png")
plt.close()

# 4.2 Profit Distribution
print("\n📊 Chart 4.2: Profit Distribution")
fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(df['Profit'], bins=20, color='#A23B72', edgecolor='black', alpha=0.7)
ax.set_title('Distribution of Profit', fontsize=14, fontweight='bold')
ax.set_xlabel('Profit Amount ($)', fontsize=12)
ax.set_ylabel('Frequency', fontsize=12)
ax.axvline(df['Profit'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: ${df["Profit"].mean():.0f}')
ax.axvline(df['Profit'].median(), color='green', linestyle='--', linewidth=2, label=f'Median: ${df["Profit"].median():.0f}')
ax.legend()
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "12_histogram_profit_distribution.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 12_histogram_profit_distribution.png")
plt.close()

# 4.3 Quantity Distribution
print("\n📊 Chart 4.3: Quantity Distribution")
fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(df['Quantity'], bins=20, color='#F18F01', edgecolor='black', alpha=0.7)
ax.set_title('Distribution of Quantity', fontsize=14, fontweight='bold')
ax.set_xlabel('Quantity', fontsize=12)
ax.set_ylabel('Frequency', fontsize=12)
ax.axvline(df['Quantity'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {df["Quantity"].mean():.0f}')
ax.axvline(df['Quantity'].median(), color='green', linestyle='--', linewidth=2, label=f'Median: {df["Quantity"].median():.0f}')
ax.legend()
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "13_histogram_quantity_distribution.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 13_histogram_quantity_distribution.png")
plt.close()

# ============================================================================
# 5. SCATTER PLOTS
# ============================================================================
print("\n" + "=" * 80)
print("5️⃣  SCATTER PLOTS (Relationships)")
print("=" * 80)

# 5.1 Sales vs Quantity
print("\n📍 Chart 5.1: Sales vs Quantity")
fig, ax = plt.subplots(figsize=(10, 6))
scatter = ax.scatter(df['Quantity'], df['Sales'], c=df['Profit'], cmap='viridis', s=100, alpha=0.6, edgecolors='black')
ax.set_title('Sales vs Quantity (colored by Profit)', fontsize=14, fontweight='bold')
ax.set_xlabel('Quantity', fontsize=12)
ax.set_ylabel('Sales ($)', fontsize=12)
cbar = plt.colorbar(scatter, ax=ax)
cbar.set_label('Profit ($)', fontsize=11)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "14_scatter_sales_vs_quantity.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 14_scatter_sales_vs_quantity.png")
plt.close()

# 5.2 Profit vs Sales
print("\n📍 Chart 5.2: Profit vs Sales")
fig, ax = plt.subplots(figsize=(10, 6))
scatter = ax.scatter(df['Sales'], df['Profit'], c=df['Quantity'], cmap='plasma', s=100, alpha=0.6, edgecolors='black')
ax.set_title('Profit vs Sales (colored by Quantity)', fontsize=14, fontweight='bold')
ax.set_xlabel('Sales ($)', fontsize=12)
ax.set_ylabel('Profit ($)', fontsize=12)
cbar = plt.colorbar(scatter, ax=ax)
cbar.set_label('Quantity', fontsize=11)
# Add trend line
z = np.polyfit(df['Sales'], df['Profit'], 1)
p = np.poly1d(z)
ax.plot(df['Sales'].sort_values(), p(df['Sales'].sort_values()), "r--", linewidth=2, label='Trend')
ax.legend()
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "15_scatter_profit_vs_sales.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 15_scatter_profit_vs_sales.png")
plt.close()

# 5.3 Quantity vs Profit
print("\n📍 Chart 5.3: Quantity vs Profit")
fig, ax = plt.subplots(figsize=(10, 6))
scatter = ax.scatter(df['Quantity'], df['Profit'], c=df['Sales'], cmap='coolwarm', s=100, alpha=0.6, edgecolors='black')
ax.set_title('Quantity vs Profit (colored by Sales)', fontsize=14, fontweight='bold')
ax.set_xlabel('Quantity', fontsize=12)
ax.set_ylabel('Profit ($)', fontsize=12)
cbar = plt.colorbar(scatter, ax=ax)
cbar.set_label('Sales ($)', fontsize=11)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "16_scatter_quantity_vs_profit.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 16_scatter_quantity_vs_profit.png")
plt.close()

# ============================================================================
# 6. BOX PLOTS
# ============================================================================
print("\n" + "=" * 80)
print("6️⃣  BOX PLOTS (Outliers & Quartiles)")
print("=" * 80)

# 6.1 Sales by Region
print("\n📦 Chart 6.1: Sales by Region (Box Plot)")
fig, ax = plt.subplots(figsize=(10, 6))
df.boxplot(column='Sales', by='Region', ax=ax)
ax.set_title('Sales Distribution by Region', fontsize=14, fontweight='bold')
ax.set_xlabel('Region', fontsize=12)
ax.set_ylabel('Sales ($)', fontsize=12)
plt.suptitle('')  # Remove the automatic title
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "17_boxplot_sales_by_region.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 17_boxplot_sales_by_region.png")
plt.close()

# 6.2 Profit by Region
print("\n📦 Chart 6.2: Profit by Region (Box Plot)")
fig, ax = plt.subplots(figsize=(10, 6))
df.boxplot(column='Profit', by='Region', ax=ax)
ax.set_title('Profit Distribution by Region', fontsize=14, fontweight='bold')
ax.set_xlabel('Region', fontsize=12)
ax.set_ylabel('Profit ($)', fontsize=12)
plt.suptitle('')
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "18_boxplot_profit_by_region.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 18_boxplot_profit_by_region.png")
plt.close()

# 6.3 Quantity by Region
print("\n📦 Chart 6.3: Quantity by Region (Box Plot)")
fig, ax = plt.subplots(figsize=(10, 6))
df.boxplot(column='Quantity', by='Region', ax=ax)
ax.set_title('Quantity Distribution by Region', fontsize=14, fontweight='bold')
ax.set_xlabel('Region', fontsize=12)
ax.set_ylabel('Quantity', fontsize=12)
plt.suptitle('')
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "19_boxplot_quantity_by_region.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 19_boxplot_quantity_by_region.png")
plt.close()

# ============================================================================
# 7. VIOLIN PLOTS
# ============================================================================
print("\n" + "=" * 80)
print("7️⃣  VIOLIN PLOTS (Distribution Comparison)")
print("=" * 80)

# 7.1 Sales by Region Violin
print("\n🎻 Chart 7.1: Sales by Region (Violin Plot)")
fig, ax = plt.subplots(figsize=(10, 6))
sns.violinplot(data=df, x='Region', y='Sales', ax=ax, palette='Set2')
ax.set_title('Sales Distribution by Region', fontsize=14, fontweight='bold')
ax.set_xlabel('Region', fontsize=12)
ax.set_ylabel('Sales ($)', fontsize=12)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "20_violin_sales_by_region.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 20_violin_sales_by_region.png")
plt.close()

# 7.2 Profit by Region Violin
print("\n🎻 Chart 7.2: Profit by Region (Violin Plot)")
fig, ax = plt.subplots(figsize=(10, 6))
sns.violinplot(data=df, x='Region', y='Profit', ax=ax, palette='coolwarm')
ax.set_title('Profit Distribution by Region', fontsize=14, fontweight='bold')
ax.set_xlabel('Region', fontsize=12)
ax.set_ylabel('Profit ($)', fontsize=12)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "21_violin_profit_by_region.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 21_violin_profit_by_region.png")
plt.close()

# ============================================================================
# 8. HEATMAP (Correlation)
# ============================================================================
print("\n" + "=" * 80)
print("8️⃣  HEATMAP (Correlation)")
print("=" * 80)

print("\n🔥 Chart 8.1: Correlation Matrix")
fig, ax = plt.subplots(figsize=(10, 8))
numeric_df = df[['Sales', 'Quantity', 'Profit']]
corr_matrix = numeric_df.corr()
sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', center=0,
            square=True, linewidths=1, cbar_kws={"shrink": 0.8}, ax=ax, vmin=-1, vmax=1)
ax.set_title('Correlation Matrix of Numeric Columns', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "22_heatmap_correlation.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 22_heatmap_correlation.png")
plt.close()

# ============================================================================
# 9. AREA CHARTS
# ============================================================================
print("\n" + "=" * 80)
print("9️⃣  AREA CHARTS (Cumulative Trends)")
print("=" * 80)

# 9.1 Cumulative Sales
print("\n📈 Chart 9.1: Cumulative Sales Over Time")
fig, ax = plt.subplots(figsize=(12, 6))
daily_sales = df_sorted.groupby('Date')['Sales'].sum().cumsum()
ax.fill_between(range(len(daily_sales)), daily_sales.values, alpha=0.5, color='#2E86AB')
ax.plot(range(len(daily_sales)), daily_sales.values, marker='o', linewidth=2, markersize=4, color='#2E86AB')
ax.set_title('Cumulative Sales Over Time', fontsize=14, fontweight='bold')
ax.set_xlabel('Days', fontsize=12)
ax.set_ylabel('Cumulative Sales ($)', fontsize=12)
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "23_area_cumulative_sales.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 23_area_cumulative_sales.png")
plt.close()

# 9.2 Stacked Area by Region
print("\n📈 Chart 9.2: Stacked Area - Sales by Region Over Time")
fig, ax = plt.subplots(figsize=(12, 6))
regions_data = {}
for region in df['Region'].unique():
    region_data = df_sorted[df_sorted['Region'] == region].groupby('Date')['Sales'].sum().values
    # Pad with zeros if needed
    if len(region_data) < len(df_sorted['Date'].unique()):
        region_data = np.pad(region_data, (0, len(df_sorted['Date'].unique()) - len(region_data)), 'constant')
    regions_data[region] = region_data

dates = df_sorted.groupby('Date').size().index
x = range(len(dates))
colors = sns.color_palette("Set3", len(regions_data))
ax.stackplot(x, *regions_data.values(), labels=regions_data.keys(), colors=colors, alpha=0.7)
ax.set_title('Stacked Area - Sales by Region Over Time', fontsize=14, fontweight='bold')
ax.set_xlabel('Days', fontsize=12)
ax.set_ylabel('Sales ($)', fontsize=12)
ax.legend(loc='upper left')
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "24_area_stacked_by_region.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 24_area_stacked_by_region.png")
plt.close()

# ============================================================================
# 10. COMBINATION CHARTS
# ============================================================================
print("\n" + "=" * 80)
print("🔟  COMBINATION CHARTS")
print("=" * 80)

# 10.1 Sales vs Profit by Product
print("\n📊 Chart 10.1: Sales vs Profit by Product (Grouped Bar)")
fig, ax = plt.subplots(figsize=(12, 6))
products = df.groupby('Product')[['Sales', 'Profit']].sum()
x = np.arange(len(products))
width = 0.35
bars1 = ax.bar(x - width/2, products['Sales'], width, label='Sales', color='#2E86AB', alpha=0.8)
bars2 = ax.bar(x + width/2, products['Profit'], width, label='Profit', color='#A23B72', alpha=0.8)
ax.set_title('Sales vs Profit by Product', fontsize=14, fontweight='bold')
ax.set_xlabel('Product', fontsize=12)
ax.set_ylabel('Amount ($)', fontsize=12)
ax.set_xticks(x)
ax.set_xticklabels(products.index)
ax.legend()
ax.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "25_combo_sales_vs_profit_by_product.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 25_combo_sales_vs_profit_by_product.png")
plt.close()

# 10.2 Region Performance Dashboard
print("\n📊 Chart 10.2: Region Performance Summary")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Region Performance Dashboard', fontsize=16, fontweight='bold', y=1.00)

region_stats = df.groupby('Region')[['Sales', 'Profit', 'Quantity']].agg(['sum', 'mean'])

# Sales by Region
ax = axes[0, 0]
sales_by_region = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
colors = sns.color_palette("viridis", len(sales_by_region))
sales_by_region.plot(kind='bar', ax=ax, color=colors)
ax.set_title('Total Sales by Region', fontweight='bold')
ax.set_ylabel('Sales ($)')
ax.tick_params(axis='x', rotation=45)

# Profit by Region
ax = axes[0, 1]
profit_by_region = df.groupby('Region')['Profit'].sum().sort_values(ascending=False)
colors = sns.color_palette("coolwarm", len(profit_by_region))
profit_by_region.plot(kind='bar', ax=ax, color=colors)
ax.set_title('Total Profit by Region', fontweight='bold')
ax.set_ylabel('Profit ($)')
ax.tick_params(axis='x', rotation=45)

# Average Sales by Region
ax = axes[1, 0]
avg_sales = df.groupby('Region')['Sales'].mean().sort_values(ascending=False)
colors = sns.color_palette("RdYlGn", len(avg_sales))
avg_sales.plot(kind='bar', ax=ax, color=colors)
ax.set_title('Average Sales per Transaction', fontweight='bold')
ax.set_ylabel('Avg Sales ($)')
ax.tick_params(axis='x', rotation=45)

# Transaction Count by Region
ax = axes[1, 1]
count_by_region = df.groupby('Region').size().sort_values(ascending=False)
colors = sns.color_palette("Set2", len(count_by_region))
count_by_region.plot(kind='bar', ax=ax, color=colors)
ax.set_title('Transaction Count by Region', fontweight='bold')
ax.set_ylabel('Count')
ax.tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "26_dashboard_region_performance.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 26_dashboard_region_performance.png")
plt.close()

# 10.3 Product Performance Dashboard
print("\n📊 Chart 10.3: Product Performance Summary")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Product Performance Dashboard', fontsize=16, fontweight='bold', y=1.00)

# Sales by Product
ax = axes[0, 0]
sales_by_product = df.groupby('Product')['Sales'].sum().sort_values(ascending=False)
colors = sns.color_palette("viridis", len(sales_by_product))
sales_by_product.plot(kind='bar', ax=ax, color=colors)
ax.set_title('Total Sales by Product', fontweight='bold')
ax.set_ylabel('Sales ($)')
ax.tick_params(axis='x', rotation=45)

# Profit by Product
ax = axes[0, 1]
profit_by_product = df.groupby('Product')['Profit'].sum().sort_values(ascending=False)
colors = sns.color_palette("coolwarm", len(profit_by_product))
profit_by_product.plot(kind='bar', ax=ax, color=colors)
ax.set_title('Total Profit by Product', fontweight='bold')
ax.set_ylabel('Profit ($)')
ax.tick_params(axis='x', rotation=45)

# Profit Margin by Product
ax = axes[1, 0]
df_temp = df.copy()
df_temp['Margin'] = (df_temp['Profit'] / df_temp['Sales'] * 100)
margin_by_product = df_temp.groupby('Product')['Margin'].mean().sort_values(ascending=False)
colors = sns.color_palette("RdYlGn", len(margin_by_product))
margin_by_product.plot(kind='bar', ax=ax, color=colors)
ax.set_title('Average Profit Margin by Product', fontweight='bold')
ax.set_ylabel('Profit Margin (%)')
ax.tick_params(axis='x', rotation=45)

# Unit Sales by Product
ax = axes[1, 1]
qty_by_product = df.groupby('Product')['Quantity'].sum().sort_values(ascending=False)
colors = sns.color_palette("Set2", len(qty_by_product))
qty_by_product.plot(kind='bar', ax=ax, color=colors)
ax.set_title('Units Sold by Product', fontweight='bold')
ax.set_ylabel('Quantity')
ax.tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "27_dashboard_product_performance.png", dpi=150, bbox_inches='tight')
print("   ✅ Saved: 27_dashboard_product_performance.png")
plt.close()

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 80)
print("✅ CHART GENERATION COMPLETE")
print("=" * 80)

chart_counts = {
    "Bar Charts": 4,
    "Line Charts": 3,
    "Pie Charts": 3,
    "Histograms": 3,
    "Scatter Plots": 3,
    "Box Plots": 3,
    "Violin Plots": 2,
    "Heatmaps": 1,
    "Area Charts": 2,
    "Combination Charts": 3,
}

print("\n📊 Charts Generated:")
total = 0
for chart_type, count in chart_counts.items():
    print(f"   ✅ {chart_type}: {count}")
    total += count

print(f"\n🎉 Total Charts: {total}")
print(f"📁 Output Directory: {OUTPUT_DIR.absolute()}")
print("\nAll chart files have been saved successfully!")
print("Open the chart_outputs folder to view all visualizations.")
