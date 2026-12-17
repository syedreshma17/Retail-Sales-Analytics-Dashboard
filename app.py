
import streamlit as st
import pandas as pd

from src.data_cleaning import load_data
from src.analysis import (
    category_analysis,
    region_analysis,
    monthly_analysis,
    top_products,
    top_customers,
    loss_products
)
from src.visualizations import (
    monthly_sales_chart,
    monthly_profit_chart,
    category_profit_chart,
    region_profit_chart
)

st.set_page_config(
    page_title="Retail Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("Retail Sales Analytics Dashboard")
st.write("Explore sales, profit, products and customer performance.")

# Load dataset
df = load_data()

# Add month column
df["Month"] = df["Order Date"].dt.month

# Sidebar filters
st.sidebar.header("Dashboard Filters")

regions = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

categories = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

filtered_df = df[
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories))
]

# KPI metrics
st.subheader("Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"${filtered_df['Sales'].sum():,.2f}")
col2.metric("Total Profit", f"${filtered_df['Profit'].sum():,.2f}")
col3.metric("Total Orders", f"{filtered_df['Order ID'].nunique():,}")
col4.metric("Total Customers", f"{filtered_df['Customer ID'].nunique():,}")

# Monthly analysis
st.subheader("Monthly Performance")

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        monthly_sales_chart(filtered_df),
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        monthly_profit_chart(filtered_df),
        use_container_width=True
    )

# Category and region charts
st.subheader("Category and Region Performance")

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        category_profit_chart(filtered_df),
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        region_profit_chart(filtered_df),
        use_container_width=True
    )

# Top products and customers
st.subheader("Top 5 Products and Customers")

col1, col2 = st.columns(2)

with col1:
    st.write("Top Products by Sales")
    st.bar_chart(
        top_products(filtered_df)
    )

with col2:
    st.write("Top Customers by Sales")
    st.bar_chart(
        top_customers(filtered_df)
    )

# Loss-making products
st.subheader("Loss-Making Products")

st.write("Products with negative total profit.")

st.dataframe(
    loss_products(filtered_df).reset_index(),
    use_container_width=True
)

# Category analysis table
st.subheader("Category-wise Business Analysis")
st.dataframe(
    category_analysis(filtered_df),
    use_container_width=True
)

# Region analysis table
st.subheader("Region-wise Business Analysis")
st.dataframe(
    region_analysis(filtered_df),
    use_container_width=True
)

st.success("Dashboard loaded successfully!")
