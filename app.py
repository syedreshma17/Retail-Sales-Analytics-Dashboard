
import streamlit as st

from src.data_cleaning import load_data
from src.analysis import (
    category_analysis,
    region_analysis,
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

# Page settings
st.set_page_config(
    page_title="Retail Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# Custom design
st.markdown("""
<style>
.stApp {
    background-color: #F4F6FC;
}
[data-testid="stSidebar"] {
    background-color: #17233F;
}
[data-testid="stSidebar"] * {
    color: white !important;
}
.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #17233F;
}
.subtitle {
    color: #64748B;
    font-size: 15px;
}
.kpi-card {
    padding: 20px;
    border-radius: 15px;
    min-height: 125px;
    box-shadow: 0 3px 12px rgba(0,0,0,0.06);
}
.kpi-label {
    font-size: 15px;
    font-weight: 600;
    color: #334155;
}
.kpi-value {
    font-size: 27px;
    font-weight: 800;
    color: #17233F;
    margin-top: 10px;
}
.section-title {
    font-size: 22px;
    font-weight: 750;
    color: #17233F;
    padding-top: 12px;
}
</style>
""", unsafe_allow_html=True)

# Load data
df = load_data()
df["Month"] = df["Order Date"].dt.month

# Sidebar
st.sidebar.title("🛒 Retail Analytics")
st.sidebar.caption("Business Performance Dashboard")
st.sidebar.divider()

st.sidebar.subheader("Dashboard Filters")

regions = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

categories = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

st.sidebar.divider()
st.sidebar.caption("Retail Sales Analytics | Python Project")

# Filter data
filtered_df = df[
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories))
]

# Dashboard heading
st.markdown(
    '<div class="main-title">📊 Retail Sales Analytics Dashboard</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Turn retail data into meaningful business insights.</div>',
    unsafe_allow_html=True
)

if filtered_df.empty:
    st.warning("No data available. Please select at least one region and category.")
    st.stop()

# KPI calculations
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_customers = filtered_df["Customer ID"].nunique()

st.markdown('<div class="section-title">Business Overview</div>', unsafe_allow_html=True)

# KPI cards
col1, col2, col3, col4 = st.columns(4)

kpis = [
    (col1, "💰 Total Sales", f"${total_sales:,.2f}", "#DBEAFE"),
    (col2, "📈 Total Profit", f"${total_profit:,.2f}", "#D1FAE5"),
    (col3, "📦 Total Orders", f"{total_orders:,}", "#EDE9FE"),
    (col4, "👥 Total Customers", f"{total_customers:,}", "#FFEDD5")
]

for col, label, value, color in kpis:
    with col:
        st.markdown(f"""
        <div class="kpi-card" style="background-color:{color};">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
        </div>
        """, unsafe_allow_html=True)

# Monthly performance
st.markdown('<div class="section-title">Monthly Sales & Profit Performance</div>', unsafe_allow_html=True)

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

# Category and region performance
st.markdown('<div class="section-title">Category & Regional Analysis</div>', unsafe_allow_html=True)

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
st.markdown('<div class="section-title">Top Products & Customers</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.subheader("🏆 Top 5 Products by Sales")
    st.bar_chart(top_products(filtered_df))

with col2:
    st.subheader("👥 Top 5 Customers by Sales")
    st.bar_chart(top_customers(filtered_df))

# Loss-making products
with st.expander("📉 View Loss-Making Products"):
    loss_df = loss_products(filtered_df).reset_index()
    st.caption(f"Products with negative overall profit: {len(loss_df):,}")
    st.dataframe(loss_df, use_container_width=True, hide_index=True)

# Business analysis tables
with st.expander("📊 View Detailed Business Analysis"):
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Category-wise Performance")
        st.dataframe(
            category_analysis(filtered_df),
            use_container_width=True
        )

    with col2:
        st.subheader("Region-wise Performance")
        st.dataframe(
            region_analysis(filtered_df),
            use_container_width=True
        )
# Key insights
st.markdown('<div class="section-title">💡 Key Business Insights</div>', unsafe_allow_html=True)

category_data = category_analysis(filtered_df)
region_data = region_analysis(filtered_df)

best_category = category_data["Sales"].idxmax()
best_region = region_data["Sales"].idxmax()

monthly_sales = filtered_df.groupby("Month")["Sales"].sum()
monthly_profit = filtered_df.groupby("Month")["Profit"].sum()

month_names = {
    1: "January", 2: "February", 3: "March",
    4: "April", 5: "May", 6: "June",
    7: "July", 8: "August", 9: "September",
    10: "October", 11: "November", 12: "December"
}

best_sales_month = month_names[monthly_sales.idxmax()]
best_profit_month = month_names[monthly_profit.idxmax()]

st.markdown(f"""
- 🏆 **{best_category}** generated the highest sales among the selected categories.
- 🌍 **{best_region}** recorded the highest sales among the selected regions.
- 📊 **{best_sales_month}** had the highest monthly sales.
- 💰 **{best_profit_month}** had the highest monthly profit.
""")

st.divider()
st.caption("Retail Sales Analytics Dashboard | Built using Python, Pandas, Streamlit and Plotly")
