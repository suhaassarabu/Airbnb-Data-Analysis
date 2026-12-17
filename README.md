# 🏠 Airbnb Data Analysis – New York City

An end-to-end data analytics project that explores Airbnb listings in New York City using Python, data visualization, SQL, SQLite, and Streamlit.

## 📌 Project Overview

This project analyzes Airbnb listing data to understand pricing patterns, room types, neighbourhood distribution, availability, and customer reviews.

It includes a complete data analytics workflow, from dataset collection and preprocessing to database management, visualization, and an interactive Streamlit dashboard.

## 🎯 Objectives

- Collect and explore Airbnb listing data.
- Clean missing, invalid, and duplicate records.
- Analyze room types, prices, neighbourhoods, and availability.
- Store cleaned data in an SQLite database.
- Execute meaningful SQL queries.
- Create visualizations using Matplotlib and Seaborn.
- Build an interactive dashboard using Streamlit.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| SQLite | Database management |
| SQL | Data querying |
| Streamlit | Interactive dashboard |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
Airbnb-Data-Analysis/
│
├── app.py
├── check_dataset.py
├── requirements.txt
├── .gitignore
│
├── data/
│   ├── listings.csv.gz
│   ├── cleaned_airbnb.csv
│   ├── room_price.png
│   ├── location_price.png
│   ├── room_distribution.png
│   ├── availability.png
│   ├── price_reviews.png
│   └── price_distribution.png
│
├── preprocessing/
│   └── cleaning.py
│
├── database/
│   ├── db.py
│   ├── queries.sql
│   └── airbnb_analysis.db
│
├── analysis/
│   └── visualization.py
│
└── docs/
    └── project_documentation.md
```

## 📊 Data Analysis and Visualizations

The project includes six visualizations:

1. Average price by room type.
2. Average price by neighbourhood.
3. Distribution of room types.
4. Listing availability analysis.
5. Price versus number of reviews.
6. Price distribution analysis.

## 🧹 Data Preprocessing

The dataset undergoes the following preprocessing operations:

- Selection of relevant columns.
- Handling missing values.
- Duplicate record removal.
- Price conversion from text to numeric values.
- Validation of prices and availability.
- Outlier detection using the IQR method.
- Encoding categorical variables.
- Exporting the cleaned dataset.

### Dataset Summary

| Metric | Result |
|---|---:|
| Original records | 500 |
| Records after cleaning | 446 |
| Records removed | 54 |
| Final columns | 24 |
| Average price | 152.38 |
| Median price | 139.35 |

*These statistics describe the 500-record dataset sample used in this project, not all Airbnb listings in New York City.*

## 🗄️ Database and SQL

SQLite is used to store the cleaned Airbnb dataset.

The project includes SQL queries for:

- Total number of listings.
- Average price by room type.
- Listings by neighbourhood.
- Highest average-price neighbourhoods.
- Average availability by room type.
- Most reviewed listings.

## 🖥️ Interactive Dashboard

The Streamlit dashboard provides:

- Dark and light themes.
- Neighbourhood and room-type filters.
- Price and availability filters.
- Key performance indicators.
- Interactive data visualizations.
- SQL-based analysis.
- Listing tables.
- CSV data download.
- Automated insights.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/suhaassarabu/Airbnb-Data-Analysis.git
cd Airbnb-Data-Analysis
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the dashboard

```bash
streamlit run app.py
```

The application will open in your browser.

## 👥 Team Members and Contributions

| Team Member | Responsibility |
|---|---|
| Jayadeep (Team Leader) | Dataset collection, validation, and project coordination |
| Charani | Data preprocessing and cleaning |
| Thirumala Reddy | SQLite database management and SQL queries |
| Suhaas Sarabu | Data visualization and Streamlit dashboard |

*The contribution descriptions should reflect the actual work completed by each member.*

## 📚 Documentation

Detailed project documentation is available in:

`docs/project_documentation.md`

## 🔮 Future Enhancements

- Expand the dataset with more Airbnb listings.
- Add machine learning-based price prediction.
- Introduce advanced geographical analysis.
- Add more interactive dashboard features.
- Deploy the application publicly.

## 👨‍💻 Repository

GitHub: https://github.com/suhaassarabu/Airbnb-Data-Analysis

---

**Academic Project – Data Analytics**

Built using Python, Pandas, SQL, SQLite, Matplotlib, Seaborn, and Streamlit.
