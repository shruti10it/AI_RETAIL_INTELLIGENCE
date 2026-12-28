import pandas as pd
import mysql.connector
from pathlib import Path
from getpass import getpass

# =====================================
# STEP 1: READ CLEANED RETAIL DATA
# =====================================

file_path = Path(__file__).resolve().parent / "data" / "processed" / "retail_cleaned.csv"

df = pd.read_csv(
    file_path,
    dtype={
        "InvoiceNo": str,
        "StockCode": str,
        "CustomerID": str
    },
    low_memory=False
)

print("CSV Loaded Successfully!")
print("Total CSV Rows:", len(df))
print("Columns:", df.columns.tolist())


# =====================================
# STEP 2: PREPARE DATA
# =====================================

columns = [
    "InvoiceNo",
    "StockCode",
    "Description",
    "Quantity",
    "InvoiceDate",
    "UnitPrice",
    "CustomerID",
    "Country",
    "IsCancelled",
    "Revenue",
    "YearMonth"
]

df = df[columns].copy()

df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"],
    errors="coerce"
)

df["IsCancelled"] = (
    df["IsCancelled"]
    .astype(str)
    .str.lower()
    .map({"true": 1, "false": 0, "1": 1, "0": 0})
)

# Convert missing values to None
df = df.astype(object).where(pd.notna(df), None)

# Convert dates into Python datetime objects
df["InvoiceDate"] = df["InvoiceDate"].apply(
    lambda x: x.to_pydatetime()
    if pd.notna(x)
    else None
)

print("Data Preparation Completed!")


# =====================================
# STEP 3: CONNECT TO MYSQL
# =====================================

connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password=getpass("Enter MySQL password: "),
    database="ai_retail_intelligence"
)

cursor = connection.cursor()

print("MySQL Connected Successfully!")


# =====================================
# STEP 4: CHECK EXISTING RECORDS
# =====================================

cursor.execute("SELECT COUNT(*) FROM retail_sales")

existing_records = cursor.fetchone()[0]

print("Existing MySQL Records:", existing_records)

if existing_records > 0:

    print("Table already contains data.")
    print("Import stopped to avoid duplicate records.")

else:

    # =====================================
    # STEP 5: INSERT DATA
    # =====================================

    sql = """
    INSERT INTO retail_sales (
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
    )
    VALUES (
        %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s, %s
    )
    """

    batch_size = 1000

    total_rows = len(df)

    print("Starting MySQL Data Import...")

    for start in range(0, total_rows, batch_size):

        batch = df.iloc[start:start + batch_size]

        records = list(
            batch[columns].itertuples(
                index=False,
                name=None
            )
        )

        cursor.executemany(sql, records)

        connection.commit()

        inserted = min(start + batch_size, total_rows)

        print(f"Inserted {inserted} / {total_rows} rows")

    print("All Retail Data Imported Successfully!")


# =====================================
# STEP 6: VERIFY TOTAL RECORDS
# =====================================

cursor.execute("SELECT COUNT(*) FROM retail_sales")

total_records = cursor.fetchone()[0]

print("Total Records in MySQL:", total_records)


# =====================================
# STEP 7: CLOSE CONNECTION
# =====================================

cursor.close()

connection.close()

print("MySQL Connection Closed Successfully!")
print("AI Retail Intelligence Database Import Completed!")