# 🛒 AI Retail Intelligence Dashboard

## 🚀 Live Project Demo

### 📊 AI Retail Intelligence | Excel & CSV Analytics Dashboard

**🌐 https://shruti-ai-retail-analytics.streamlit.app/**

🔗 https://shruti-ai-retail-analytics.streamlit.app/

Experience the AI Retail Intelligence Dashboard online.

The live application allows users to:

- Upload Excel and CSV datasets.
- Explore interactive retail analytics.
- Analyse sales, revenue, and product performance.
- Identify top-performing products and categories.
- Generate automatic rule-based business insights.
- Analyse monthly sales trends and revenue growth.
- Download analytical reports.

**No MySQL database connection is required for this live demo.**

> **Note:** This application is hosted on Streamlit Community Cloud.
> If the application is sleeping due to inactivity, click
> **"Yes, get this app back up!"** to launch the dashboard.

---

## 📌 Project Overview

AI Retail Intelligence is an end-to-end Retail Sales Data Analytics
and Business Intelligence project developed using Python, Pandas,
MySQL, SQL, Streamlit, and Plotly.

The project processes retail transaction data, performs SQL-based
business analysis, and presents insights through interactive dashboards.

It provides two dashboard options:

1. MySQL-Based Retail Intelligence Dashboard
2. Excel/CSV Upload & Analytics Dashboard (Without MySQL)

Users can analyse sales performance, product demand, customer activity,
country-wise revenue, and monthly sales trends.

The Excel/CSV dashboard also supports custom datasets, interactive
visualisations, automatic business insights, and downloadable reports.

---

## 🎯 Project Objectives

- Clean and preprocess retail transaction data.
- Store processed data in a MySQL database.
- Analyse business performance using SQL.
- Identify top-selling products.
- Analyse country-wise revenue.
- Track monthly sales trends.
- Build interactive business intelligence dashboards.
- Support custom Excel and CSV datasets.
- Generate automatic business insights.
- Analyse month-over-month revenue growth.
- Export analysis reports in CSV and Excel formats.
- Provide analytics without requiring MySQL.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Data processing and analysis |
| Pandas | Data cleaning and transformation |
| MySQL | Database management |
| MySQL Connector | Python and MySQL integration |
| SQL | Business data analysis |
| Streamlit | Interactive dashboard development |
| Plotly | Interactive data visualisation |
| OpenPyXL | Excel file processing |
| VS Code | Development environment |
| GitHub | Version control and project hosting |

---

## 📁 GitHub Repository Structure

```text
AI_RETAIL_INTELLIGENCE/
│
├── main.py
├── import_mysql.py
├── dashboard.py
├── upload_dashboard.py
├── custom_analysis.py
├── retail_sales_analysis.sql
├── requirements.txt
├── .gitignore
├── README.md
└── AI Retail Intelligence.pdf
```

The GitHub repository contains the main application scripts.

The local development project also includes additional folders
for scripts, custom reports, and processed datasets.

---

## 🔄 Project Workflow

### 1. Data Cleaning

Retail transaction data is cleaned and processed using Python and Pandas.

The data preparation process includes:

- Handling missing values.
- Processing invoice dates.
- Identifying cancelled transactions.
- Calculating sales revenue.
- Preparing cleaned retail data.
- Generating monthly and country-wise reports.

Processed datasets can be saved locally for further analysis.

### 2. MySQL Database Integration

A MySQL database named `ai_retail_intelligence` is used.

The cleaned dataset is imported into the `retail_sales` table
using Python and MySQL Connector.

**Total Imported Records: 524,878**

### 3. SQL Business Analysis

SQL queries are used to analyse:

- Total sales revenue
- Total orders
- Total customers
- Top-selling products
- Top countries by revenue
- Monthly sales trends
- Average order value
- Cancelled orders
- Year-wise revenue

SQL queries are stored in:

`retail_sales_analysis.sql`

---

## 📊 Dashboard 1: MySQL Retail Intelligence

The MySQL-based Streamlit dashboard provides:

- Business performance KPI cards
- Total revenue analysis
- Total orders and customers
- Monthly sales trend charts
- Top 10 countries by revenue
- Top-selling products
- Year and country filters
- Automated business insights
- Downloadable CSV reports

This dashboard uses MySQL as its data source.

---

## 📂 Dashboard 2: Excel/CSV Upload Analytics

The Excel/CSV Upload Dashboard allows users to analyse
their own datasets without connecting to MySQL.

### Key Features

#### 📂 Excel and CSV Upload

Users can upload:

- CSV files (.csv)
- Excel files (.xlsx)

The dashboard automatically reads the uploaded dataset.

#### 📋 Data Preview

Displays the uploaded data in an interactive table.

#### 📊 Dataset Overview

Automatically calculates:

- Total rows
- Total columns
- Missing values

#### 💰 Automatic Data Analysis

Users can select a numeric column such as:

- Revenue
- Sales
- Quantity

The dashboard calculates:

- Total value
- Average value
- Maximum value

#### 🏆 Top 10 Products / Categories

The dashboard identifies the top 10 categories based
on the selected numeric metric.

Visualisations include:

- Interactive horizontal bar chart
- Top 10 distribution pie chart
- Top 10 data table

#### 📈 Numeric Distribution

An interactive histogram displays the distribution
of the selected numeric values.

#### 📑 Statistical Summary

The dashboard generates descriptive statistics
for the uploaded dataset.

---

## 🤖 Automatic Business Insights

The Excel/CSV dashboard generates rule-based business insights.

These include:

- Highest-performing product or category
- Lowest-performing product or category
- Average value per category
- Business recommendations
- Downloadable business insights report

Recommendations encourage users to review high-performing
categories and investigate lower-performing categories.

These insights are generated using Python and Pandas.

**Note:** This feature uses rule-based analytics rather than
a generative AI model or paid AI API.

---

## 📅 Monthly Sales Trend Analysis

The dashboard supports monthly analysis when the uploaded
dataset contains a suitable date or month column.

### Features

- Monthly revenue or quantity aggregation
- Interactive monthly trend line chart
- Highest-performing month
- Lowest-performing month
- Month-over-month growth percentage
- Interactive monthly growth chart
- Monthly trend data table
- Automatic monthly insights
- Downloadable monthly trend report

### Month-over-Month Growth

Monthly growth is calculated using:

```text
Growth (%) =
((Current Month - Previous Month) / Previous Month) × 100
```

The first month does not have a growth percentage because
there is no previous month for comparison.

Growth is calculated between available monthly observations.
Missing months are not automatically filled with zero.

---

## 📥 Downloadable Reports

The Excel/CSV dashboard supports:

| Report | Format |
|--------|--------|
| Full Category Analysis | CSV |
| Top 10 Analysis | CSV |
| Business Insights | TXT |
| Monthly Trend Analysis | CSV |
| Uploaded Dataset | Excel |

Users can download the reports directly from the dashboard.

---

## 📊 Project Results

The following results are from the retail dataset analysis.

| Business Metric | Result |
|-----------------|--------|
| Total Records | 524,878 |
| Total Revenue | 10,642,110.80 |
| Total Orders | 19,960 |
| Total Customers | 4,338 |
| Average Order Value | 533.17 |

These results represent the complete dataset without
additional year or country filters.

---

## 💡 Key Business Insights

### 🌍 Country Performance

The United Kingdom generates the highest sales revenue
in the analysed retail dataset.

### 🛍️ Product Performance

PAPER CRAFT, LITTLE BIRDIE is the top-selling product
by quantity.

### 📈 Monthly Sales

November 2011 recorded the highest monthly sales revenue.

### 👥 Customer Analysis

The dataset contains 4,338 unique customers in the
non-cancelled sales analysis.

---

## 📊 Custom Dataset Analysis Results

### Product Quantity Analysis

Using `product_sales.csv`:

| Metric | Result |
|--------|--------|
| Total Product Rows | 4,026 |
| Total Quantity | 5,572,420 |
| Average Quantity | 1,384.11 |
| Maximum Quantity | 80,995 |
| Missing Values | 0 |

These values represent product quantities, not revenue.

### Monthly Revenue Analysis

Using `monthly_sales.csv`:

| Metric | Result |
|--------|--------|
| Total Monthly Records | 13 |
| Total Revenue | 10,642,110.80 |
| Average Monthly Revenue | 818,623.91 |
| Maximum Monthly Revenue | 1,503,866.78 |
| Highest Revenue Month | November 2011 |
| Lowest Revenue Month | February 2011 |

These results demonstrate the monthly trend analysis feature.

---

## 🚀 How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/shruti10it/AI_RETAIL_INTELLIGENCE.git
```

Move into the project directory:

```bash
cd AI_RETAIL_INTELLIGENCE
```

### Step 2: Install Dependencies

Make sure Python is installed.

Run:

```bash
python -m pip install -r requirements.txt
```

The main dependencies include:

- pandas
- mysql-connector-python
- streamlit
- plotly
- openpyxl

---

## 💻 Option 1: Run Excel/CSV Dashboard

This option does not require MySQL.

Run:

```bash
python -m streamlit run upload_dashboard.py
```

The dashboard opens in a web browser.

### How to Use

1. Open the dashboard.
2. Upload an Excel or CSV file.
3. Select the numeric metric.
4. Select a category column.
5. Explore interactive charts.
6. Review automatic business insights.
7. Download analysis reports.

For monthly analysis:

1. Upload a dataset containing a date or month column.
2. Select the revenue or sales metric.
3. Select the date column.
4. Explore monthly trends and growth.
5. Download the monthly trend report.

---

## 🗄️ Option 2: Run MySQL Dashboard

### Step 1: Configure MySQL

Create the database:

```sql
CREATE DATABASE IF NOT EXISTS ai_retail_intelligence;
```

Create the `retail_sales` table using the schema
required by `import_mysql.py`.

### Step 2: Process Retail Data

Run:

```bash
python main.py
```

This processes the retail dataset and generates reports.

The required source dataset must be available locally.

### Step 3: Import Data into MySQL

Run:

```bash
python import_mysql.py
```

Enter the MySQL password when prompted.

### Step 4: Launch MySQL Dashboard

Run:

```bash
python -m streamlit run dashboard.py
```

The dashboard opens in a web browser.

Enter the MySQL password in the dashboard sidebar
to load the database reports.

---

## 🧪 Local Development Notes

The local development project uses a `scripts` folder.

When running the Excel/CSV dashboard from the local
`ai-retail-intelligence` project directory, use:

```bash
python -m streamlit run scripts/upload_dashboard.py
```

When running it from the parent `AI_RETAIL_INTELLIGENCE`
directory, use:

```bash
python -m streamlit run ai-retail-intelligence/scripts/upload_dashboard.py
```

The correct command depends on the current working directory
and the location of the Python file.

---

## 🔐 Security Notes

- Do not hardcode MySQL passwords.
- Do not upload passwords or credentials to GitHub.
- Keep `.env` and secrets files private.
- Review datasets before publishing them.
- Avoid uploading customer-level personal information.
- Use environment variables or secure secrets management.
- Do not commit private database credentials.

---

## 🔮 Future Improvements

- Sales forecasting using machine learning
- Customer segmentation
- Product recommendation analysis
- Advanced inventory insights
- Automated anomaly detection
- Advanced interactive filters
- Additional business intelligence reports

---

## ✅ Project Status

**Core retail analytics project completed.**

**Excel/CSV Dashboard deployed on Streamlit Community Cloud.**

The following features have been tested locally:

- Excel/CSV Upload Dashboard
- Product Quantity Analysis
- Top 10 Product Charts
- Monthly Revenue Analysis
- Month-over-Month Growth
- Automatic Business Insights
- Interactive Data Visualisation
- Statistical Summary

The project demonstrates practical skills in:

- Python programming
- Data cleaning
- SQL analytics
- Database integration
- Business intelligence
- Interactive dashboard development
- Data visualisation
- Report generation
- Cloud application deployment

---

## ⭐ Project Summary

AI Retail Intelligence combines SQL-based retail analysis
with flexible Excel/CSV analytics.

The project demonstrates how Python, Pandas, MySQL,
Streamlit, and Plotly can be used to build interactive
business intelligence dashboards.

The Excel/CSV dashboard also allows users to perform
custom analysis without requiring a database connection.

### 🌐 Live Dashboard

**https://shruti-ai-retail-analytics.streamlit.app/**

---

⭐ **AI Retail Intelligence Dashboard**

Built using Python, Pandas, MySQL, Streamlit, and Plotly.
