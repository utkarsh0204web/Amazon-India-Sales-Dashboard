import pandas as pd
import streamlit as st
import plotly.express as px
# Dashboard setup
st.set_page_config(
    page_title="Amazon India Sales Dashboard",
    layout="wide"
)
# Professional Dashboard Styling
st.markdown("""
<style>

.stApp {
    background-color: #F2F4F7;
}

[data-testid="stSidebar"] {
    background-color: #232F3E;
}

[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p {
    color: white;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border-left: 5px solid #FF9900;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.08);
}

[data-testid="stMetricLabel"] p {
    color: #555555;
    font-size: 16px;
}

[data-testid="stMetricValue"] {
    color: #232F3E;
    font-size: 30px;
    font-weight: bold;
}

[data-testid="stMain"] h1,
[data-testid="stMain"] h2,
[data-testid="stMain"] h3,
[data-testid="stMain"] h1 span,
[data-testid="stMain"] h2 span,
[data-testid="stMain"] h3 span {
    color: #232F3E !important;
}
</style>
""", unsafe_allow_html=True)

# Chart colours
px.defaults.color_discrete_sequence = [
    "#FF9900",
    "#232F3E",
    "#00A8E1",
    "#2E8B57",
    "#E74C3C",
    "#8E44AD"
]
# Read dataset
df = pd.read_excel("amazon_sales.xlsx")

# Data cleaning
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
# Dashboard Filters
st.sidebar.header("Dashboard Filters")

# Date Range Filter
date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(
        df["Order_Date"].min().date(),
        df["Order_Date"].max().date()
    ),
    min_value=df["Order_Date"].min().date(),
    max_value=df["Order_Date"].max().date()
)

# Category Filter
categories = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

# State Filter
states = st.sidebar.multiselect(
    "Select State",
    options=sorted(df["Ship_State"].unique()),
    default=sorted(df["Ship_State"].unique())
)

# Order Status Filter
statuses = st.sidebar.multiselect(
    "Select Order Status",
    options=sorted(df["Order_Status"].unique()),
    default=sorted(df["Order_Status"].unique())
)

# Check date selection
if len(date_range) != 2:
    st.warning("Please select a complete date range.")
    st.stop()

# Apply Filters
df = df[
    (df["Category"].isin(categories)) &
    (df["Ship_State"].isin(states)) &
    (df["Order_Status"].isin(statuses)) &
    (df["Order_Date"].dt.date >= date_range[0]) &
    (df["Order_Date"].dt.date <= date_range[1])
].copy()

# Check empty data
if df.empty:
    st.warning("No data found for selected filters.")
    st.stop()

# Dashboard title
st.title("🛒 Amazon India Sales Dashboard")

st.caption(
    "Interactive Business Intelligence & Sales Analytics Dashboard"
)

st.divider()

st.subheader("Overall Sales & Profit Performance")

# KPI calculations
total_sales = df["Total_Sales_INR"].sum()
total_profit = df["Profit_INR"].sum()
total_orders = df["Order_ID"].nunique()
total_units = df["Quantity"].sum()

avg_order_value = total_sales / total_orders
profit_margin = (total_profit / total_sales) * 100 if total_sales != 0 else 0

# Create KPI cards
col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"₹{total_sales:,.2f}")
col2.metric("Total Profit", f"₹{total_profit:,.2f}")
col3.metric("Total Orders", total_orders)

col4, col5, col6 = st.columns(3)

col4.metric("Total Units Sold", total_units)
col5.metric("Average Order Value", f"₹{avg_order_value:,.2f}")
col6.metric("Profit Margin", f"{profit_margin:.2f}%")
# Monthly Sales and Profit Trend
st.subheader("Monthly Sales & Profit Trend")

# Extract month from order date
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

# Calculate monthly sales and profit
monthly_data = df.groupby("Month")[
    ["Total_Sales_INR", "Profit_INR"]
].sum().reset_index()

# Create line chart
fig = px.line(
    monthly_data,
    x="Month",
    y=["Total_Sales_INR", "Profit_INR"],
    markers=True,
    title="Monthly Sales and Profit Analysis",
    labels={
        "Month": "Month",
        "value": "Amount (INR)",
        "variable": "Performance"
    }
)

# Display chart
st.plotly_chart(fig)
# Category and Product Performance
st.header("Category & Product Performance")

# Category-wise calculations
category_data = df.groupby("Category")[
    ["Total_Sales_INR", "Profit_INR", "Quantity"]
].sum().reset_index()

# Create two columns
col1, col2 = st.columns(2)

# Category-wise Sales
fig1 = px.bar(
    category_data,
    x="Category",
    y="Total_Sales_INR",
    color="Category",
    title="Category-wise Sales"
)
col1.plotly_chart(fig1)

# Category-wise Profit
fig2 = px.bar(
    category_data,
    x="Category",
    y="Profit_INR",
    color="Category",
    title="Category-wise Profit"
)
col2.plotly_chart(fig2)

# Create two more columns
col3, col4 = st.columns(2)

# Category-wise Units Sold
fig3 = px.bar(
    category_data,
    x="Category",
    y="Quantity",
    color="Category",
    title="Category-wise Units Sold"
)
col3.plotly_chart(fig3)

# Top 10 Products
top_products = df.groupby("Product")[
    "Total_Sales_INR"
].sum().nlargest(10).reset_index()

fig4 = px.bar(
    top_products,
    x="Total_Sales_INR",
    y="Product",
    orientation="h",
    title="Top 10 Products by Sales"
)
fig4.update_yaxes(autorange="reversed")

col4.plotly_chart(fig4)
# Order Status and Revenue Loss
st.header("Order Status & Revenue Loss")

# Calculate order status
delivered = df[df["Order_Status"] == "Delivered"]["Order_ID"].nunique()
shipped = df[df["Order_Status"] == "Shipped"]["Order_ID"].nunique()
returned = df[df["Order_Status"] == "Returned"]["Order_ID"].nunique()
cancelled = df[df["Order_Status"] == "Cancelled"]["Order_ID"].nunique()

# Calculate percentage
return_rate = (returned / total_orders) * 100
cancel_rate = (cancelled / total_orders) * 100

# Order status KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Delivered Orders", delivered)
col2.metric("Shipped Orders", shipped)
col3.metric("Returned Orders", returned)
col4.metric("Cancelled Orders", cancelled)

# Rate KPI cards
col5, col6 = st.columns(2)

col5.metric("Return Rate", f"{return_rate:.2f}%")
col6.metric("Cancellation Rate", f"{cancel_rate:.2f}%")

# Order Status Pie Chart
status_data = df.groupby("Order_Status")["Order_ID"].nunique().reset_index()

fig5 = px.pie(
    status_data,
    names="Order_Status",
    values="Order_ID",
    title="Order Status Distribution",
    hole=0.4
)

# Category-wise Returns and Cancellations
loss_data = df[df["Order_Status"].isin(["Returned", "Cancelled"])]

loss_summary = loss_data.groupby(
    ["Category", "Order_Status"]
)["Order_ID"].nunique().reset_index()

fig6 = px.bar(
    loss_summary,
    x="Category",
    y="Order_ID",
    color="Order_Status",
    barmode="group",
    title="Category-wise Returns & Cancellations"
)

col7, col8 = st.columns(2)

col7.plotly_chart(fig5)
col8.plotly_chart(fig6)
# Payment and Fulfillment Analysis
st.header("Payment & Fulfillment Analysis")

# Payment method calculations
payment_data = df.groupby("Payment_Method")[
    ["Total_Sales_INR", "Profit_INR"]
].sum().reset_index()

col1, col2 = st.columns(2)

# Sales by Payment Method
fig7 = px.pie(
    payment_data,
    names="Payment_Method",
    values="Total_Sales_INR",
    title="Sales by Payment Method",
    hole=0.4
)

col1.plotly_chart(fig7)

# Profit by Payment Method
fig8 = px.bar(
    payment_data,
    x="Payment_Method",
    y="Profit_INR",
    color="Payment_Method",
    title="Profit by Payment Method"
)

col2.plotly_chart(fig8)

# Fulfillment method calculations
fulfillment_data = df.groupby("Fulfillment")[
    ["Total_Sales_INR", "Profit_INR"]
].sum().reset_index()

col3, col4 = st.columns(2)

# Sales by Fulfillment Method
fig9 = px.bar(
    fulfillment_data,
    x="Fulfillment",
    y="Total_Sales_INR",
    color="Fulfillment",
    title="Sales by Fulfillment Method"
)

col3.plotly_chart(fig9)

# Profit by Fulfillment Method
fig10 = px.bar(
    fulfillment_data,
    x="Fulfillment",
    y="Profit_INR",
    color="Fulfillment",
    title="Profit by Fulfillment Method"
)

col4.plotly_chart(fig10)
# Geographic Performance
st.header("Geographic Performance")

# State-wise calculations
state_data = df.groupby("Ship_State").agg(
    Sales=("Total_Sales_INR", "sum"),
    Profit=("Profit_INR", "sum"),
    Orders=("Order_ID", "nunique")
).reset_index()

col1, col2 = st.columns(2)

# State-wise Sales
fig11 = px.bar(
    state_data.sort_values("Sales", ascending=False),
    x="Ship_State",
    y="Sales",
    color="Ship_State",
    title="State-wise Sales"
)

col1.plotly_chart(fig11)

# State-wise Profit
fig12 = px.bar(
    state_data.sort_values("Profit", ascending=False),
    x="Ship_State",
    y="Profit",
    color="Ship_State",
    title="State-wise Profit"
)

col2.plotly_chart(fig12)

# State-wise Orders
fig13 = px.bar(
    state_data.sort_values("Orders", ascending=False),
    x="Ship_State",
    y="Orders",
    color="Ship_State",
    title="State-wise Orders"
)

st.plotly_chart(fig13)
# Automatic Business Insights
st.divider()
st.header("💡 Key Business Insights")

# Find best performing categories
best_category = category_data.loc[
    category_data["Total_Sales_INR"].idxmax(), "Category"
]

best_profit_category = category_data.loc[
    category_data["Profit_INR"].idxmax(), "Category"
]

# Find best product
best_product = top_products.iloc[0]["Product"]

# Find best performing state
best_state = state_data.loc[
    state_data["Sales"].idxmax(), "Ship_State"
]

# Find most used payment method
best_payment = df.groupby("Payment_Method")["Order_ID"].nunique().idxmax()

# Combined return and cancellation rate
loss_rate = return_rate + cancel_rate

# Display insights
st.success(f"Highest Sales Category: {best_category}")

st.success(f"Highest Profit Category: {best_profit_category}")

st.info(f"Best-Selling Product by Revenue: {best_product}")

st.info(f"Highest Sales State: {best_state}")

st.info(f"Most Used Payment Method: {best_payment}")

st.warning(f"Combined Return & Cancellation Rate: {loss_rate:.2f}%")

st.caption("Insights are based on the currently selected filters.")

# Dashboard Footer
st.divider()

st.caption("Amazon India Sales Dashboard | Developed by Utkarsh Gupta")