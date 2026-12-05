from pathlib import Path

import pandas as pd
import plotly.express as px

from walmart_analysis import load_walmart_data


PROJECT_ROOT = Path(__file__).resolve().parents[1]

REPORT_DIR = PROJECT_ROOT / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)


# REPORT 1: Weekly Sales Trends

def weekly_sales_report(df):

    weekly_sales = (
        df.groupby("SALES_DATE", as_index=False)
        ["STORE_WEEKLY_SALES"]
        .sum()
        .sort_values("SALES_DATE")
    )

    fig = px.line(
        weekly_sales,
        x="SALES_DATE",
        y="STORE_WEEKLY_SALES",
        title="Walmart Weekly Sales Trends",
        labels={
            "SALES_DATE": "Week",
            "STORE_WEEKLY_SALES": "Total Weekly Sales ($)"
        },
        markers=True,
        template="plotly_white"
    )

    fig.update_traces(
        line=dict(color="#0071CE", width=2)
    )

    fig.update_layout(
        hovermode="x unified",
        title_x=0.5,
        yaxis_tickprefix="$",
        height=600
    )

    output_file = REPORT_DIR / "01_weekly_sales.html"

    fig.write_html(str(output_file))

    print(f"Report generated: {output_file}")

    fig.show()


# REPORT 2: Monthly Sales Performance

def monthly_sales_report(df):

    df = df.copy()

    df["MONTH"] = pd.to_datetime(
        df["SALES_DATE"]
    ).dt.to_period("M").dt.to_timestamp()

    monthly_sales = (
        df.groupby("MONTH", as_index=False)
        ["STORE_WEEKLY_SALES"]
        .sum()
        .sort_values("MONTH")
    )

    fig = px.bar(
        monthly_sales,
        x="MONTH",
        y="STORE_WEEKLY_SALES",
        title="Walmart Monthly Sales Performance",
        labels={
            "MONTH": "Month",
            "STORE_WEEKLY_SALES": "Total Monthly Sales ($)"
        },
        template="plotly_white"
    )

    fig.update_layout(
        title_x=0.5,
        yaxis_tickprefix="$",
        height=600
    )

    output_file = REPORT_DIR / "02_monthly_sales.html"

    fig.write_html(str(output_file))

    print(f"Report generated: {output_file}")

    fig.show()


# REPORT 3: Top 10 Performing Stores

def top_stores_report(df):

    top_stores = (
        df.groupby("STORE_ID", as_index=False)
        ["STORE_WEEKLY_SALES"]
        .sum()
        .nlargest(10, "STORE_WEEKLY_SALES")
    )

    top_stores["STORE_ID"] = (
        top_stores["STORE_ID"].astype(str)
    )

    fig = px.bar(
        top_stores,
        x="STORE_ID",
        y="STORE_WEEKLY_SALES",
        title="Top 10 Performing Walmart Stores",
        labels={
            "STORE_ID": "Store",
            "STORE_WEEKLY_SALES": "Total Sales ($)"
        },
        template="plotly_white"
    )

    fig.update_layout(
        title_x=0.5,
        yaxis_tickprefix="$",
        height=600,
        xaxis_type="category"
    )

    output_file = REPORT_DIR / "03_top_stores.html"

    fig.write_html(str(output_file))

    print(f"Report generated: {output_file}")

    fig.show()


# MAIN EXECUTION BLOCK
def top_departments_report(df):

    top_departments = (
        df.groupby("DEPT_ID", as_index=False)
        ["STORE_WEEKLY_SALES"]
        .sum()
        .nlargest(10, "STORE_WEEKLY_SALES")
    )

    top_departments["DEPT_ID"] = (
        top_departments["DEPT_ID"].astype(str)
    )

    fig = px.bar(
        top_departments,
        x="DEPT_ID",
        y="STORE_WEEKLY_SALES",
        title="Top 10 Performing Walmart Departments",
        labels={
            "DEPT_ID": "Department",
            "STORE_WEEKLY_SALES": "Total Sales ($)"
        },
        template="plotly_white"
    )

    fig.update_layout(
        title_x=0.5,
        yaxis_tickprefix="$",
        height=600,
        xaxis_type="category"
    )

    output_file = REPORT_DIR / "04_top_departments.html"

    fig.write_html(str(output_file))

    print(f"Report generated: {output_file}")

    fig.show()
def holiday_sales_report(df):

    weekly_sales = (
        df.groupby(
            ["SALES_DATE", "HOLIDAY_FLAG"],
            as_index=False
        )["STORE_WEEKLY_SALES"].sum()
    )

    holiday_sales = (
        weekly_sales.groupby(
            "HOLIDAY_FLAG", as_index=False
        )["STORE_WEEKLY_SALES"].mean()
    )

    holiday_sales["HOLIDAY_FLAG"] = (
        holiday_sales["HOLIDAY_FLAG"]
        .astype(str)
        .str.lower()
        .map({
            "true": "Holiday",
            "false": "Non-Holiday",
            "1": "Holiday",
            "0": "Non-Holiday"
        })
    )

    fig = px.bar(
        holiday_sales,
        x="HOLIDAY_FLAG",
        y="STORE_WEEKLY_SALES",
        color="HOLIDAY_FLAG",
        title="Holiday vs Non-Holiday Weekly Sales",
        labels={
            "HOLIDAY_FLAG": "Week Type",
            "STORE_WEEKLY_SALES": "Average Weekly Sales ($)"
        },
        template="plotly_white"
    )

    fig.update_layout(
        title_x=0.5,
        yaxis_tickprefix="$",
        height=600,
        showlegend=False
    )

    output_file = REPORT_DIR / "05_holiday_sales.html"

    fig.write_html(str(output_file))

    print(f"Report generated: {output_file}")

    fig.show()
def store_type_sales_report(df):

    store_sales = (
        df.groupby("STORE_TYPE", as_index=False)
        ["STORE_WEEKLY_SALES"].sum()
    )

    fig = px.bar(
        store_sales,
        x="STORE_TYPE",
        y="STORE_WEEKLY_SALES",
        color="STORE_TYPE",
        title="Walmart Sales by Store Type",
        labels={
            "STORE_TYPE": "Store Type",
            "STORE_WEEKLY_SALES": "Total Sales ($)"
        },
        template="plotly_white"
    )

    fig.update_layout(
        title_x=0.5,
        yaxis_tickprefix="$",
        height=600,
        showlegend=False
    )

    output_file = REPORT_DIR / "06_store_type_sales.html"

    fig.write_html(str(output_file))

    print(f"Report generated: {output_file}")

    fig.show()
def temperature_sales_report(df):

    temperature_sales = (
        df.groupby(
            ["STORE_ID", "SALES_DATE", "TEMPERATURE"],
            as_index=False
        )["STORE_WEEKLY_SALES"].sum()
    )

    fig = px.scatter(
        temperature_sales,
        x="TEMPERATURE",
        y="STORE_WEEKLY_SALES",
        title="Walmart Sales vs. Temperature",
        labels={
            "TEMPERATURE": "Temperature (°F)",
            "STORE_WEEKLY_SALES": "Weekly Store Sales ($)"
        },
        opacity=0.5,
        template="plotly_white"
    )

    fig.update_layout(
        title_x=0.5,
        yaxis_tickprefix="$",
        height=600
    )

    output_file = REPORT_DIR / "07_temperature_sales.html"

    fig.write_html(str(output_file))

    print(f"Report generated: {output_file}")

    fig.show()
def fuel_price_sales_report(df):

    fuel_sales = (
        df.groupby(
            ["STORE_ID", "SALES_DATE", "FUEL_PRICE"],
            as_index=False
        )["STORE_WEEKLY_SALES"].sum()
    )

    fig = px.scatter(
        fuel_sales,
        x="FUEL_PRICE",
        y="STORE_WEEKLY_SALES",
        title="Walmart Sales vs. Fuel Price",
        labels={
            "FUEL_PRICE": "Fuel Price ($)",
            "STORE_WEEKLY_SALES": "Weekly Store Sales ($)"
        },
        opacity=0.5,
        template="plotly_white"
    )

    fig.update_layout(
        title_x=0.5,
        yaxis_tickprefix="$",
        height=600
    )

    output_file = REPORT_DIR / "08_fuel_price_sales.html"

    fig.write_html(str(output_file))

    print(f"Report generated: {output_file}")

    fig.show()
def unemployment_sales_report(df):

    unemployment_sales = (
        df.groupby(
            ["STORE_ID", "SALES_DATE", "UNEMPLOYMENT"],
            as_index=False
        )["STORE_WEEKLY_SALES"].sum()
    )

    fig = px.scatter(
        unemployment_sales,
        x="UNEMPLOYMENT",
        y="STORE_WEEKLY_SALES",
        title="Walmart Sales vs. Unemployment",
        labels={
            "UNEMPLOYMENT": "Unemployment Rate (%)",
            "STORE_WEEKLY_SALES": "Weekly Store Sales ($)"
        },
        opacity=0.5,
        template="plotly_white"
    )

    fig.update_layout(
        title_x=0.5,
        yaxis_tickprefix="$",
        height=600
    )

    output_file = REPORT_DIR / "09_unemployment_sales.html"

    fig.write_html(str(output_file))

    print(f"Report generated: {output_file}")

    fig.show()
def cpi_sales_report(df):

    cpi_sales = (
        df.groupby(
            ["STORE_ID", "SALES_DATE", "CPI"],
            as_index=False
        )["STORE_WEEKLY_SALES"].sum()
    )

    fig = px.scatter(
        cpi_sales,
        x="CPI",
        y="STORE_WEEKLY_SALES",
        title="Walmart Sales vs. Consumer Price Index",
        labels={
            "CPI": "Consumer Price Index",
            "STORE_WEEKLY_SALES": "Weekly Store Sales ($)"
        },
        opacity=0.5,
        template="plotly_white"
    )

    fig.update_layout(
        title_x=0.5,
        yaxis_tickprefix="$",
        height=600
    )

    output_file = REPORT_DIR / "10_cpi_sales.html"

    fig.write_html(str(output_file))

    print(f"Report generated: {output_file}")

    fig.show()
if __name__ == "__main__":

    df = load_walmart_data()

    df["SALES_DATE"] = pd.to_datetime(
        df["SALES_DATE"]
    )

    df["STORE_WEEKLY_SALES"] = pd.to_numeric(
        df["STORE_WEEKLY_SALES"],
        errors="raise"
    )

    print(f"Total records loaded: {len(df):,}")

    weekly_sales_report(df)
    monthly_sales_report(df)
    top_stores_report(df)
    top_departments_report(df)
    holiday_sales_report(df)
    store_type_sales_report(df)
    temperature_sales_report(df)
    fuel_price_sales_report(df)
    unemployment_sales_report(df)
    cpi_sales_report(df)

    print("\nAll reports generated successfully!")
