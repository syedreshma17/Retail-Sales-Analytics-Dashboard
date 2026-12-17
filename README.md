# Retail Sales Analytics Dashboard
## Dashboard Preview

![Retail Sales Dashboard](images/dashboard.png)

## Project Overview
The Retail Sales Analytics Dashboard is an interactive data analytics project developed using Python and Streamlit. It analyzes retail sales data to understand business performance, identify profit trends, and evaluate product, customer, and regional performance.

## Technologies Used
- Python
- Pandas
- Streamlit
- Plotly
- Matplotlib
- Excel

## Dataset
- Dataset: Superstore Retail Dataset
- Total Records: 9,994
- Total Columns: 21

## Key Features
- Business performance KPIs
- Monthly sales and profit analysis
- Category-wise sales and profit analysis
- Region-wise business performance
- Top 5 products by sales
- Top 5 customers by sales
- Loss-making product identification
- Interactive region and category filters

## Key Business Insights
- Technology generated the highest sales and profit among the three product categories.
- The West region recorded the highest sales and profit.
- November recorded the highest monthly sales.
- December recorded the highest monthly profit.
- Furniture generated comparatively lower profit despite substantial sales.
- 301 products had negative overall profit.

## Project Structure
```text
Retail_Sales_Dashboard/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── Superstore.xlsx
│
└── src/
    ├── data_cleaning.py
    ├── analysis.py
    └── visualizations.py
```

## How to Run the Project

1. Clone the repository:
   `git clone https://github.com/syedreshma17/Retail-Sales-Analytics-Dashboard.git`

2. Navigate to the project folder:
   `cd Retail-Sales-Analytics-Dashboard`

3. Install dependencies:
   `pip install -r requirements.txt`

4. Launch the dashboard:
   `python -m streamlit run app.py`

## Project Goal
To transform retail sales data into meaningful business insights through data analysis and interactive visualizations.

## Author
Reshma Syed