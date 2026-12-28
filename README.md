# 🛒 AI Retail Intelligence Dashboard

## 📌 Project Overview

AI Retail Intelligence is an end-to-end Retail Sales Data Analytics project developed using Python, MySQL, Streamlit, and Plotly.

The project processes retail transaction data, stores cleaned records in a MySQL database, performs SQL-based business analysis, and presents insights through an interactive dashboard.

The dashboard helps users understand sales performance, customer activity, product demand, and country-wise revenue.

## 🎯 Project Objectives

- Clean and preprocess retail transaction data.
- Store processed data in a MySQL database.
- Analyse sales performance using SQL.
- Identify top-selling products.
- Analyse country-wise revenue.
- Track monthly sales trends.
- Build an interactive business intelligence dashboard.
- Generate automated business insights.
- Export sales reports as CSV files.

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Data processing and analysis |
| Pandas | Data cleaning and transformation |
| MySQL | Database management |
| MySQL Connector | Python and MySQL integration |
| SQL | Business data analysis |
| Streamlit | Interactive dashboard |
| Plotly | Data visualisation |
| VS Code | Development environment |

## 📁 Project Structure

```text
AI_RETAIL_INTELLIGENCE/
│
├── data/
│   ├── raw/
│   └── processed/
│       ├── retail_cleaned.csv
│       ├── retail_excluded.csv
│       ├── monthly_sales.csv
│       └── top_countries.csv
│
├── main.py
├── import_mysql.py
├── dashboard.py
├── retail_sales_analysis.sql
└── README.md
```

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

Output files are stored in the `data/processed/` folder.

### 2. MySQL Database Integration

A MySQL database named `ai_retail_intelligence` is created.

The cleaned dataset is imported into the `retail_sales` table using Python and MySQL Connector.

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

The SQL queries are saved in:

`retail_sales_analysis.sql`

### 4. Interactive Dashboard

The Streamlit dashboard provides:

- Business performance KPI cards
- Total revenue analysis
- Total orders and customers
- Monthly sales trend charts
- Top 10 countries by revenue
- Top 10 selling products
- Year and country filters
- Automated business insights
- Downloadable CSV reports

## 📊 Project Results

| Business Metric | Result |
|-----------------|--------|
| Total Records | 524,878 |
| Total Revenue | 10,642,110.80 |
| Total Orders | 19,960 |
| Total Customers | 4,338 |
| Average Order Value | 533.17 |

These results represent the complete dataset without additional year or country filters.

## 💡 Key Business Insights

### 🌍 Country Performance

The United Kingdom generates the highest sales revenue in the dataset.

### 🛍️ Product Performance

PAPER CRAFT, LITTLE BIRDIE is the top-selling product by quantity.

### 📈 Monthly Sales

November 2011 recorded the highest monthly sales revenue.

### 👥 Customer Analysis

The dataset contains 4,338 unique customers in the non-cancelled sales analysis.

## 🚀 How to Run the Project

### Step 1: Install Dependencies

Open the project folder in VS Code.

Run:

```bash
python -m pip install pandas mysql-connector-python streamlit plotly
```

### Step 2: Configure MySQL

Create the database:

```sql
CREATE DATABASE IF NOT EXISTS ai_retail_intelligence;
```

Create the `retail_sales` table with the columns required by `import_mysql.py`.

### Step 3: Process Retail Data

Run:

```bash
python main.py
```

This generates the cleaned retail data and summary reports.

### Step 4: Import Data into MySQL

Run:

```bash
python import_mysql.py
```

Enter the MySQL password when prompted.

### Step 5: Launch Dashboard

Run:

```bash
python -m streamlit run dashboard.py
```

The dashboard opens in a web browser.

Enter the MySQL password in the dashboard sidebar to load the reports.

## 🔐 Security Notes

- Do not hardcode MySQL passwords.
- Do not upload passwords or credentials to GitHub.
- Review datasets before publishing them.
- Avoid uploading customer-level personal information.
- Use environment variables or secure secrets management for deployment.

## 🔮 Future Improvements

- Sales forecasting using machine learning.
- Customer segmentation.
- Product recommendation analysis.
- Advanced inventory insights.
- Automated anomaly detection.
- Cloud dashboard deployment.

## ✅ Project Status

**Core project completed and dashboard tested successfully.**

The project demonstrates practical skills in:

- Python programming
- Data cleaning
- SQL analytics
- Database integration
- Business intelligence
- Interactive dashboard development
- Data visualisation

---

⭐ AI Retail Intelligence Dashboard  
Built using Python, MySQL, Streamlit, and Plotly.