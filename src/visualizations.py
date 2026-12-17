import plotly.express as px


def monthly_sales_chart(df):
    monthly = df.groupby("Month")["Sales"].sum().reset_index()

    fig = px.bar(
        monthly,
        x="Month",
        y="Sales",
        title="Monthly Sales Analysis"
    )

    return fig


def monthly_profit_chart(df):
    monthly = df.groupby("Month")["Profit"].sum().reset_index()

    fig = px.bar(
        monthly,
        x="Month",
        y="Profit",
        title="Monthly Profit Analysis"
    )

    return fig


def category_profit_chart(df):
    category = df.groupby("Category")["Profit"].sum().reset_index()

    fig = px.bar(
        category,
        x="Category",
        y="Profit",
        title="Category-wise Profit"
    )

    return fig


def region_profit_chart(df):
    region = df.groupby("Region")["Profit"].sum().reset_index()

    fig = px.bar(
        region,
        x="Region",
        y="Profit",
        title="Region-wise Profit"
    )

    return fig