import argparse
from pathlib import Path

import pandas as pd


# ==========================================
# AI RETAIL INTELLIGENCE
# CUSTOM DATASET ANALYSIS
# ==========================================

REQUIRED_COLUMNS = [
    "InvoiceNo",
    "StockCode",
    "Description",
    "Quantity",
    "InvoiceDate",
    "UnitPrice",
    "CustomerID",
    "Country",
]


def load_dataset(file_path):
    """
    Load a retail dataset from CSV or Excel.
    """

    file_path = Path(file_path).expanduser().resolve()

    if not file_path.is_file():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    extension = file_path.suffix.lower()

    dtypes = {
        "InvoiceNo": "string",
        "StockCode": "string",
        "CustomerID": "string",
    }

    if extension == ".csv":
        df = pd.read_csv(
            file_path,
            dtype=dtypes,
            low_memory=False,
        )

    elif extension in [".xlsx", ".xlsm"]:
        df = pd.read_excel(
            file_path,
            engine="openpyxl",
            dtype=dtypes,
        )

    else:
        raise ValueError(
            "Unsupported format. Use .csv, .xlsx or .xlsm."
        )

    df.columns = df.columns.str.strip()

    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    return df


def clean_dataset(df):
    """
    Clean retail transactions and separate excluded records.
    """

    df_clean = df.copy().drop_duplicates()

    df_clean["InvoiceDate"] = pd.to_datetime(
        df_clean["InvoiceDate"],
        errors="coerce",
    )

    df_clean["Quantity"] = pd.to_numeric(
        df_clean["Quantity"],
        errors="coerce",
    )

    df_clean["UnitPrice"] = pd.to_numeric(
        df_clean["UnitPrice"],
        errors="coerce",
    )

    df_clean["InvoiceNo"] = (
        df_clean["InvoiceNo"].astype("string")
    )

    df_clean["StockCode"] = (
        df_clean["StockCode"].astype("string")
    )

    df_clean["CustomerID"] = (
        df_clean["CustomerID"].astype("string")
    )

    df_clean["IsCancelled"] = (
        df_clean["InvoiceNo"]
        .str.upper()
        .str.startswith("C")
        .fillna(False)
    )

    valid_sales = (
        df_clean["InvoiceNo"].notna()
        & df_clean["StockCode"].notna()
        & df_clean["InvoiceDate"].notna()
        & (df_clean["Quantity"] > 0)
        & (df_clean["UnitPrice"] > 0)
        & (~df_clean["IsCancelled"])
    )

    df_excluded = df_clean.loc[
        ~valid_sales
    ].copy()

    df_clean = df_clean.loc[
        valid_sales
    ].copy()

    df_clean["Revenue"] = (
        df_clean["Quantity"] * df_clean["UnitPrice"]
    ).round(2)

    df_clean["YearMonth"] = (
        df_clean["InvoiceDate"]
        .dt.strftime("%Y-%m")
    )

    return df_clean, df_excluded


def generate_reports(df_clean):
    """
    Generate retail business analysis reports.
    """

    total_revenue = df_clean["Revenue"].sum()

    total_orders = df_clean["InvoiceNo"].nunique()

    total_customers = df_clean["CustomerID"].nunique()

    total_records = len(df_clean)

    average_order_value = (
        total_revenue / total_orders
        if total_orders > 0
        else 0
    )

    monthly_sales = (
        df_clean.groupby(
            "YearMonth",
            as_index=False
        )["Revenue"]
        .sum()
        .sort_values("YearMonth")
    )

    country_sales = (
        df_clean.groupby(
            "Country",
            as_index=False
        )["Revenue"]
        .sum()
        .sort_values(
            "Revenue",
            ascending=False
        )
    )

    product_sales = (
        df_clean.dropna(
            subset=["Description"]
        )
        .groupby(
            "Description",
            as_index=False
        )["Quantity"]
        .sum()
        .sort_values(
            "Quantity",
            ascending=False
        )
    )

    summary = pd.DataFrame([
        {
            "TotalRevenue": round(
                total_revenue, 2
            ),
            "TotalOrders": total_orders,
            "TotalCustomers": total_customers,
            "TotalRecords": total_records,
            "AverageOrderValue": round(
                average_order_value, 2
            ),
        }
    ])

    return {
        "summary": summary,
        "monthly_sales": monthly_sales,
        "country_sales": country_sales,
        "product_sales": product_sales,
    }


def save_reports(
    df_clean,
    df_excluded,
    reports,
    output_dir
):
    """
    Save analysis results as CSV files.
    """

    output_dir = Path(
        output_dir
    ).expanduser().resolve()

    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    df_clean.to_csv(
        output_dir / "retail_cleaned.csv",
        index=False,
    )

    df_excluded.to_csv(
        output_dir / "retail_excluded.csv",
        index=False,
    )

    for name, report in reports.items():
        report.to_csv(
            output_dir / f"{name}.csv",
            index=False,
        )

    print(
        f"\nReports saved successfully: {output_dir}"
    )


def main():
    """
    Command-line entry point.
    """

    parser = argparse.ArgumentParser(
        description=(
            "Analyse custom retail sales "
            "Excel or CSV datasets."
        )
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to the input Excel or CSV file.",
    )

    parser.add_argument(
        "--output",
        default="custom_reports",
        help="Directory for generated reports.",
    )

    args = parser.parse_args()

    print("=" * 55)
    print("AI RETAIL INTELLIGENCE")
    print("CUSTOM DATASET ANALYSIS")
    print("=" * 55)

    print("\nLoading dataset...")

    df = load_dataset(
        args.input
    )

    print(
        f"Dataset loaded: {len(df):,} records"
    )

    print("\nCleaning dataset...")

    df_clean, df_excluded = clean_dataset(
        df
    )

    print(
        f"Valid records: {len(df_clean):,}"
    )

    print(
        f"Excluded records: {len(df_excluded):,}"
    )

    print("\nGenerating reports...")

    reports = generate_reports(
        df_clean
    )

    print("\nBusiness Performance Summary:")

    print(
        reports["summary"].to_string(
            index=False
        )
    )

    save_reports(
        df_clean,
        df_excluded,
        reports,
        args.output
    )

    print(
        "\nCustom Retail Analysis Completed!"
    )


if __name__ == "__main__":
    main()