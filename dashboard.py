import streamlit as st
import pandas as pd
import plotly.express as px
import mysql.connector

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Retail Intelligence",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# PROFESSIONAL DASHBOARD STYLE
# ==========================================

st.markdown("""
<style>
    .stApp {
        background-color: #f4f7fb;
        color: #172033;
    }

    h1, h2, h3 {
        color: #172033;
        font-family: Arial, sans-serif;
    }

    [data-testid="stMetric"] {
        background: white;
        padding: 18px;
        border-radius: 14px;
        border: 1px solid #e4eaf2;
        box-shadow: 0 3px 12px rgba(0,0,0,0.04);
    }

    [data-testid="stMetricValue"] {
        color: #175cd3;
        font-size: 27px;
        font-weight: 700;
    }

    section[data-testid="stSidebar"] {
        background-color: #eaf1fb;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# DASHBOARD HEADER
# ==========================================

st.title("🛒 AI Retail Intelligence")
st.caption("Professional Retail Sales Analytics Dashboard")
st.markdown(
    "**Python • MySQL • Streamlit • Plotly | Business Intelligence Project**"
)

st.divider()

# ==========================================
# SIDEBAR DATABASE CONNECTION
# ==========================================

st.sidebar.title("⚙️ Dashboard Controls")

password = st.sidebar.text_input(
    "MySQL Root Password",
    type="password"
)

if not password:
    st.info("🔐 Enter your MySQL password in the sidebar to load the dashboard.")
    st.stop()

# ==========================================
# LOAD DATA FROM MYSQL
# ==========================================

try:
    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=password,
        database="ai_retail_intelligence"
    )

    query = """
        SELECT
            InvoiceNo,
            StockCode,
            Description,
            Quantity,
            InvoiceDate,
            UnitPrice,
            CustomerID,
            Country,
            IsCancelled,
            Revenue,
            YearMonth
        FROM retail_sales
    """

    cursor = connection.cursor()
    cursor.execute(query)

    rows = cursor.fetchall()
    columns = [col[0] for col in cursor.description]

    df = pd.DataFrame(rows, columns=columns)

    cursor.close()
    connection.close()

except mysql.connector.Error as error:
    st.error(f"MySQL Error: {error}")
    st.stop()

# ==========================================
# DATA PREPARATION
# ==========================================

df["Revenue"] = pd.to_numeric(df["Revenue"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")

df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"],
    errors="coerce"
)

df["Year"] = df["InvoiceDate"].dt.year

df["Country"] = df["Country"].fillna("Unknown")

df = df[df["IsCancelled"] == 0].copy()

if df.empty:
    st.warning("No sales data available.")
    st.stop()

# ==========================================
# INTERACTIVE FILTERS
# ==========================================

st.sidebar.subheader("📅 Filters")

years = sorted(df["Year"].dropna().unique().astype(int).tolist())

selected_year = st.sidebar.selectbox(
    "Select Year",
    ["All Years"] + years
)

countries = sorted(df["Country"].unique().tolist())

selected_country = st.sidebar.selectbox(
    "Select Country",
    ["All Countries"] + countries
)

filtered_df = df.copy()

if selected_year != "All Years":
    filtered_df = filtered_df[
        filtered_df["Year"] == selected_year
    ]

if selected_country != "All Countries":
    filtered_df = filtered_df[
        filtered_df["Country"] == selected_country
    ]

# ==========================================
# KPI CALCULATIONS
# ==========================================

total_revenue = filtered_df["Revenue"].sum()

total_orders = filtered_df["InvoiceNo"].nunique()

total_customers = filtered_df["CustomerID"].nunique()

total_records = len(filtered_df)

average_order_value = (
    total_revenue / total_orders
    if total_orders > 0
    else 0
)

# ==========================================
# KPI CARDS
# ==========================================

st.subheader("📊 Business Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "💰 Total Revenue",
    f"{total_revenue:,.2f}"
)

col2.metric(
    "📦 Total Orders",
    f"{total_orders:,}"
)

col3.metric(
    "👥 Total Customers",
    f"{total_customers:,}"
)

col4.metric(
    "📋 Sales Records",
    f"{total_records:,}"
)

st.metric(
    "💳 Average Order Value",
    f"{average_order_value:,.2f}"
)

st.divider()

# ==========================================
# MONTHLY SALES TREND
# ==========================================

monthly_sales = (
    filtered_df.groupby("YearMonth", as_index=False)["Revenue"]
    .sum()
    .sort_values("YearMonth")
)

st.subheader("📈 Monthly Sales Performance")

fig_monthly = px.line(
    monthly_sales,
    x="YearMonth",
    y="Revenue",
    markers=True,
    title="Monthly Revenue Trend",
    color_discrete_sequence=["#175cd3"]
)

fig_monthly.update_layout(
    template="plotly_white",
    xaxis_title="Month",
    yaxis_title="Revenue",
    height=420
)

st.plotly_chart(fig_monthly, width="stretch")

# ==========================================
# COUNTRY SALES ANALYSIS
# ==========================================

country_sales = (
    filtered_df.groupby("Country", as_index=False)["Revenue"]
    .sum()
    .sort_values("Revenue", ascending=False)
    .head(10)
)

st.subheader("🌍 Top 10 Countries by Revenue")

fig_country = px.bar(
    country_sales,
    x="Country",
    y="Revenue",
    color="Revenue",
    color_continuous_scale="Blues",
    title="Country-wise Sales Revenue"
)

fig_country.update_layout(
    template="plotly_white",
    height=430
)

st.plotly_chart(fig_country, width="stretch")

# ==========================================
# TOP SELLING PRODUCTS
# ==========================================

product_sales = (
    filtered_df.dropna(subset=["Description"])
    .groupby("Description", as_index=False)["Quantity"]
    .sum()
    .sort_values("Quantity", ascending=False)
    .head(10)
)

st.subheader("🛍️ Top 10 Selling Products")

fig_products = px.bar(
    product_sales,
    x="Quantity",
    y="Description",
    orientation="h",
    color="Quantity",
    color_continuous_scale="Teal",
    title="Top Products by Quantity"
)

fig_products.update_layout(
    template="plotly_white",
    height=480,
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(fig_products, width="stretch")

st.divider()

# ==========================================
# AUTOMATED BUSINESS INSIGHTS
# ==========================================

st.subheader("🤖 Smart Business Insights")

if not country_sales.empty:
    top_country = country_sales.iloc[0]["Country"]

    st.success(
        f"🌍 Highest revenue-generating country: {top_country}"
    )

if not product_sales.empty:
    top_product = product_sales.iloc[0]["Description"]

    st.info(
        f"🛍️ Best-selling product by quantity: {top_product}"
    )

if not monthly_sales.empty:
    best_month = monthly_sales.loc[
        monthly_sales["Revenue"].idxmax(),
        "YearMonth"
    ]

    st.warning(
        f"📈 Highest sales month: {best_month}"
    )

st.write(
    f"💰 Average Order Value: {average_order_value:,.2f}"
)

st.divider()

# ==========================================
# DETAILED REPORTS
# ==========================================

st.subheader("📋 Detailed Business Reports")

tab1, tab2, tab3 = st.tabs([
    "Monthly Sales",
    "Country Revenue",
    "Top Products"
])

with tab1:
    st.dataframe(
        monthly_sales,
        use_container_width=True
    )

with tab2:
    st.dataframe(
        country_sales,
        use_container_width=True
    )

with tab3:
    st.dataframe(
        product_sales,
        use_container_width=True
    )

# ==========================================
# DOWNLOAD REPORTS
# ==========================================

st.subheader("📥 Download Reports")

col1, col2, col3 = st.columns(3)

with col1:
    st.download_button(
        "Download Monthly Sales",
        monthly_sales.to_csv(index=False),
        "monthly_sales_report.csv",
        "text/csv"
    )

with col2:
    st.download_button(
        "Download Country Revenue",
        country_sales.to_csv(index=False),
        "country_revenue_report.csv",
        "text/csv"
    )

with col3:
    st.download_button(
        "Download Top Products",
        product_sales.to_csv(index=False),
        "top_products_report.csv",
        "text/csv"
    )

st.divider()

st.success("✅ AI Retail Intelligence Dashboard Loaded Successfully!")

st.caption(
    "AI Retail Intelligence | Python • MySQL • Streamlit • Plotly"
)