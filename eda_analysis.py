import sys
sys.stdout.reconfigure(encoding='utf-8')
import pandas as pd
import numpy as np

CLEANED_DATA_PATH = "cleaned_superstore.csv"

def run_eda():
    print("[*] Loading cleaned dataset...")
    df = pd.read_csv(CLEANED_DATA_PATH)
    
    # Ensure dates are parsed properly for grouping
    df['order_date'] = pd.to_datetime(df['order_date'])
    
    print("\n" + "="*50)
    print("   EXPLORATORY DATA ANALYSIS (EDA) RESULTS")
    print("="*50)
    
    # 1. High-Level KPIs
    total_sales = df['sales'].sum()
    total_profit = df['profit'].sum()
    total_orders = df['order_id'].nunique()
    overall_margin = (total_profit / total_sales) * 100
    
    # Average Order Value (AOV) = Total Revenue / Total Unique Orders
    # Alternatively, average sales value per unique order ID
    order_sales = df.groupby('order_id')['sales'].sum()
    avg_order_value = order_sales.mean()
    
    print("\n--- EXECUTIVE KEY PERFORMANCE INDICATORS ---")
    print(f"Total Revenue:              ₹{total_sales:,.2f}")
    print(f"Total Profit:               ₹{total_profit:,.2f}")
    print(f"Overall Profit Margin:      {overall_margin:.2f}%")
    print(f"Total Unique Orders Placed: {total_orders:,}")
    print(f"Average Order Value (AOV):  ₹{avg_order_value:,.2f}")
    
    # 2. Time Series Analysis (Monthly Sales and Profit Trends)
    print("\n--- MONTHLY SALES & PROFIT TRENDS (SAMPLE - TOP 10 MONTHS BY SALES) ---")
    monthly_trend = (
        df.groupby(['year', 'month_num', 'month'])
        .agg(
            monthly_sales=('sales', 'sum'),
            monthly_profit=('profit', 'sum'),
            order_count=('order_id', 'nunique')
        )
        .reset_index()
        .sort_values(by=['year', 'month_num'])
    )
    # Save the full trend to CSV for easier reference
    monthly_trend.to_csv("eda_monthly_trends.csv", index=False)
    
    # Show last 12 months in the dataset
    print(monthly_trend.tail(12).to_string(index=False, formatters={
        'monthly_sales': lambda x: f"₹{x:,.2f}",
        'monthly_profit': lambda x: f"₹{x:,.2f}",
        'order_count': lambda x: f"{x:,}"
    }))
    
    # 3. Product Analysis
    print("\n--- TOP 10 PRODUCTS BY REVENUE ---")
    top_revenue_products = (
        df.groupby('product_name')
        .agg(revenue=('sales', 'sum'), profit=('profit', 'sum'), quantity=('quantity', 'sum'))
        .sort_values(by='revenue', ascending=False)
        .head(10)
    )
    print(top_revenue_products.to_string(formatters={
        'revenue': lambda x: f"₹{x:,.2f}",
        'profit': lambda x: f"₹{x:,.2f}",
        'quantity': lambda x: f"{x:,}"
    }))
    
    print("\n--- TOP 10 PRODUCTS BY PROFIT ---")
    top_profit_products = (
        df.groupby('product_name')
        .agg(revenue=('sales', 'sum'), profit=('profit', 'sum'), quantity=('quantity', 'sum'))
        .sort_values(by='profit', ascending=False)
        .head(10)
    )
    print(top_profit_products.to_string(formatters={
        'revenue': lambda x: f"₹{x:,.2f}",
        'profit': lambda x: f"₹{x:,.2f}",
        'quantity': lambda x: f"{x:,}"
    }))
    
    print("\n--- LEAST PROFITABLE PRODUCTS (BOTTOM 10 BY PROFIT) ---")
    least_profitable_products = (
        df.groupby('product_name')
        .agg(revenue=('sales', 'sum'), profit=('profit', 'sum'), quantity=('quantity', 'sum'))
        .sort_values(by='profit', ascending=True)
        .head(10)
    )
    print(least_profitable_products.to_string(formatters={
        'revenue': lambda x: f"₹{x:,.2f}",
        'profit': lambda x: f"₹{x:,.2f}",
        'quantity': lambda x: f"{x:,}"
    }))

    # 4. Regional Analysis
    print("\n--- REGIONAL PERFORMANCE SUMMARY ---")
    regional_summary = (
        df.groupby('region')
        .agg(
            revenue=('sales', 'sum'),
            profit=('profit', 'sum'),
            margin_pct=('profit', lambda x: (x.sum() / df.loc[x.index, 'sales'].sum()) * 100),
            orders=('order_id', 'nunique')
        )
        .sort_values(by='revenue', ascending=False)
    )
    print(regional_summary.to_string(formatters={
        'revenue': lambda x: f"₹{x:,.2f}",
        'profit': lambda x: f"₹{x:,.2f}",
        'margin_pct': lambda x: f"{x:.2f}%",
        'orders': lambda x: f"{x:,}"
    }))
    
    # State-wise Performance
    print("\n--- TOP 10 STATES BY REVENUE ---")
    state_revenue = (
        df.groupby('state')
        .agg(revenue=('sales', 'sum'), profit=('profit', 'sum'), orders=('order_id', 'nunique'))
        .sort_values(by='revenue', ascending=False)
        .head(10)
    )
    print(state_revenue.to_string(formatters={
        'revenue': lambda x: f"₹{x:,.2f}",
        'profit': lambda x: f"₹{x:,.2f}",
        'orders': lambda x: f"{x:,}"
    }))
    
    print("\n--- BOTTOM 10 STATES BY PROFIT (LOSS-MAKING STATES) ---")
    state_loss = (
        df.groupby('state')
        .agg(revenue=('sales', 'sum'), profit=('profit', 'sum'), margin_pct=('profit', lambda x: (x.sum() / df.loc[x.index, 'sales'].sum()) * 100))
        .sort_values(by='profit', ascending=True)
        .head(10)
    )
    print(state_loss.to_string(formatters={
        'revenue': lambda x: f"₹{x:,.2f}",
        'profit': lambda x: f"₹{x:,.2f}",
        'margin_pct': lambda x: f"{x:.2f}%"
    }))

    # 5. Category Analysis
    print("\n--- CATEGORY PERFORMANCE SUMMARY ---")
    category_summary = (
        df.groupby('category')
        .agg(
            revenue=('sales', 'sum'),
            profit=('profit', 'sum'),
            margin_pct=('profit', lambda x: (x.sum() / df.loc[x.index, 'sales'].sum()) * 100)
        )
        .sort_values(by='revenue', ascending=False)
    )
    print(category_summary.to_string(formatters={
        'revenue': lambda x: f"₹{x:,.2f}",
        'profit': lambda x: f"₹{x:,.2f}",
        'margin_pct': lambda x: f"{x:.2f}%"
    }))
    
    print("\n--- SUB-CATEGORY PERFORMANCE DETAIL ---")
    subcategory_summary = (
        df.groupby(['category', 'sub_category'])
        .agg(
            revenue=('sales', 'sum'),
            profit=('profit', 'sum'),
            margin_pct=('profit', lambda x: (x.sum() / df.loc[x.index, 'sales'].sum()) * 100),
            quantity_sold=('quantity', 'sum')
        )
        .sort_values(by=['category', 'revenue'], ascending=[True, False])
    )
    print(subcategory_summary.to_string(formatters={
        'revenue': lambda x: f"₹{x:,.2f}",
        'profit': lambda x: f"₹{x:,.2f}",
        'margin_pct': lambda x: f"{x:.2f}%",
        'quantity_sold': lambda x: f"{x:,}"
    }))
    
    # Save the subcategory data as well
    subcategory_summary.to_csv("eda_subcategory_summary.csv")
    print("\n[+] EDA complete! Exported monthly trends and subcategory summaries.")

if __name__ == "__main__":
    run_eda()
