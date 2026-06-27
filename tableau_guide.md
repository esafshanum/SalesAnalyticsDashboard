# Step-by-Step Tableau Dashboard Setup Guide (Indian Market)
**Project**: Executive Sales Analytics Dashboard  
**Dataset**: `cleaned_superstore_tableau.csv` (UTF-8, Indian Schema)  
**Theme**: Executive Midnight (Modern Dark Corporate)  
**Currency**: Indian Rupee (INR - ₹)

This guide provides the exact blueprint, styling tokens, formulas, and configurations to build a professional, portfolio-ready interactive dashboard in Tableau Desktop.

---

## 1. Design System & Style Tokens

To ensure an executive-level, premium appearance, we use a cohesive **Executive Midnight** (Dark Mode) theme. This prevents the default generic Tableau look.

### Color Palette (Hex Codes)
*   **Primary Background**: `#0F172A` (Slate Dark)
*   **Card Background**: `#1E293B` (Cool Gray Dark)
*   **Text - Primary (Title/KPIs)**: `#F8FAFC` (Pure White-Gray)
*   **Text - Secondary (Labels/Subtitles)**: `#94A3B8` (Muted Slate)
*   **Positive Margin / Profit (Teal)**: `#0D9488` (Vibrant Teal)
*   **Negative Margin / Loss (Coral)**: `#E11D48` (Vibrant Coral/Rose)
*   **Neutral Sales (Blue Accent)**: `#3B82F6` (Electric Blue)
*   **Borders / Gridlines**: `#334155` (Muted Slate Border)

### Typography
*   **Primary Font**: `Segoe UI` or `Trebuchet MS` (Standard across platforms, looks extremely clean)
*   **Sizes**:
    *   Dashboard Title: **22pt Bold**
    *   Section Headers: **14pt Semi-Bold**
    *   KPI Value: **28pt Bold**
    *   KPI Label: **9pt Regular** (Muted Color)
    *   Axis Labels & Tooltips: **9pt Regular**

---

## 2. Tableau Calculated Fields

Before building the sheets, connect to `cleaned_superstore_tableau.csv` and create the following Calculated Fields (Right-click in Data Pane > Create Calculated Field):

### 1. Profit Margin (%)
*   *Name*: `Profit Margin %`
*   *Formula*: 
    ```tableau
    SUM([Profit]) / SUM([Sales])
    ```
*   *Format*: Right-click > Default Properties > Number Format > **Percentage** (1 decimal place).

### 2. Profit Color Status
*   *Name*: `Profit Status`
*   *Formula*: 
    ```tableau
    IF SUM([Profit]) >= 0 THEN "Profitable" ELSE "Unprofitable" END
    ```

### 3. MoM Revenue Growth (%)
*   *Name*: `MoM Sales Growth %`
*   *Formula*:
    ```tableau
    (SUM([Sales]) - LOOKUP(SUM([Sales]), -1)) / LOOKUP(SUM([Sales]), -1)
    ```
*   *Format*: Right-click > Default Properties > Number Format > **Percentage** (1 decimal place).

---

## 3. Sheet-by-Sheet Construction

### Sheet 1 - 4: KPI Cards (Build as 4 separate sheets)
We will build separate sheets for: **Sales**, **Profit**, **Profit Margin %**, and **Orders**.
*(Make sure to format all currency values in Indian Rupees: Right-click field > Default Properties > Number Format > Currency (Custom) > Prefix: ₹)*

*   **Sales KPI**:
    1.  Drag `Sales` to **Text**.
    2.  Set mark label text to:
        ```text
        ₹ <SUM(Sales)>
        TOTAL SALES
        ```
    3.  Format `₹ <SUM(Sales)>` as `Segoe UI`, **26pt Bold**, color `#F8FAFC`.
    4.  Format `TOTAL SALES` as `Segoe UI`, **8pt Regular**, color `#94A3B8`.
    5.  Set alignment to **Center**.
*   **Profit KPI**:
    1.  Drag `Profit` to **Text**.
    2.  Drag `Profit Status` to **Color** (Assign Teal for Profitable, Coral for Unprofitable).
    3.  Set mark label text to show: `₹ <SUM(Profit)>` and `TOTAL PROFIT`.
*   **Profit Margin % KPI**:
    1.  Drag `Profit Margin %` to **Text**.
    2.  Drag `Profit Status` to **Color**.
    3.  Set mark label text to show: `<AGG(Profit Margin %)>` and `PROFIT MARGIN`.
*   **Total Orders KPI**:
    1.  Drag `Order ID` (Measure > Count (Distinct)) to **Text**.
    2.  Set mark label text to show: `<CNTD(Order ID)>` and `TOTAL ORDERS`.

*Sheet Styling*: Hide all titles, change background format of these worksheets to **None** (transparent), and turn off borders.

---

### Sheet 5: Monthly Trends (Dual-Axis Line Chart)
*   **Rows**: `SUM(Sales)` and `SUM(Profit)` (Drag both to Rows).
*   **Columns**: `Order Date` (Right-click, choose **Continuous Month** - the second "Month" option in the list).
*   **Formatting**:
    1.  Right-click the second measure on Rows (`SUM(Profit)`) and select **Dual Axis**.
    2.  Right-click the right axis (Profit axis) and select **Synchronize Axis**. (Do not synchronize if profit scales are too small; keeping them independent is fine here, but label clearly).
    3.  On the Marks card:
        *   For **Sales**: Set Mark Type to **Line**, Color to `#3B82F6` (Electric Blue), size medium.
        *   For **Profit**: Set Mark Type to **Area** (Opacity 20%) or **Line** (Color `#0D9488` Teal).
    4.  Right-click gridlines, select Format, and set Zero lines and Grid lines to `#334155` dotted. Remove borders.
    5.  Rename sheet to `Monthly Revenue & Profit Trend`.

---

### Sheet 6: Sales by Region (Filled Map)
*   **Columns**: *Leave blank* (Tableau generates Longitude automatically)
*   **Rows**: *Leave blank* (Tableau generates Latitude automatically)
*   **Detail**: Drag `State` to **Detail** (Ensures individual Indian states like Maharashtra and Karnataka are drawn).
*   **Color**: Drag `Profit Margin %` or `SUM(Profit)` to **Color**.
    *   *Color Palette*: Choose a custom divergent palette: **Red-Blue diverging** or **Red-Black-Teal** (Custom diverging).
    *   Set Center to `0` so that any loss-making state immediately stands out in vibrant coral/red, and profitable states are styled in deep teal/blue.
*   **Tooltip**: Add `SUM(Sales)`, `SUM(Profit)`, and `Profit Margin %` to tooltip.
*   *Map Background Layer*: Go to Map > Map Layers, and set background style to **Dark** or set to **Normal** with 0% opacity to let the dashboard background show.

---

### Sheet 7: Top 10 Products (Horizontal Bar Chart)
*   **Rows**: Drag `Product Name` to Rows.
*   **Columns**: Drag `SUM(Sales)` to Columns.
*   **Filters**: Drag `Product Name` to Filters > select **Top** tab > select **By field** > set to **Top 10** by `Sales` (Sum).
*   **Sorting**: Click the sort descending icon on the toolbar to show the highest revenue at the top.
*   **Color**: Drag `Profit Status` to **Color** (Enables immediate identification of whether our top-revenue products are profitable—e.g. highlights the Cisco unit and letter opener losses!).
*   **Labels**: Drag `SUM(Sales)` to Label, check "Show mark labels".

---

### Sheet 8: Category-wise Revenue (Donut Chart)
A Donut Chart is built using a dual-axis pie chart:
1.  Double-click in the **Rows** shelf and type `AVG(0.0)`. Repeat this to create a second `AVG(0.0)` in Rows.
2.  Set the Mark type for both to **Pie**.
3.  **For the First Pie (`AVG(0.0)`)**:
    *   Drag `Category` to **Color**.
    *   Drag `Sales` to **Angle** and **Label**.
    *   Increase size.
4.  **For the Second Pie (`AVG(0.0)` - the inner circle)**:
    *   Remove all fields from Color, Angle, and Label.
    *   Set Color to `#1E293B` (the Card Background color).
    *   Drag `Sales` (Sum) to **Label** to display the total company revenue in the center.
    *   Slightly decrease size compared to the first pie.
5.  Right-click the second `AVG(0.0)` on Rows, select **Dual Axis**.
6.  Hide the headers and zero lines.

---

### Sheet 9: Sub-Category Performance (Treemap)
*   **Marks Type**: Set to **Bar** or **Treemap** (Tableau automatically handles this when adding dimension + measures).
*   **Size**: Drag `SUM(Sales)` to **Size** card.
*   **Color**: Drag `Profit Margin %` to **Color**.
*   **Label**: Drag `Sub-Category`, `SUM(Sales)`, and `Profit Margin %` to **Label**.
*   *Why this works*: The size represents market share (revenue), while the color immediately flags structural issues (e.g. Tables will appear as a large, bright red block).

---

### Sheet 10: Profit vs. Sales Analysis (Scatter Plot)
*   **Columns**: Drag `SUM(Sales)` to Columns.
*   **Rows**: Drag `SUM(Profit)` to Rows.
*   **Detail**: Drag `Customer Name` (or `Order ID` / `Product Name`) to **Detail** to plot individual data points.
*   **Color**: Drag `Profit Status` or `Profit Margin %` to **Color** (Use Teal for positive, Coral for negative).
*   **Analytics**: Drag **Trend Line** from the Analytics Pane onto the Linear section of the chart.
*   **Formatting**: Add a light grey border to the circles on the Color card, and set opacity to 70% to make overlapping points readable.

---

## 4. Dashboard Assembly & Layout

For an executive look, organize all components inside **Containers** (never float elements haphazardly).

```
+-----------------------------------------------------------------------------------+
|  [Header]  EXECUTIVE SALES PERFORMANCE & PROFITABILITY DASHBOARD    [Year Filter] |
+-----------------------------------------------------------------------------------+
|  [KPI Cards Row]                                                                  |
|  +-----------------+  +-----------------+  +-----------------+  +---------------+ |
|  |   Total Sales   |  |  Total Profit   |  | Profit Margin % |  | Total Orders  | |
|  |  ₹183,776,052   |  |  ₹22,911,723    |  |     12.5%       |  |     5,009     | |
|  +-----------------+  +-----------------+  +-----------------+  +---------------+ |
+-----------------------------------------------------------------------------------+
|  [Row 1: Geographic & Trend Analysis]                                             |
|  +---------------------------------------+  +-----------------------------------+ |
|  |                                       |  |                                   | |
|  |           Sales by Region             |  |      Monthly Revenue Trend        | |
|  |             (Filled Map)              |  |           (Line Chart)            | |
|  |                                       |  |                                   | |
|  +---------------------------------------+  +-----------------------------------+ |
+-----------------------------------------------------------------------------------+
|  [Row 2: Product & Segment Performance]                                           |
|  +-------------------+  +--------------------+  +-------------------------------+ |
|  |  Category Revenue |  |  Sub-Cat Treemap   |  |     Top 10 Products Sales     | |
|  |   (Donut Chart)   |  | (Size=Sales,Col=PM)|  |      (Horizontal Bar Chart)   | |
|  +-------------------+  +--------------------+  +-------------------------------+ |
+-----------------------------------------------------------------------------------+
|  [Row 3: Profit vs Sales Scatter Plot]                                            |
|  +------------------------------------------------------------------------------+ |
|  |                          Profit vs Sales Scatter Plot                        | |
|  +------------------------------------------------------------------------------+ |
+-----------------------------------------------------------------------------------+
```

### Steps for Assembly:
1.  Set Dashboard Size to **Generic Desktop (1366 x 768)** or **1400 x 900**.
2.  Drag a **Vertical Container** onto the dashboard.
3.  Drag a **Horizontal Container** inside it for the Header (Add Dashboard Title on the left, Filters on the right).
4.  Drag another **Horizontal Container** for the KPI cards. Place the 4 KPI sheets side-by-side. 
5.  Add thin **Blank** spaces between them and set backgrounds to `#1E293B` to make them look like distinct, modern cards.
6.  Create the middle row using a **Horizontal Container** containing the *Sales by Region Map* (width 50%) and the *Monthly Trend Line Chart* (width 50%).
7.  Create the bottom row using a **Horizontal Container** containing the *Donut Chart*, the *Sub-Category Treemap*, and the *Top 10 Products Bar Chart*.
8.  Add the *Scatter Plot* at the very bottom or inside an expandable container.

---

## 5. Adding Interactivity & Filters

To make the dashboard dynamic:
1.  **Dashboard Filters**:
    *   Click on the **Year** filter on the header container. 
    *   Click its dropdown arrow and select **Apply to Worksheets** > **Selected Worksheets** > Check all sheets on the dashboard.
    *   Do the same for **Region**, **Category**, and **Sub-Category** filters.
2.  **Dashboard Actions (Cross-Filtering)**:
    *   Go to Dashboard (on top menu) > **Actions...**
    *   Click **Add Action** > **Filter**.
    *   *Name*: `Cross-Filter on Select`
    *   *Source Sheets*: Check `Sales by Region` and `Category-wise Revenue`.
    *   *Target Sheets*: Check all other sheets.
    *   *Run action on*: **Select**.
    *   *Clearing the selection will*: **Show all values**.
    *   Click OK.
    *   *(Now, clicking on a region like "West India" or "North India" on the map, or "Technology" on the donut chart, will instantly recalculate all KPIs and filter every chart on the dashboard!)*
