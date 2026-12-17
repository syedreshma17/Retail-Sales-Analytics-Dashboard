def category_analysis(df):
    return df.groupby("Category")[["Sales", "Profit"]].sum()


def region_analysis(df):
    return df.groupby("Region")[["Sales", "Profit"]].sum()


def monthly_analysis(df):
    df["Month"] = df["Order Date"].dt.month

    return df.groupby("Month")[["Sales", "Profit"]].sum().sort_index()


def top_products(df):
    return (
        df.groupby("Product Name")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )


def top_customers(df):
    return (
        df.groupby("Customer Name")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )


def loss_products(df):
    product_profit = df.groupby("Product Name")["Profit"].sum()

    return product_profit[product_profit < 0].sort_values()