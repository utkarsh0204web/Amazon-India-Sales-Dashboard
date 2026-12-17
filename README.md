# Amazon India Sales Dashboard

## Project Overview

An interactive sales analytics dashboard developed using Python and Streamlit as part of the Sapphire IQ internship project.

The dashboard helps business managers understand sales, profitability, product performance, order status, payment methods, fulfillment methods, and geographic performance.

## Project Objectives

- Overall Sales and Profit Performance
- Category and Product Performance
- Order Status and Revenue Loss Analysis
- Payment and Fulfillment Analysis
- Geographic Performance Analysis

## Technologies Used

- Python
- Pandas
- Streamlit
- Plotly
- Openpyxl
- CSS
- Visual Studio Code

## Dataset Information

- Total Records: 10,000
- Original Columns: 13
- File Format: Excel (.xlsx)

## Key Features

- 12 KPI Cards
- 14 Interactive Charts
- Monthly Sales and Profit Trends
- Top 10 Products by Sales
- Category-wise Performance
- Returns and Cancellation Analysis
- Payment and Fulfillment Analysis
- State-wise Performance
- Interactive Date, Category, State and Order Status Filters
- Automatic Business Insights
- Amazon-inspired Dashboard Design

## Project Structure

```text
Amazon-Sales-Dashboard/
├── app.py
├── amazon_sales.xlsx
├── requirements.txt
└── README.md
```

## How to Run the Project

### Step 1: Install Required Libraries

```bash
python -m pip install -r requirements.txt
```

### Step 2: Run the Dashboard

```bash
python -m streamlit run app.py
```

### Step 3: Open in Browser

```text
http://localhost:8501
```

## Calculation Methodology

Sales and profit calculations include all selected order statuses. Return and cancellation rates are calculated using unique order counts.

These figures represent recorded sales and profit rather than confirmed realised revenue. Actual financial losses from returns and cancellations are not separately calculated.

## Conclusion

This project transforms raw sales data into meaningful business insights through an interactive and user-friendly dashboard, supporting data-driven decision-making.

## Developer

**Utkarsh Gupta**

B.Tech Computer Science and Engineering

Sharda University

**Internship:** Sapphire IQ