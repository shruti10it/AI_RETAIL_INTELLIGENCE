import pandas as pd
from pathlib import Path

# ==========================================
# AI-POWERED RETAIL INTELLIGENCE PROJECT
# ==========================================

print("=" * 55)
print("AI-POWERED RETAIL INTELLIGENCE PLATFORM")
print("=" * 55)

# ==========================================
# STEP 1: LOAD DATASET
# ==========================================

print("\nLoading Retail Dataset...")

BASE_DIR = Path(__file__).resolve().parent

file_path = BASE_DIR / "data" / "raw" / "Online Retail.xlsx"

df = pd.read_excel(
    file_path,
    engine="openpyxl",
    dtype={
        "InvoiceNo": "string",
        "StockCode": "string",
        "CustomerID": "string"
    }
)

print("\nDataset Loaded Successfully!")

# ==========================================
# STEP 2: DATASET INFORMATION
# ==========================================

print("\n========== DATASET INFORMATION ==========")

print("\nTotal Rows and Columns:")
print(df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()

# ==========================================
# STEP 3: DATA QUALITY ANALYSIS
# ==========================================

print("\n========== DATA QUALITY REPORT ==========")

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nStatistical Summary:")
print(df.describe())

# ==========================================
# STEP 4: DATA CLEANING
# ==========================================

print("\n========== DATA CLEANING ==========")

# Original dataset ki copy
df_clean = df.copy()

# Duplicate records remove
df_clean = df_clean.drop_duplicates()

# Correct data types
df_clean["InvoiceDate"] = pd.to_datetime(
    df_clean["InvoiceDate"],
    errors="coerce"
)

df_clean["Quantity"] = pd.to_numeric(
    df_clean["Quantity"],
    errors="coerce"
)

df_clean["UnitPrice"] = pd.to_numeric(
    df_clean["UnitPrice"],
    errors="coerce"
)

# Cancelled transactions identify
df_clean["IsCancelled"] = (
    df_clean["InvoiceNo"]
    .str.upper()
    .str.startswith("C")
    .fillna(False)
)

# Valid sales filter
valid_sales = (
    df_clean["InvoiceNo"].notna()
    & df_clean["StockCode"].notna()
    & df_clean["InvoiceDate"].notna()
    & (df_clean["Quantity"] > 0)
    & (df_clean["UnitPrice"] > 0)
    & (~df_clean["IsCancelled"])
)

# Excluded transactions alag save karenge
df_excluded = df_clean.loc[~valid_sales].copy()

# Valid sales data
df_clean = df_clean.loc[valid_sales].copy()

print("\nData Cleaning Completed!")

print("\nCleaned Dataset Shape:")
print(df_clean.shape)

print("\nExcluded Records:")
print(len(df_excluded))

# ==========================================
# STEP 5: REVENUE CALCULATION
# ==========================================

print("\n========== REVENUE ANALYSIS ==========")

df_clean["Revenue"] = (
    df_clean["Quantity"] * df_clean["UnitPrice"]
).round(2)

total_revenue = df_clean["Revenue"].sum()

total_orders = df_clean["InvoiceNo"].nunique()

total_customers = df_clean["CustomerID"].nunique()

print("\nTotal Revenue (GBP):")
print(round(total_revenue, 2))

print("\nTotal Orders:")
print(total_orders)

print("\nTotal Identified Customers:")
print(total_customers)

# ==========================================
# STEP 6: COUNTRY-WISE REVENUE
# ==========================================

print("\n========== TOP 10 COUNTRIES ==========")

country_sales = (
    df_clean.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(country_sales)

# ==========================================
# STEP 7: MONTHLY SALES ANALYSIS
# ==========================================

print("\n========== MONTHLY SALES ==========")

df_clean["YearMonth"] = (
    df_clean["InvoiceDate"]
    .dt.strftime("%Y-%m")
)

monthly_sales = (
    df_clean.groupby("YearMonth")["Revenue"]
    .sum()
    .sort_index()
)

print(monthly_sales)

# ==========================================
# STEP 8: SAVE CLEANED DATASET
# ==========================================

print("\n========== SAVING DATA ==========")

output_folder = BASE_DIR / "data" / "processed"

output_folder.mkdir(
    parents=True,
    exist_ok=True
)

df_clean.to_csv(
    output_folder / "retail_cleaned.csv",
    index=False
)

df_excluded.to_csv(
    output_folder / "retail_excluded.csv",
    index=False
)

monthly_sales.to_csv(
    output_folder / "monthly_sales.csv",
    header=["Revenue"]
)

country_sales.to_csv(
    output_folder / "top_countries.csv",
    header=["Revenue"]
)

print("\nFiles Saved Successfully!")

print("\nProject Data Analysis Completed!")
print("=" * 55)