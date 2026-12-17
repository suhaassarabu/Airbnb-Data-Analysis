
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# Global chart settings
sns.set_theme(style="whitegrid")

def create_visualizations(df):

    charts = {}

    # ======================================
    # CHART 1: Average Price by Room Type
    # ======================================

    fig1, ax1 = plt.subplots(figsize=(9, 5))

    room_prices = (
        df.groupby("room_type")["price"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    sns.barplot(
        data=room_prices,
        x="room_type",
        y="price",
        hue="room_type",
        legend=False,
        ax=ax1
    )

    ax1.set_title(
        "Average Airbnb Price by Room Type",
        fontsize=15,
        fontweight="bold"
    )
    ax1.set_xlabel("Room Type")
    ax1.set_ylabel("Average Price ($)")
    ax1.tick_params(axis="x", rotation=15)

    fig1.tight_layout()
    charts["room_price"] = fig1


    # ======================================
    # CHART 2: Top 10 Neighbourhoods by Price
    # ======================================

    fig2, ax2 = plt.subplots(figsize=(10, 6))

    location_prices = (
        df.groupby("neighbourhood")["price"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    sns.barplot(
        data=location_prices,
        x="price",
        y="neighbourhood",
        hue="neighbourhood",
        legend=False,
        ax=ax2
    )

    ax2.set_title(
        "Top 10 Neighbourhoods by Average Price",
        fontsize=15,
        fontweight="bold"
    )
    ax2.set_xlabel("Average Price ($)")
    ax2.set_ylabel("Neighbourhood")

    fig2.tight_layout()
    charts["location_price"] = fig2


    # ======================================
    # CHART 3: Room Type Distribution
    # ======================================

    fig3, ax3 = plt.subplots(figsize=(8, 6))

    room_counts = df["room_type"].value_counts()

    ax3.pie(
        room_counts.values,
        labels=room_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )

    ax3.set_title(
        "Airbnb Room Type Distribution",
        fontsize=15,
        fontweight="bold"
    )

    fig3.tight_layout()
    charts["room_distribution"] = fig3


    # ======================================
    # CHART 4: Availability Distribution
    # ======================================

    fig4, ax4 = plt.subplots(figsize=(9, 5))

    sns.histplot(
        data=df,
        x="availability_365",
        bins=20,
        kde=True,
        ax=ax4
    )

    ax4.set_title(
        "Property Availability Throughout the Year",
        fontsize=15,
        fontweight="bold"
    )
    ax4.set_xlabel("Available Days (365)")
    ax4.set_ylabel("Number of Listings")

    fig4.tight_layout()
    charts["availability"] = fig4


    # ======================================
    # CHART 5: Price vs Number of Reviews
    # ======================================

    fig5, ax5 = plt.subplots(figsize=(9, 5))

    sns.scatterplot(
        data=df,
        x="number_of_reviews",
        y="price",
        hue="room_type",
        alpha=0.7,
        ax=ax5
    )

    ax5.set_title(
        "Airbnb Price vs Number of Reviews",
        fontsize=15,
        fontweight="bold"
    )
    ax5.set_xlabel("Number of Reviews")
    ax5.set_ylabel("Price ($)")

    fig5.tight_layout()
    charts["price_reviews"] = fig5


    # ======================================
    # CHART 6: Price Distribution
    # ======================================

    fig6, ax6 = plt.subplots(figsize=(9, 5))

    sns.histplot(
        data=df,
        x="price",
        bins=20,
        kde=True,
        ax=ax6
    )

    ax6.set_title(
        "Distribution of Airbnb Prices",
        fontsize=15,
        fontweight="bold"
    )
    ax6.set_xlabel("Price ($)")
    ax6.set_ylabel("Number of Listings")

    fig6.tight_layout()
    charts["price_distribution"] = fig6


    return charts


# ======================================
# TEST VISUALIZATION MODULE
# ======================================

if __name__ == "__main__":

    df = pd.read_csv("data/cleaned_airbnb.csv")

    charts = create_visualizations(df)

    for name, fig in charts.items():

        fig.savefig(
            f"data/{name}.png",
            dpi=150,
            bbox_inches="tight"
        )

        print(f"Created chart: {name}.png")

        plt.close(fig)

    print("\nAll six visualizations created successfully!")
