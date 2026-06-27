# Indian Market Sales Performance & Profitability Analytics Dashboard
An interactive business intelligence project utilizing Python for data cleaning and exploratory analysis, and Tableau for executive-level dashboarding.

---

## 📌 Project Overview
This project is an end-to-end data analytics and business intelligence solution designed to analyze sales performance and identify profitability drivers for a retail store in **India**. The project addresses key retail challenges, such as tracking revenue growth, isolating unprofitable regions (e.g., North), identifying loss-making products, and diagnosing regional discounting anomalies.

By developing automated data pipelines in **Python** (Pandas/NumPy) and constructing a modern executive dashboard in **Tableau**, this project provides stakeholders with the data-driven insights needed to optimize pricing, discounting, inventory, and distribution logistics.

### 🎯 Key Objectives:
1.  **Automated ETL & Preprocessing (Python)**: Clean and standardize row-level transaction records, handle anomalies, and engineer business metrics (e.g. Month-over-Month Growth %, Profit Margin %, Quarters).
2.  **Exploratory Data Analysis (Python)**: Perform granular analyses across categories, geography, products, and temporal trends to extract key business performance metrics.
3.  **Executive BI Dashboarding (Tableau)**: Design a responsive, corporate-themed interactive dashboard featuring critical KPIs, Indian map visualizer, and dynamic cross-filtering actions.
4.  **Strategic Advisory**: Formulate executive business recommendations to plug profit leaks and capitalize on high-margin revenue channels.

---

## 🛠️ Tech Stack & Tools Used
*   **Data Cleaning & Feature Engineering**: Python 3.13, Pandas, NumPy, Requests, Urllib3
*   **Data Visualization & BI**: Tableau Desktop / Tableau Public
*   **Version Control & Documentation**: Git & Markdown

---

## 📂 Repository Structure
```
├── data_cleaning.py          # Python script for ETL and data preparation (US raw)
├── convert_to_india.py        # Python script for geographical and currency transformation to India
├── eda_analysis.py            # Python script for statistical and business analysis
├── raw_superstore.csv         # Cached raw dataset (auto-downloaded by script)
├── cleaned_superstore.csv     # Cleaned Indian dataset ready for BI import
├── cleaned_superstore_tableau.csv # Cleaned Indian dataset formatted for Tableau
├── SalesAnalyticsDashboard.twbx # Packaged Indian Tableau Workbook
├── project_report.md          # In-depth Indian market report
├── tableau_guide.md           # Step-by-step blueprint for recreating the Indian Tableau dashboard
├── eda_monthly_trends.csv     # Aggregated monthly sales/profit data (output from EDA)
├── eda_subcategory_summary.csv# Aggregated sub-category metrics (output from EDA)
└── README.md                  # Project documentation (this file)
```

---

## 🚀 How to Run the Project

### Prerequisites
Ensure you have Python installed, along with the required libraries:
```bash
pip install pandas numpy requests urllib3 tableauhyperapi
```

### Step 1: Clean and Prepare the Indian Data
Run the Indian conversion script to download the raw Superstore dataset, map it to Indian geography (49 states mapped to Indian states/UTs like Maharashtra and Karnataka, cities mapped to local municipal regions), convert currency to Indian Rupees (INR) by multiplying by 80, and calculate business indicators:
```bash
python convert_to_india.py
```
This generates:
*   `cleaned_superstore.csv` in your working directory.
*   `cleaned_superstore_tableau.csv` (capitalized column headers for Tableau).
*   `SalesAnalyticsDashboard.twbx` (pre-built Tableau Packaged Workbook containing the Indian extract).

### Step 2: Run Exploratory Data Analysis
Execute the EDA script to compute high-level business KPIs, regional summaries, product lists, and category performance directly in your terminal:
```bash
python eda_analysis.py
```
This script also generates helper CSVs (`eda_monthly_trends.csv` and `eda_subcategory_summary.csv`) containing the aggregated metrics for verification.

### Step 3: Open the Tableau Dashboard
1.  Launch Tableau Public or Tableau Desktop.
2.  Click **File** > **Open** and select **`SalesAnalyticsDashboard.twbx`** from your workspace.
3.  The prebuilt dashboards will open immediately, showing the map of India and sheets formatted in Indian Rupees (`₹`).

---

## 📊 Cleaned Schema & Data Dictionary

The cleaned dataset `cleaned_superstore_tableau.csv` contains 9,994 rows and 27 columns:

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| `Row ID` | Integer | Unique identifier for each transaction line item. |
| `Order ID` | String | Unique code assigned to each customer order. |
| `Order Date` | Date | Date when the order was placed (parsed to YYYY-MM-DD). |
| `Ship Date` | Date | Date when the order was shipped (parsed to YYYY-MM-DD). |
| `Ship Mode` | String | Shipping class chosen (First Class, Second Class, Standard, Same Day). |
| `Customer ID` | String | Unique identifier for the customer. |
| `Customer Name` | String | Customer's full name. |
| `Segment` | String | Market segment (Consumer, Corporate, Home Office). |
| `Country` | String | Country of sale (India). |
| `City` | String | City where the customer is located (Mumbai, Pune, Bengaluru, etc.). |
| `State` | String | Indian State where the customer is located (Maharashtra, Karnataka, etc.). |
| `Postal Code` | Integer | 6-digit Indian PIN code. |
| `Region` | String | Indian geographic quadrant (West India, East India, North India, South India). |
| `Product ID` | String | Unique code identifying the product. |
| `Category` | String | Broad product classification (Technology, Office Supplies, Furniture). |
| `Sub-Category` | String | Specific product sub-classification (Chairs, Tables, Copiers, etc.). |
| `Product Name` | String | Full name of the product. |
| `Sales` | Float | Gross revenue in INR generated by the line item (rounded to 2 decimals). |
| `Quantity` | Integer | Quantity of items purchased. |
| `Discount` | Float | Discount percentage applied (0.0 to 0.8). |
| `Profit` | Float | Net profit or loss in INR generated by the line item. |
| **`Profit Margin (%)`** | Float | Calculated field: `(Profit / Sales) * 100`. |
| **`Year`** | Integer | Extracted Year from `Order Date`. |
| **`Month`** | String | Extracted Month Name (e.g., "January", "December"). |
| **`Month Num`** | Integer | Extracted Month Number (1-12, for chronological sorting). |
| **`Quarter`** | String | Extracted Quarter (Q1, Q2, Q3, Q4). |
| **`Revenue Growth (%)`** | Float | Calculated field: Month-over-Month Revenue Growth % (mapped back to row level). |

---

## 📈 Key Insights & Business Findings

*   **Financial Summary**: The business generated **₹183,776,052.00** (₹18.38 Crore) in total sales and **₹22,911,723.20** (₹2.29 Crore) in net profit, yielding an overall profit margin of **12.47%**.
*   **Geographic Divergence**:
    *   **West India** (covering Maharashtra, Gujarat, Goa, Rajasthan) is the most successful region, bringing in **₹5.80 Crore** in sales and **₹86.73 Lakh** in net profit (**14.94%** margin).
    *   **North India** (covering Uttar Pradesh, Haryana, Delhi, Punjab) has severe efficiency issues. Despite high sales (**₹4.01 Crore**), it returned only **₹31.77 Lakh** in net profit (a low **7.92%** margin).
    *   **Tamil Nadu** is the single largest drag state, losing **-₹1,844,069.75** on sales of **₹1.38 Crore** due to excessive promotional discounting.
*   **Product Category Inefficiencies**:
    *   **Technology** is the primary profit anchor (**17.40%** margin, **₹1.16 Crore** profit), driven by **Copiers** which boast a **37.20%** net margin.
    *   **Furniture** is a major cost center, generating **₹5.94 Crore** in revenue but only **₹14.76 Lakh** in profit (**2.49%** margin). 
    *   **Tables** alone caused a net loss of **-₹1,418,038.44** (negative **-8.56%** margin).
*   **Product Performance**:
    *   *Top Performer*: **Canon imageCLASS 2200 Advanced Copier** generated **₹2,015,994.23** in profit on just 20 units sold.
    *   *Bottom Performer*: **Cubify CubeX 3D Printer Double Head Print** generated a loss of **-₹710,397.64** on 9 units due to steep discounting.
*   **Seasonal Trends**:
    *   A massive **Q1 Slump** occurs annually (January & February), followed by strong tax-year-end spikes in **March** and pre-festival stocking peaks in **September**.
    *   **Q4 (November & December)** represents the peak retail surge, generating nearly **30%** of total annual sales.

---

## 🎯 Executive Business Recommendations
1.  **Establish Discount Caps**: Apply a strict limit of 20% on discounts for Furniture and high-cost B2B items in loss-making states (Tamil Nadu, Uttar Pradesh, Telangana, West Bengal) to eliminate negative-margin transactions.
2.  **Restructure Heavy Shipping Charges**: Implement a freight shipping surcharge for bulky items like Tables and Bookcases to offset profit erosion caused by long-distance shipping across India.
3.  **Cross-Sell Bundling**: Package low-margin Hardware (Machines) with high-margin Accessories (25% margin) and Paper (43% margin) to increase average order profitability.
4.  **Align Supply Chains with Seasonal Trends**: Schedule marketing campaigns in August to prepare for the September and Q4 retail peaks, and clear inventory in late December to minimize warehousing costs in the Q1 slump.

---

## 🖥️ Interactive Tableau Dashboard Layout

Below is a layout preview of the final dashboard built using the custom **Executive Midnight** theme:

### Dashboard Preview
```
+-----------------------------------------------------------------------------------+
|  EXECUTIVE SALES PERFORMANCE & PROFITABILITY DASHBOARD    [Year / Region Filters] |
+-----------------------------------------------------------------------------------+
|  [TOTAL SALES]       [TOTAL PROFIT]       [PROFIT MARGIN]        [TOTAL ORDERS]   |
|  ₹183,776,052         ₹22,911,723          12.5%                  5,009           |
+-----------------------------------------------------------------------------------+
|  +---------------------------------------+  +-----------------------------------+ |
|  |           Sales by Region             |  |      Monthly Revenue Trend        | |
|  |             (Filled Map)              |  |           (Line Chart)            | |
|  +---------------------------------------+  +-----------------------------------+ |
+-----------------------------------------------------------------------------------+
|  +-------------------+  +--------------------+  +-------------------------------+ |
|  |  Category Revenue |  |  Sub-Cat Treemap   |  |     Top 10 Products Sales     | |
|  |   (Donut Chart)   |  | (Size=Sales,Col=PM)|  |      (Horizontal Bar Chart)   | |
|  +-------------------+  +--------------------+  +-------------------------------+ |
+-----------------------------------------------------------------------------------+
```

*(Note for Portfolio: Replace the layout mockups below with exported PNGs/JPEGs of your completed Tableau dashboard by saving them in an `images/` directory in your repository).*

![Executive KPI Overview](images/dashboard_main_preview.png)
*Figure 1: Main executive dashboard layout featuring KPI cards, geographical map of India, line trends, and product breakdown charts.*

---

## 🔮 Future Improvements
*   **Predictive Sales Forecasting**: Integrate a machine learning model (e.g. ARIMA, Prophet) in Python to forecast monthly sales for the next 12 months.
*   **Customer Segmentation (RFM)**: Perform RFM (Recency, Frequency, Monetary) clustering in Python to identify high-value customer segments and feed them as a custom filter in Tableau.
*   **Advanced Cost Allocation**: Incorporate product-level return rates and advertising costs to compute Customer Lifetime Value (CLV) and True Customer Acquisition Cost (CAC).
