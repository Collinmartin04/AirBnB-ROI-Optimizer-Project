# 🏡 Airbnb ROI Optimizer | Nashville Rental Analytics

### Python • SQL • Machine Learning • Streamlit

[![Launch Live Dashboard](https://img.shields.io/badge/🚀_Launch_Live_Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](YOUR_STREAMLIT_APP_URL)

An interactive data analytics and machine learning project that analyzes Airbnb listings in Nashville, Tennessee, to identify pricing trends, compare neighborhoods, estimate potential rental revenue, and predict nightly listing prices.

The goal is to turn raw Airbnb data into actionable insights for short-term rental market analysis and investment planning.


## 🚀 Project Features

- **Interactive Dashboard:** Explore Airbnb listing prices, property types, and neighborhood trends using Streamlit.
- **Exploratory Data Analysis:** Investigate missing values, outliers, pricing distributions, and market patterns.
- **SQL Analytics:** Compare neighborhood performance using aggregations, CTEs, and window functions.
- **Machine Learning:** Predict nightly listing prices using Random Forest regression.
- **Revenue Simulator:** Estimate potential monthly and annual rental revenue based on pricing, availability, occupancy, and operating expense assumptions.

## 📊 Dataset & Key Findings

**Data Source:** [Inside Airbnb](https://insideairbnb.com/), Nashville, Tennessee

- **9,698** original Airbnb listings across 18 columns.
- **6,850** listings retained for pricing analysis after removing missing or invalid prices and four potentially anomalous $50,000 hotel listings.
- **$158** median nightly listing price.
- **District 2:** Highest median nightly price among neighborhoods with at least 20 valid-priced listings, at $189.
- **District 17:** Median nightly price of $181 across 880 analyzed listings.

Exploratory analysis also revealed significant pricing outliers, demonstrating the importance of data cleaning and using robust statistics.

## 🤖 Machine Learning Results

Developed and evaluated Random Forest regression models using seven listing features, including neighborhood, room type, review activity, minimum nights, and availability.

| Model | MAE | RMSE |
|---|---:|---:|
| Median Baseline | $82.41 | $165.11 |
| Random Forest | $68.84 | $146.34 |
| **Log-Target Random Forest** | **$62.89** | **$146.14** |

**Key result:** The log-transformed Random Forest reduced test-set mean absolute error by **23.7%** compared with the baseline.

Additional five-fold cross-validation produced an average MAE of **$68.39**, highlighting the importance of evaluating model reliability across different data splits.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python & Pandas | Data cleaning and analysis |
| SQLite & SQL | Data querying and aggregation |
| Scikit-learn | Machine learning and model evaluation |
| Matplotlib & Seaborn | Exploratory visualizations |
| Plotly | Interactive dashboard charts |
| Streamlit | Dashboard development |
| Jupyter Notebook | Analysis and experimentation |

## 📂 Project Structure

- `dashboard/app.py` - Interactive Streamlit dashboard
- `notebooks/` - Data cleaning, EDA, and machine learning experiments
- `sql/` - SQL queries for neighborhood pricing analysis
- `models/` - Saved machine learning model
- `data/processed/` - Cleaned Airbnb dataset
- `requirements.txt` - Python dependencies

The application and project files are currently located within the `AirBnB ROI Optimizer Project` folder.

## 💻 Running the Project

1. Clone this repository:

   `git clone https://github.com/Collinmartin04/AirBnB-ROI-Optimizer-Project.git`

2. Navigate to the application directory:

   `cd "AirBnB-ROI-Optimizer-Project/AirBnB ROI Optimizer Project"`

3. Install dependencies:

   `python -m pip install -r requirements.txt`

4. Launch the Streamlit dashboard:

   `python -m streamlit run dashboard/app.py`

5. Open `http://localhost:8501` in your browser.

## ⚠️ Limitations

Airbnb prices represent advertised listing rates, not verified booking revenue. Revenue projections rely on user-defined assumptions, and machine learning predictions are less reliable for unusually expensive properties. The analysis should not be treated as guaranteed investment returns.

## 👤 Author

**Collin Martin**

- [LinkedIn](https://www.linkedin.com/in/collin-martin-6461482b5/)
- [GitHub](https://github.com/Collinmartin04)