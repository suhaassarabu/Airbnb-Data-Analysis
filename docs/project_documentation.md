# 🏡 Airbnb Data Analysis – New York City

### An End-to-End Data Analytics and Interactive Visualization Project

A Python-based data analytics project that explores Airbnb listings in New York City. The project processes raw listing data, performs data cleaning, stores the cleaned records in SQLite, executes SQL queries, generates visualizations, and presents insights through an interactive Streamlit dashboard.

---

## 📌 Project Overview

Airbnb provides accommodation listings across different neighbourhoods, property types, and room categories. Understanding listing prices, availability, and customer reviews can help identify useful patterns in the short-term rental market.

This project analyses Airbnb listing data to explore:

- Average prices across different room types.
- Price variations across neighbourhoods.
- Distribution of Airbnb room categories.
- Listing availability.
- Relationship between prices and reviews.
- Overall price distribution.

The project follows a complete data analytics workflow, from dataset collection to interactive dashboard development.

---

## 🎯 Project Objectives

1. Collect Airbnb listing data for New York City.
2. Clean and preprocess the raw dataset.
3. Handle missing values, duplicates, invalid records, and outliers.
4. Store the cleaned dataset in an SQLite database.
5. Perform meaningful SQL-based analysis.
6. Generate six visualizations using Matplotlib and Seaborn.
7. Develop an interactive dashboard using Streamlit.
8. Present useful findings through charts, tables, filters, and statistics.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| SQLite | Database management |
| SQL | Data querying and analysis |
| Streamlit | Interactive web dashboard |
| scikit-learn | Categorical encoding |

---

## 📂 Dataset Description

**Dataset source:** [Inside Airbnb](https://insideairbnb.com/get-the-data/)

**Location:** New York City, USA

**Dataset file:** `listings.csv.gz`

The dataset contains information about Airbnb properties, including:

- Listing ID and name.
- Neighbourhood.
- Room type and property type.
- Price.
- Accommodates, bedrooms, and beds.
- Availability.
- Number of reviews.
- Review scores.

**Dataset snapshot used in this project:**

| Description | Value |
|---|---:|
| Original records | 500 |
| Original columns | 90 |
| Final cleaned records | 446 |
| Final selected columns | 24 |
| Missing values after cleaning | 0 |

*Note: The current project run uses a 500-record sample. Findings should not be generalized to the entire New York City Airbnb market.*

---

## 🔄 Project Workflow

1. Dataset collection
2. Dataset validation
3. Data cleaning and preprocessing
4. SQLite database creation
5. SQL-based analysis
6. Data visualization
7. Streamlit dashboard development
8. Results and insights

---

## 🧹 Data Cleaning Process

The raw Airbnb dataset was processed using Pandas and NumPy.

The following operations were performed:

- Selected relevant columns.
- Handled missing neighbourhood values.
- Converted currency-formatted prices into numeric values.
- Removed duplicate listing IDs.
- Removed records with invalid prices and availability.
- Filled remaining missing numerical and text values.
- Encoded categorical columns.
- Detected price outliers using the Interquartile Range (IQR) method.

### Cleaning Results

| Stage | Records |
|---|---:|
| Original dataset | 500 |
| Removed during validation | 34 |
| Removed as price outliers | 20 |
| Final cleaned dataset | **446** |

Final dataset: `data/cleaned_airbnb.csv`

---

## 🗄️ Database and SQL Analysis

The cleaned dataset is stored in an SQLite database.

**Database:** `airbnb_analysis.db`

**Table:** `listings`

The project includes SQL analysis such as:

1. Total number of listings.
2. Average price by room type.
3. Number of listings by neighbourhood.
4. Top neighbourhoods by average price.
5. Average availability by room type.
6. Most-reviewed listings.
7. Price and accommodation analysis.

---

## 📊 Data Visualizations

Six visualizations were generated using Matplotlib and Seaborn.

| No. | Visualization | Purpose |
|---|---|---|
| 1 | Average Price by Room Type | Compare prices across room categories |
| 2 | Top 10 Neighbourhoods by Average Price | Explore neighbourhood price patterns |
| 3 | Room Type Distribution | Understand listing composition |
| 4 | Availability Distribution | Analyse listing availability |
| 5 | Price vs Number of Reviews | Explore price and review patterns |
| 6 | Price Distribution | Understand price spread |

Generated chart images are stored in the `data/` directory.

---

## 💻 Interactive Streamlit Dashboard

The Streamlit application provides an interactive interface for exploring Airbnb listing data.

### Dashboard Features

- Dark and Light themes.
- Neighbourhood filtering.
- Room type filtering.
- Price range filtering.
- Availability filtering.
- Key performance indicators.
- Six interactive visualizations.
- SQL analysis results.
- Filtered listing tables.
- CSV data download.
- Automatic analytical insights.

---

## 👥 Team Members and Contributions

This project was developed collaboratively by four members.

### 1. Jayadeep – Team Leader

**Contribution: Dataset Collection, Validation and Project Coordination**

- Collected the Airbnb dataset from Inside Airbnb.
- Performed initial dataset validation.
- Checked dataset structure, columns, and data types.
- Coordinated project development and integration.
- Assisted with overall project organization.

**Assigned files:**
- `check_dataset.py`
- `data/listings.csv.gz`
- `docs/dataset_description.md`

### 2. Charani – Data Preprocessing

**Contribution: Data Cleaning and Preprocessing**

- Handled missing values and duplicate records.
- Converted price values into numeric format.
- Removed invalid records and outliers.
- Performed categorical encoding.
- Generated the final cleaned dataset.

**Assigned files:**
- `preprocessing/cleaning.py`
- `data/cleaned_airbnb.csv`

### 3. Thirumala Reddy – Database and SQL Analysis

**Contribution: Database Management and SQL Queries**

- Designed the SQLite database.
- Stored the cleaned Airbnb dataset.
- Created SQL queries for data analysis.
- Analysed room types, neighbourhoods, prices, and reviews.
- Supported database integration.

**Assigned files:**
- `database/db.py`
- `database/queries.sql`
- `database/airbnb_analysis.db`

### 4. Suhaas – Visualization and Dashboard Development

**Contribution: Data Visualization and Streamlit Application**

- Developed six visualizations using Matplotlib and Seaborn.
- Designed the Streamlit dashboard.
- Implemented interactive filtering.
- Integrated SQL results and listing data.
- Developed Dark and Light theme support.
- Implemented dashboard metrics and CSV export.

**Assigned files:**
- `analysis/visualization.py`
- `data/*.png`
- `app.py`
- `requirements.txt`

*The contribution descriptions should be updated if the actual work distribution differs.*

---

## 📁 Project Structure

```text
Airbnb-Data-Analysis/
│
├── app.py
├── check_dataset.py
├── requirements.txt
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
    ├── project_documentation.md
    └── dataset_description.md
```

---

## ▶️ How to Run the Project

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Airbnb-Data-Analysis
```

### Step 2: Create a virtual environment

```bash
python3 -m venv .venv
```

### Step 3: Activate the environment

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

---

## 📈 Results

The final cleaned sample contains 446 Airbnb listings.

| Metric | Result |
|---|---:|
| Average price | $152.38 |
| Median price | $139.35 |
| Minimum price | $29.80 |
| Maximum price | $387.00 |
| Missing values | 0 |

These statistics describe the cleaned sample used in this project.

---

## ⚠️ Limitations

- The current dataset run contains only 500 original records.
- Removing price outliers using IQR may exclude some legitimate high-priced properties.
- The analysis represents the available dataset and not necessarily the entire Airbnb market.

---

## 🚀 Future Enhancements

- Analyse a larger Airbnb dataset.
- Add geographical maps of listing locations.
- Add advanced statistical analysis.
- Explore price prediction using machine learning.
- Deploy the Streamlit dashboard publicly.
- Add more interactive filters and comparisons.

---

## 🎓 Academic Project

**Project Title:** Airbnb Data Analysis – New York City

**Team Leader:** Jayadeep

**Team Members:** Charani, Thirumala Reddy, Suhaas

**Domain:** Data Analytics and Visualization

---

## 🙌 Acknowledgement

We would like to thank our faculty for their guidance and support throughout this project. We also acknowledge Inside Airbnb for providing the dataset used in this analysis.

**Thank you for exploring our project!**
