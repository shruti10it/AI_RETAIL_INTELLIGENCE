import streamlit as st
import pandas as pd
import plotly.express as px
from io import BytesIO

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Retail Intelligence",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI Retail Intelligence")
st.subheader("Complete Excel / CSV Analytics Dashboard")

st.info(
    "Upload your Excel or CSV file for automatic analysis, "
    "interactive charts and downloadable reports."
)

# ==========================================
# FILE UPLOAD
# ==========================================

uploaded_file = st.file_uploader(
    "📂 Upload Excel or CSV File",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    try:

        # ==========================================
        # READ FILE
        # ==========================================

        if uploaded_file.name.lower().endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        if df.empty:
            st.warning("Uploaded file is empty.")
            st.stop()

        # Fix mixed text columns
        for col in df.columns:
            if (
                pd.api.types.is_object_dtype(df[col])
                or pd.api.types.is_string_dtype(df[col])
            ):
                df[col] = df[col].astype("string")

        st.success("✅ File uploaded successfully!")

        # ==========================================
        # DATA PREVIEW
        # ==========================================

        st.header("📋 Data Preview")

        st.dataframe(
            df.head(100),
            width="stretch"
        )

        # ==========================================
        # DATASET OVERVIEW
        # ==========================================

        st.header("📊 Dataset Overview")

        c1, c2, c3 = st.columns(3)

        c1.metric("Total Rows", len(df))
        c2.metric("Total Columns", len(df.columns))
        c3.metric(
            "Missing Values",
            int(df.isna().sum().sum())
        )

        # ==========================================
        # SELECT NUMERIC COLUMN
        # ==========================================

        st.header("💰 Automatic Data Analysis")

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns.tolist()

        if numeric_columns:

            preferred = [
                col for col in numeric_columns
                if col.lower() in [
                    "revenue",
                    "sales",
                    "total_sales",
                    "quantity"
                ]
            ]

            default_column = (
                preferred[0]
                if preferred
                else numeric_columns[0]
            )

            sales_column = st.selectbox(
                "Select Revenue / Sales / Quantity Column",
                numeric_columns,
                index=numeric_columns.index(default_column)
            )

            values = pd.to_numeric(
                df[sales_column],
                errors="coerce"
            )

            total_value = values.sum()
            average_value = values.mean()
            maximum_value = values.max()

            c1, c2, c3 = st.columns(3)

            c1.metric(
                f"Total {sales_column}",
                f"{total_value:,.2f}"
            )

            c2.metric(
                f"Average {sales_column}",
                f"{average_value:,.2f}"
            )

            c3.metric(
                f"Maximum {sales_column}",
                f"{maximum_value:,.2f}"
            )

            # ==========================================
            # CATEGORY ANALYSIS
            # ==========================================

            st.header("📈 Interactive Charts")

            category_columns = df.select_dtypes(
                include=["object", "category", "string"]
            ).columns.tolist()

            if category_columns:

                category_column = st.selectbox(
                    "Select Category Column",
                    category_columns
                )

                analysis_df = df[
                    [category_column, sales_column]
                ].copy()

                analysis_df[sales_column] = pd.to_numeric(
                    analysis_df[sales_column],
                    errors="coerce"
                )

                analysis_df = analysis_df.dropna(
                    subset=[sales_column]
                )

                chart_data = (
                    analysis_df.groupby(
                        category_column,
                        dropna=False
                    )[sales_column]
                    .sum()
                    .reset_index()
                )

                chart_data[category_column] = (
                    chart_data[category_column]
                    .astype(str)
                )

                chart_data = chart_data.sort_values(
                    by=sales_column,
                    ascending=False
                ).reset_index(drop=True)

                # ==========================================
                # TOP 10 BAR CHART
                # ==========================================

                st.subheader(
                    "🏆 Top 10 Products / Categories"
                )

                top_10_data = chart_data.head(10).copy()

                fig_bar = px.bar(
                    top_10_data,
                    x=sales_column,
                    y=category_column,
                    orientation="h",
                    color=sales_column,
                    title=f"Top 10 by {sales_column}",
                    color_continuous_scale="Blues"
                )

                fig_bar.update_layout(
                    yaxis={
                        "categoryorder": "total ascending"
                    },
                    height=550,
                    showlegend=False
                )

                st.plotly_chart(
                    fig_bar,
                    width="stretch"
                )

                # ==========================================
                # PIE CHART
                # ==========================================

                if (
                    not top_10_data.empty
                    and (top_10_data[sales_column] >= 0).all()
                    and top_10_data[sales_column].sum() > 0
                ):

                    st.subheader("🥧 Top 10 Distribution")

                    fig_pie = px.pie(
                        top_10_data,
                        names=category_column,
                        values=sales_column,
                        title=f"Top 10 {sales_column} Distribution"
                    )

                    st.plotly_chart(
                        fig_pie,
                        width="stretch"
                    )

                # ==========================================
                # TOP 10 TABLE
                # ==========================================

                st.subheader("📋 Top 10 Data Table")

                st.dataframe(
                    top_10_data,
                    width="stretch"
                )

                # ==========================================
                # DOWNLOAD CATEGORY REPORTS
                # ==========================================

                st.header("📥 Download Analysis Reports")

                st.download_button(
                    "📥 Download Full Analysis (CSV)",
                    data=chart_data.to_csv(
                        index=False
                    ).encode("utf-8-sig"),
                    file_name="sales_analysis_report.csv",
                    mime="text/csv"
                )

                st.download_button(
                    "🏆 Download Top 10 Report (CSV)",
                    data=top_10_data.to_csv(
                        index=False
                    ).encode("utf-8-sig"),
                    file_name="top_10_report.csv",
                    mime="text/csv"
                )

                # ==========================================
                # BUSINESS INSIGHTS
                # ==========================================

                st.header("🤖 Automatic Business Insights")

                if not chart_data.empty:

                    best = chart_data.iloc[0]
                    lowest = chart_data.iloc[-1]

                    category_mean = (
                        chart_data[sales_column].mean()
                    )

                    st.success(
                        f"🏆 Highest {sales_column}: "
                        f"{best[category_column]} "
                        f"({best[sales_column]:,.2f})"
                    )

                    st.warning(
                        f"📉 Lowest {sales_column}: "
                        f"{lowest[category_column]} "
                        f"({lowest[sales_column]:,.2f})"
                    )

                    st.info(
                        f"📊 Average {sales_column} "
                        f"per Category: {category_mean:,.2f}"
                    )

                    st.subheader("💡 Business Recommendations")

                    st.write(
                        "✅ Review the highest-performing categories."
                    )

                    st.write(
                        "✅ Investigate lower-performing categories "
                        "before making business decisions."
                    )

                    st.write(
                        "✅ Compare performance across periods "
                        "when time-based data is available."
                    )

                    insights_text = (
                        "AI RETAIL INTELLIGENCE\n"
                        "AUTOMATIC BUSINESS INSIGHTS\n\n"
                        f"Metric: {sales_column}\n"
                        f"Category: {category_column}\n"
                        f"Highest: {best[category_column]}\n"
                        f"Highest Value: {best[sales_column]}\n"
                        f"Lowest: {lowest[category_column]}\n"
                        f"Lowest Value: {lowest[sales_column]}\n"
                        f"Total: {total_value}\n"
                        f"Average per Category: {category_mean:.2f}\n\n"
                        "Recommendations:\n"
                        "1. Review highest-performing categories.\n"
                        "2. Investigate lower-performing categories.\n"
                        "3. Compare trends when dates are available.\n"
                    )

                    st.download_button(
                        "📥 Download Business Insights",
                        data=insights_text.encode("utf-8"),
                        file_name="business_insights.txt",
                        mime="text/plain"
                    )

            else:
                st.info(
                    "No text category column found."
                )

            # ==========================================
            # MONTHLY SALES TREND ANALYSIS
            # ==========================================

            st.header("📅 Monthly Sales Trend Analysis")

            date_candidates = [
                col for col in df.columns
                if (
                    pd.api.types.is_datetime64_any_dtype(df[col])
                    or any(
                        keyword in col.lower()
                        for keyword in [
                            "date",
                            "month",
                            "yearmonth"
                        ]
                    )
                )
            ]

            if date_candidates:

                date_column = st.selectbox(
                    "Select Date / Month Column",
                    date_candidates
                )

                trend_df = df[
                    [date_column, sales_column]
                ].copy()

                trend_df["Date"] = pd.to_datetime(
                    trend_df[date_column],
                    errors="coerce"
                )

                trend_df[sales_column] = pd.to_numeric(
                    trend_df[sales_column],
                    errors="coerce"
                )

                trend_df = trend_df.dropna(
                    subset=["Date", sales_column]
                )

                if not trend_df.empty:

                    trend_df["Month"] = (
                        trend_df["Date"]
                        .dt.to_period("M")
                        .dt.to_timestamp()
                    )

                    monthly_data = (
                        trend_df.groupby("Month")[sales_column]
                        .sum()
                        .reset_index()
                        .sort_values("Month")
                    )

                    monthly_data["YearMonth"] = (
                        monthly_data["Month"]
                        .dt.strftime("%Y-%m")
                    )

                    monthly_data["MoM Growth %"] = (
                        monthly_data[sales_column]
                        .pct_change(fill_method=None)
                        * 100
                    )

                    # Handle zero previous-month revenue
                    monthly_data["MoM Growth %"] = (
                        monthly_data["MoM Growth %"]
                        .replace(
                            [float("inf"), float("-inf")],
                            float("nan")
                        )
                    )

                    # ==========================================
                    # MONTHLY LINE CHART
                    # ==========================================

                    st.subheader("📈 Monthly Revenue / Sales Trend")

                    fig_line = px.line(
                        monthly_data,
                        x="Month",
                        y=sales_column,
                        markers=True,
                        title=f"Monthly {sales_column} Trend"
                    )

                    fig_line.update_layout(
                        xaxis_title="Month",
                        yaxis_title=sales_column,
                        height=450
                    )

                    st.plotly_chart(
                        fig_line,
                        width="stretch"
                    )

                    # ==========================================
                    # HIGHEST AND LOWEST MONTH
                    # ==========================================

                    highest_month = monthly_data.loc[
                        monthly_data[sales_column].idxmax()
                    ]

                    lowest_month = monthly_data.loc[
                        monthly_data[sales_column].idxmin()
                    ]

                    c1, c2 = st.columns(2)

                    c1.metric(
                        "🏆 Highest Month",
                        highest_month["YearMonth"],
                        f"{highest_month[sales_column]:,.2f}",
                        delta_color="off"
                    )

                    c2.metric(
                        "📉 Lowest Month",
                        lowest_month["YearMonth"],
                        f"{lowest_month[sales_column]:,.2f}",
                        delta_color="off"
                    )

                    # ==========================================
                    # MONTH-OVER-MONTH GROWTH
                    # ==========================================

                    st.subheader("📊 Month-over-Month Growth")

                    growth_chart = monthly_data.dropna(
                        subset=["MoM Growth %"]
                    )

                    if not growth_chart.empty:

                        fig_growth = px.bar(
                            growth_chart,
                            x="Month",
                            y="MoM Growth %",
                            title="Monthly Growth Percentage",
                            color="MoM Growth %",
                            color_continuous_scale="RdYlGn"
                        )

                        st.plotly_chart(
                            fig_growth,
                            width="stretch"
                        )

                    else:
                        st.info(
                            "At least two valid months are needed "
                            "for growth analysis."
                        )

                    # ==========================================
                    # MONTHLY TABLE
                    # ==========================================

                    st.subheader("📋 Monthly Trend Data")

                    monthly_report = monthly_data[
                        [
                            "YearMonth",
                            sales_column,
                            "MoM Growth %"
                        ]
                    ].copy()

                    st.dataframe(
                        monthly_report,
                        width="stretch"
                    )

                    # ==========================================
                    # MONTHLY INSIGHTS
                    # ==========================================

                    st.subheader("🤖 Monthly Business Insights")

                    st.success(
                        f"Highest {sales_column} month: "
                        f"{highest_month['YearMonth']} "
                        f"({highest_month[sales_column]:,.2f})"
                    )

                    st.warning(
                        f"Lowest {sales_column} month: "
                        f"{lowest_month['YearMonth']} "
                        f"({lowest_month[sales_column]:,.2f})"
                    )

                    latest_growth = (
                        monthly_data["MoM Growth %"].iloc[-1]
                    )

                    if pd.notna(latest_growth):

                        st.info(
                            f"Latest Month-over-Month Growth: "
                            f"{latest_growth:+.2f}%"
                        )

                    # ==========================================
                    # DOWNLOAD MONTHLY REPORT
                    # ==========================================

                    st.download_button(
                        "📥 Download Monthly Trend Report",
                        data=monthly_report.to_csv(
                            index=False
                        ).encode("utf-8-sig"),
                        file_name="monthly_trend_report.csv",
                        mime="text/csv"
                    )

                else:
                    st.warning(
                        "No valid dates and numeric values "
                        "found for monthly analysis."
                    )

            else:
                st.info(
                    "Upload data with a Date, Month or "
                    "YearMonth column to see monthly trends."
                )

            # ==========================================
            # NUMERIC DISTRIBUTION
            # ==========================================

            st.header("📉 Numeric Distribution")

            fig_hist = px.histogram(
                df,
                x=sales_column,
                nbins=30,
                title=f"{sales_column} Distribution"
            )

            st.plotly_chart(
                fig_hist,
                width="stretch"
            )

        else:
            st.warning(
                "No numeric column found for analysis."
            )

        # ==========================================
        # STATISTICAL SUMMARY
        # ==========================================

        st.header("📑 Statistical Summary")

        summary = df.describe(
            include="all"
        ).astype("string").fillna("")

        st.dataframe(
            summary,
            width="stretch"
        )

        # ==========================================
        # DOWNLOAD ORIGINAL DATA
        # ==========================================

        st.header("📥 Download Uploaded Data")

        output = BytesIO()

        with pd.ExcelWriter(
            output,
            engine="openpyxl"
        ) as writer:

            df.to_excel(
                writer,
                index=False,
                sheet_name="Uploaded Data"
            )

        st.download_button(
            "📥 Download Data as Excel",
            data=output.getvalue(),
            file_name="retail_data.xlsx",
            mime=(
                "application/vnd.openxmlformats-"
                "officedocument.spreadsheetml.sheet"
            )
        )

    except Exception as e:

        st.error(
            f"Error processing file: {e}"
        )

else:

    st.info(
        "👆 Please upload a file to start analysis."
    )

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "AI Retail Intelligence | Complete Analytics Dashboard"
)