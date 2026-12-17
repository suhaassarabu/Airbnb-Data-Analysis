
# ==============================================================
# AIRBNB DATA ANALYSIS DASHBOARD
# Python | Streamlit | SQLite | Pandas | Matplotlib | Seaborn
# ==============================================================

import sqlite3
from pathlib import Path
from html import escape

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# ==============================================================
# 1. PAGE CONFIGURATION
# ==============================================================

st.set_page_config(
    page_title="Airbnb Analytics Dashboard",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent

DB_FILE = BASE_DIR / "database" / "airbnb_analysis.db"
CSV_FILE = BASE_DIR / "data" / "cleaned_airbnb.csv"


# ==============================================================
# 2. THEME SELECTION
# ==============================================================

st.sidebar.markdown("# 🏠 Airbnb Analytics")
st.sidebar.caption("New York City | Data Analysis")

st.sidebar.divider()
st.sidebar.subheader("🎨 Appearance")

theme = st.sidebar.radio(
    "Select Dashboard Theme",
    ["Dark", "Light"],
    horizontal=True,
    key="dashboard_theme"
)

if theme == "Dark":

    COLORS = {
        "background": "#0B1120",
        "sidebar": "#111827",
        "card": "#172033",
        "text": "#F1F5F9",
        "muted": "#94A3B8",
        "border": "#334155",
        "accent": "#38BDF8",
        "grid": "#334155",
        "plot": "#172033",
        "button": "#2563EB"
    }

else:

    COLORS = {
        "background": "#F4F7FB",
        "sidebar": "#FFFFFF",
        "card": "#FFFFFF",
        "text": "#172033",
        "muted": "#64748B",
        "border": "#E2E8F0",
        "accent": "#2563EB",
        "grid": "#E2E8F0",
        "plot": "#FFFFFF",
        "button": "#2563EB"
    }


# ==============================================================
# 3. COMPLETE DYNAMIC CSS
# ==============================================================

st.markdown(
    f"""
    <style>

    /* Main application */

    .stApp {{
        background-color: {COLORS["background"]} !important;
        color: {COLORS["text"]} !important;
    }}

    [data-testid="stAppViewContainer"] {{
        background-color: {COLORS["background"]} !important;
    }}

    [data-testid="stHeader"] {{
        background-color: {COLORS["background"]} !important;
    }}

    .main .block-container {{
        background-color: {COLORS["background"]};
        max-width: 1400px;
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }}

    /* Sidebar */

    [data-testid="stSidebar"] {{
        background-color: {COLORS["sidebar"]} !important;
        border-right: 1px solid {COLORS["border"]};
    }}

    [data-testid="stSidebar"] * {{
        color: {COLORS["text"]};
    }}

    /* Headings */

    h1, h2, h3, h4 {{
        color: {COLORS["text"]} !important;
        font-weight: 700 !important;
    }}

    /* Text */

    p, label {{
        color: {COLORS["text"]} !important;
    }}

    [data-testid="stCaptionContainer"] p {{
        color: {COLORS["muted"]} !important;
    }}

    /* KPI cards */

    [data-testid="stMetric"] {{
        background-color: {COLORS["card"]} !important;
        border: 1px solid {COLORS["border"]};
        border-radius: 14px;
        padding: 17px;
    }}

    [data-testid="stMetricLabel"] {{
        color: {COLORS["muted"]} !important;
    }}

    [data-testid="stMetricValue"] {{
        color: {COLORS["accent"]} !important;
    }}

    /* Input fields */

    [data-baseweb="input"] {{
        background-color: {COLORS["card"]} !important;
    }}

    [data-baseweb="select"] > div {{
        background-color: {COLORS["card"]} !important;
        border-color: {COLORS["border"]} !important;
    }}

    [data-baseweb="select"] * {{
        color: {COLORS["text"]} !important;
    }}

    [data-baseweb="popover"] {{
        background-color: {COLORS["card"]} !important;
    }}

    [data-baseweb="menu"] {{
        background-color: {COLORS["card"]} !important;
    }}

    [data-baseweb="menu"] * {{
        color: {COLORS["text"]} !important;
    }}

    /* Expanders */

    [data-testid="stExpander"] {{
        background-color: {COLORS["card"]} !important;
        border: 1px solid {COLORS["border"]};
        border-radius: 10px;
    }}

    [data-testid="stExpander"] summary {{
        color: {COLORS["text"]} !important;
    }}

    /* Download button */

    [data-testid="stDownloadButton"] button {{
        background-color: {COLORS["button"]} !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 9px !important;
        font-weight: 600 !important;
        min-height: 45px;
    }}

    [data-testid="stDownloadButton"] button p {{
        color: #FFFFFF !important;
    }}

    [data-testid="stDownloadButton"] button:hover {{
        opacity: 0.85;
    }}

    /* Normal buttons */

    .stButton button {{
        border-radius: 9px;
        border: 1px solid {COLORS["border"]};
    }}

    /* Insight cards */

    .insight-card {{
        background-color: {COLORS["card"]};
        color: {COLORS["text"]};
        border: 1px solid {COLORS["border"]};
        border-radius: 12px;
        padding: 18px;
        min-height: 95px;
        margin-bottom: 12px;
    }}

    .insight-title {{
        color: {COLORS["accent"]} !important;
        font-size: 13px;
        font-weight: 700;
    }}

    .insight-value {{
        color: {COLORS["text"]} !important;
        font-size: 17px;
        font-weight: 600;
        margin-top: 10px;
    }}

    /* Theme-aware HTML tables */

    .table-wrapper {{
        width: 100%;
        overflow-x: auto;
        border: 1px solid {COLORS["border"]};
        border-radius: 10px;
        background-color: {COLORS["card"]};
    }}

    .custom-table {{
        width: 100%;
        border-collapse: collapse;
        background-color: {COLORS["card"]};
        color: {COLORS["text"]};
        font-size: 13px;
    }}

    .custom-table th {{
        background-color: {COLORS["sidebar"]};
        color: {COLORS["accent"]};
        padding: 12px;
        text-align: left;
        white-space: nowrap;
        border-bottom: 1px solid {COLORS["border"]};
    }}

    .custom-table td {{
        padding: 10px 12px;
        color: {COLORS["text"]};
        border-bottom: 1px solid {COLORS["border"]};
        white-space: nowrap;
    }}

    .custom-table tr:nth-child(even) {{
        background-color: {COLORS["background"]};
    }}

    .custom-table tr:hover {{
        background-color: {COLORS["border"]};
    }}

    /* Dividers */

    hr {{
        border-color: {COLORS["border"]} !important;
    }}

    </style>
    """,
    unsafe_allow_html=True
)


# ==============================================================
# 4. THEME-AWARE TABLE FUNCTION
# ==============================================================

def display_themed_table(data, max_rows=100):

    if data.empty:
        st.info("No records available.")
        return

    display_data = data.head(max_rows).copy()

    display_data = display_data.fillna("")

    # Escape cell contents to prevent HTML injection
    headers = "".join(
        f"<th>{escape(str(column))}</th>"
        for column in display_data.columns
    )

    rows = []

    for row in display_data.itertuples(
        index=False,
        name=None
    ):

        cells = "".join(
            f"<td>{escape(str(value))}</td>"
            for value in row
        )

        rows.append(f"<tr>{cells}</tr>")

    table_html = f"""
    <div class="table-wrapper">
        <table class="custom-table">
            <thead>
                <tr>{headers}</tr>
            </thead>
            <tbody>
                {''.join(rows)}
            </tbody>
        </table>
    </div>
    """

    st.markdown(
        table_html,
        unsafe_allow_html=True
    )

    if len(data) > max_rows:

        st.caption(
            f"Showing first {max_rows} of "
            f"{len(data):,} records. "
            "Download the CSV to view all records."
        )


# ==============================================================
# 5. DATABASE LOADING
# ==============================================================

@st.cache_data
def load_data():

    if not DB_FILE.exists():

        raise FileNotFoundError(
            f"Database not found: {DB_FILE}"
        )

    connection = sqlite3.connect(DB_FILE)

    try:

        data = pd.read_sql_query(
            "SELECT * FROM listings",
            connection
        )

    finally:

        connection.close()

    return data


try:

    df = load_data()

except Exception as error:

    st.error(
        f"Database loading failed: {error}"
    )

    st.info(
        "Check database/airbnb_analysis.db "
        "and make sure it contains the listings table."
    )

    st.stop()


# ==============================================================
# 6. DATA PREPARATION
# ==============================================================

required_columns = [
    "id",
    "neighbourhood",
    "room_type",
    "price",
    "availability_365",
    "number_of_reviews"
]

missing_columns = [
    column
    for column in required_columns
    if column not in df.columns
]

if missing_columns:

    st.error(
        f"Missing database columns: {missing_columns}"
    )

    st.stop()


numeric_columns = [
    "price",
    "availability_365",
    "number_of_reviews",
    "accommodates",
    "minimum_nights",
    "bedrooms",
    "beds",
    "reviews_per_month",
    "review_scores_rating",
    "latitude",
    "longitude"
]

for column in numeric_columns:

    if column in df.columns:

        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )


df["neighbourhood"] = (
    df["neighbourhood"]
    .fillna("Unknown")
    .astype(str)
)

df["room_type"] = (
    df["room_type"]
    .fillna("Unknown")
    .astype(str)
)

df["price"] = df["price"].fillna(0)

df["availability_365"] = (
    df["availability_365"].fillna(0)
)

df["number_of_reviews"] = (
    df["number_of_reviews"].fillna(0)
)

df = df[df["price"] > 0].copy()

if df.empty:

    st.error("No valid Airbnb listings found.")

    st.stop()


# ==============================================================
# 7. SIDEBAR FILTERS
# ==============================================================

st.sidebar.divider()

st.sidebar.subheader("🔎 Filter Listings")


# Neighbourhood filter

neighbourhoods = sorted(
    df["neighbourhood"].unique().tolist()
)

selected_neighbourhoods = st.sidebar.multiselect(
    "Neighbourhood",
    options=neighbourhoods,
    default=neighbourhoods
)


# Room type filter

room_types = sorted(
    df["room_type"].unique().tolist()
)

selected_room_types = st.sidebar.multiselect(
    "Room Type",
    options=room_types,
    default=room_types
)


# Price range

minimum_price = float(df["price"].min())

maximum_price = float(df["price"].max())

if minimum_price == maximum_price:

    selected_price_range = (
        minimum_price,
        maximum_price
    )

else:

    selected_price_range = st.sidebar.slider(
        "Price Range ($)",
        min_value=minimum_price,
        max_value=maximum_price,
        value=(minimum_price, maximum_price),
        step=1.0
    )


# Availability

selected_availability = st.sidebar.slider(
    "Maximum Availability (Days)",
    min_value=0,
    max_value=365,
    value=365
)


# Apply filters

filtered_df = df[
    df["neighbourhood"].isin(
        selected_neighbourhoods
    )
    &
    df["room_type"].isin(
        selected_room_types
    )
    &
    df["price"].between(
        selected_price_range[0],
        selected_price_range[1]
    )
    &
    (
        df["availability_365"]
        <= selected_availability
    )
].copy()


st.sidebar.divider()

st.sidebar.metric(
    "Filtered Listings",
    f"{len(filtered_df):,}"
)

st.sidebar.caption(
    f"Total database records: {len(df):,}"
)


if st.sidebar.button(
    "🔄 Reset Filters",
    use_container_width=True
):

    for key in [
        "dashboard_theme",
    ]:

        st.session_state.pop(
            key,
            None
        )

    st.rerun()


if filtered_df.empty:

    st.warning(
        "No listings match your selected filters. "
        "Please change the filters in the sidebar."
    )

    st.stop()


# ==============================================================
# 8. DASHBOARD HEADER
# ==============================================================

st.title("🏠 Airbnb Data Analytics")

st.markdown(
    """
    Explore Airbnb listings, pricing patterns,
    neighbourhood trends and property availability
    across New York City.
    """
)

st.caption(
    "Data Analysis | Python | Streamlit | SQLite"
)

st.divider()


# ==============================================================
# 9. KPI METRICS
# ==============================================================

total_listings = len(filtered_df)

average_price = filtered_df["price"].mean()

median_price = filtered_df["price"].median()

average_reviews = (
    filtered_df["number_of_reviews"].mean()
)

average_availability = (
    filtered_df["availability_365"].mean()
)


kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:

    st.metric(
        "Total Listings",
        f"{total_listings:,}"
    )

with kpi2:

    st.metric(
        "Average Price",
        f"${average_price:,.2f}"
    )

with kpi3:

    st.metric(
        "Median Price",
        f"${median_price:,.2f}"
    )

with kpi4:

    st.metric(
        "Average Reviews",
        f"{average_reviews:,.1f}"
    )


kpi5, kpi6 = st.columns(2)

with kpi5:

    st.metric(
        "Average Availability",
        f"{average_availability:.1f} days"
    )

with kpi6:

    st.metric(
        "Price Range",
        f"${filtered_df['price'].min():,.0f} - "
        f"${filtered_df['price'].max():,.0f}"
    )


# ==============================================================
# 10. CHART CONFIGURATION
# ==============================================================

sns.set_theme(
    style="whitegrid",
    rc={
        "figure.facecolor": COLORS["card"],
        "axes.facecolor": COLORS["plot"],
        "axes.edgecolor": COLORS["border"],
        "axes.labelcolor": COLORS["text"],
        "text.color": COLORS["text"],
        "xtick.color": COLORS["text"],
        "ytick.color": COLORS["text"],
        "grid.color": COLORS["grid"]
    }
)


def style_axis(
    ax,
    title,
    xlabel=None,
    ylabel=None
):

    ax.set_title(
        title,
        fontsize=11,
        fontweight="bold",
        color=COLORS["text"],
        pad=10
    )

    if xlabel:

        ax.set_xlabel(
            xlabel,
            fontsize=9,
            color=COLORS["text"]
        )

    if ylabel:

        ax.set_ylabel(
            ylabel,
            fontsize=9,
            color=COLORS["text"]
        )

    ax.tick_params(
        axis="both",
        labelsize=8,
        colors=COLORS["text"]
    )

    ax.grid(
        True,
        alpha=0.2,
        linestyle="--"
    )

    for spine in ax.spines.values():

        spine.set_color(
            COLORS["border"]
        )


def show_chart(fig, column):

    fig.tight_layout(pad=1.5)

    column.pyplot(
        fig,
        use_container_width=True
    )

    plt.close(fig)


# ==============================================================
# 11. CHART 1 AND CHART 2
# ==============================================================

st.divider()

st.header("📊 Price & Location Analysis")

chart1, chart2 = st.columns(2, gap="medium")


# Chart 1: Average Price by Room Type

with chart1:

    room_price = (
        filtered_df.groupby("room_type")["price"]
        .mean()
        .sort_values(ascending=False)
    )

    fig, ax = plt.subplots(
        figsize=(6, 3.5)
    )

    sns.barplot(
        x=room_price.index,
        y=room_price.values,
        hue=room_price.index,
        palette="Blues_r",
        legend=False,
        ax=ax
    )

    style_axis(
        ax,
        "Average Price by Room Type",
        "Room Type",
        "Average Price ($)"
    )

    show_chart(fig, chart1)


# Chart 2: Top 10 Neighbourhoods

with chart2:

    location_price = (
        filtered_df.groupby("neighbourhood")["price"]
        .mean()
        .nlargest(10)
        .sort_values()
    )

    fig, ax = plt.subplots(
        figsize=(6, 3.5)
    )

    sns.barplot(
        x=location_price.values,
        y=location_price.index,
        hue=location_price.index,
        palette="viridis",
        legend=False,
        ax=ax
    )

    style_axis(
        ax,
        "Top 10 Neighbourhoods by Price",
        "Average Price ($)",
        "Neighbourhood"
    )

    show_chart(fig, chart2)


# ==============================================================
# 12. CHART 3 AND CHART 4
# ==============================================================

st.divider()

st.header("🛏️ Room & Availability Analysis")

chart3, chart4 = st.columns(2, gap="medium")


# Chart 3: Room Type Distribution

with chart3:

    room_distribution = (
        filtered_df["room_type"].value_counts()
    )

    fig, ax = plt.subplots(
        figsize=(6, 3.5)
    )

    pie_colors = sns.color_palette(
        "Set2",
        len(room_distribution)
    )

    ax.pie(
        room_distribution.values,
        labels=room_distribution.index,
        autopct="%1.1f%%",
        startangle=90,
        colors=pie_colors,
        textprops={
            "color": COLORS["text"],
            "fontsize": 8
        }
    )

    ax.set_title(
        "Room Type Distribution",
        color=COLORS["text"],
        fontsize=11,
        fontweight="bold"
    )

    show_chart(fig, chart3)


# Chart 4: Availability Distribution

with chart4:

    fig, ax = plt.subplots(
        figsize=(6, 3.5)
    )

    sns.histplot(
        data=filtered_df,
        x="availability_365",
        bins=20,
        kde=True,
        color=COLORS["accent"],
        ax=ax
    )

    style_axis(
        ax,
        "Annual Availability Distribution",
        "Availability (Days)",
        "Number of Listings"
    )

    show_chart(fig, chart4)


# ==============================================================
# 13. CHART 5 AND CHART 6
# ==============================================================

st.divider()

st.header("⭐ Reviews & Price Distribution")

chart5, chart6 = st.columns(2, gap="medium")


# Chart 5: Price vs Reviews

with chart5:

    scatter_data = filtered_df[
        [
            "price",
            "number_of_reviews",
            "room_type"
        ]
    ].dropna()

    fig, ax = plt.subplots(
        figsize=(6, 3.5)
    )

    sns.scatterplot(
        data=scatter_data,
        x="number_of_reviews",
        y="price",
        hue="room_type",
        alpha=0.7,
        s=35,
        ax=ax
    )

    style_axis(
        ax,
        "Price vs Number of Reviews",
        "Number of Reviews",
        "Price ($)"
    )

    legend = ax.get_legend()

    if legend:

        legend.set_title("Room Type")

        legend.get_frame().set_facecolor(
            COLORS["card"]
        )

        legend.get_frame().set_edgecolor(
            COLORS["border"]
        )

        for text_item in legend.get_texts():

            text_item.set_color(
                COLORS["text"]
            )

    show_chart(fig, chart5)


# Chart 6: Price Distribution

with chart6:

    fig, ax = plt.subplots(
        figsize=(6, 3.5)
    )

    sns.histplot(
        data=filtered_df,
        x="price",
        bins=20,
        kde=True,
        color="#A78BFA",
        ax=ax
    )

    style_axis(
        ax,
        "Airbnb Price Distribution",
        "Price ($)",
        "Number of Listings"
    )

    show_chart(fig, chart6)


# ==============================================================
# 14. SQL ANALYSIS
# ==============================================================

st.divider()

st.header("🗄️ SQL Data Analysis")

st.markdown(
    "Explore the Airbnb database through seven meaningful "
    "SQL queries. Results follow your selected filters."
)


def run_sql_query(query, params=()):

    connection = sqlite3.connect(DB_FILE)

    try:

        result = pd.read_sql_query(
            query,
            connection,
            params=params
        )

    finally:

        connection.close()

    return result


# Build SQL filter conditions

sql_conditions = []

sql_params = []


# Neighbourhood condition

if selected_neighbourhoods:

    placeholders = ",".join(
        ["?"] * len(selected_neighbourhoods)
    )

    sql_conditions.append(
        f"neighbourhood IN ({placeholders})"
    )

    sql_params.extend(
        selected_neighbourhoods
    )

else:

    sql_conditions.append("1 = 0")


# Room type condition

if selected_room_types:

    placeholders = ",".join(
        ["?"] * len(selected_room_types)
    )

    sql_conditions.append(
        f"room_type IN ({placeholders})"
    )

    sql_params.extend(
        selected_room_types
    )

else:

    sql_conditions.append("1 = 0")


# Price condition

sql_conditions.append(
    "price BETWEEN ? AND ?"
)

sql_params.extend([
    selected_price_range[0],
    selected_price_range[1]
])


# Availability condition

sql_conditions.append(
    "availability_365 <= ?"
)

sql_params.append(
    selected_availability
)


where_clause = " AND ".join(
    sql_conditions
)


# Seven SQL queries

sql_queries = {

    "1. Total Listings": f"""
        SELECT
            COUNT(*) AS total_listings
        FROM listings
        WHERE {where_clause}
    """,

    "2. Average Price by Room Type": f"""
        SELECT
            room_type,
            ROUND(AVG(price), 2) AS average_price,
            COUNT(*) AS total_listings
        FROM listings
        WHERE {where_clause}
        GROUP BY room_type
        ORDER BY average_price DESC
    """,

    "3. Listings by Neighbourhood": f"""
        SELECT
            neighbourhood,
            COUNT(*) AS total_listings
        FROM listings
        WHERE {where_clause}
        GROUP BY neighbourhood
        ORDER BY total_listings DESC
        LIMIT 10
    """,

    "4. Top Expensive Neighbourhoods": f"""
        SELECT
            neighbourhood,
            ROUND(AVG(price), 2) AS average_price,
            COUNT(*) AS total_listings
        FROM listings
        WHERE {where_clause}
        GROUP BY neighbourhood
        HAVING COUNT(*) >= 1
        ORDER BY average_price DESC
        LIMIT 10
    """,

    "5. Average Availability by Room Type": f"""
        SELECT
            room_type,
            ROUND(AVG(availability_365), 2)
                AS average_availability
        FROM listings
        WHERE {where_clause}
        GROUP BY room_type
        ORDER BY average_availability DESC
    """,

    "6. Most Reviewed Listings": f"""
        SELECT
            name,
            neighbourhood,
            room_type,
            price,
            number_of_reviews
        FROM listings
        WHERE {where_clause}
        ORDER BY number_of_reviews DESC
        LIMIT 10
    """,

    "7. Price and Accommodation Analysis": f"""
        SELECT
            accommodates,
            COUNT(*) AS total_listings,
            ROUND(AVG(price), 2) AS average_price
        FROM listings
        WHERE {where_clause}
        GROUP BY accommodates
        ORDER BY accommodates
    """
}


for query_name, query in sql_queries.items():

    with st.expander(query_name):

        try:

            result = run_sql_query(
                query,
                tuple(sql_params)
            )

            display_themed_table(
                result,
                max_rows=100
            )

        except Exception as error:

            st.error(
                f"SQL query failed: {error}"
            )


# ==============================================================
# 15. AIRBNB LISTINGS TABLE
# ==============================================================

st.divider()

st.header("📋 Airbnb Listings")

st.caption(
    "Browse listing information based on your selected filters."
)


display_columns = [
    column
    for column in [
        "id",
        "name",
        "neighbourhood",
        "room_type",
        "property_type",
        "price",
        "accommodates",
        "bedrooms",
        "minimum_nights",
        "availability_365",
        "number_of_reviews",
        "review_scores_rating"
    ]
    if column in filtered_df.columns
]


display_themed_table(
    filtered_df[display_columns],
    max_rows=100
)


# ==============================================================
# 16. DOWNLOAD FILTERED DATA
# ==============================================================

st.divider()

st.header("⬇️ Download Data")

st.markdown(
    "Export the filtered Airbnb dataset as a CSV file."
)


csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")


st.download_button(
    label="⬇️ Download Filtered Airbnb Data (CSV)",
    data=csv_data,
    file_name="filtered_airbnb_data.csv",
    mime="text/csv",
    use_container_width=True
)


# ==============================================================
# 17. AUTOMATIC BUSINESS INSIGHTS
# ==============================================================

st.divider()

st.header("💡 Key Business Insights")


room_average = (
    filtered_df.groupby("room_type")["price"].mean()
)

neighbourhood_average = (
    filtered_df.groupby("neighbourhood")["price"].mean()
)


most_expensive_room = room_average.idxmax()

most_common_room = (
    filtered_df["room_type"].mode().iloc[0]
)

most_expensive_neighbourhood = (
    neighbourhood_average.idxmax()
)


insights = [

    (
        "💰 Most Expensive Room Type",
        most_expensive_room
    ),

    (
        "🏠 Most Common Room Type",
        most_common_room
    ),

    (
        "📍 Highest Average-Price Neighbourhood",
        most_expensive_neighbourhood
    ),

    (
        "📊 Average Listing Price",
        f"${average_price:,.2f}"
    )

]


insight_col1, insight_col2 = st.columns(2)


for index, (heading, value) in enumerate(insights):

    target_column = (
        insight_col1
        if index % 2 == 0
        else insight_col2
    )

    with target_column:

        st.markdown(
            f"""
            <div class="insight-card">

                <div class="insight-title">
                    {escape(heading)}
                </div>

                <div class="insight-value">
                    {escape(str(value))}
                </div>

            </div>
            """,
            unsafe_allow_html=True
        )


# ==============================================================
# 18. FOOTER
# ==============================================================

st.divider()

st.markdown(
    f"""
    <div style="
        text-align:center;
        padding:22px;
        color:{COLORS["muted"]};
    ">

        <h3 style="color:{COLORS["accent"]};">
            Airbnb Data Analysis Project
        </h3>

        <p>
            Built using Python | Streamlit | SQLite |
            Pandas | Matplotlib | Seaborn
        </p>

        <p>
            Academic Data Analytics Project
        </p>

    </div>
    """,
    unsafe_allow_html=True
)
