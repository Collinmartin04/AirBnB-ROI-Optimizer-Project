import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
import joblib

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------
st.set_page_config(
    page_title="Nashville Airbnb Analytics",
    page_icon="🏡",
    layout="wide"
)

# ----------------------------------
# LOAD DATA
# ----------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "nashville_cleaned.csv"

MODEL_PATH = BASE_DIR / "models" / "airbnb_price_model.joblib"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)



@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)

    data["price"] = pd.to_numeric(
        data["price"].astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False),
        errors="coerce"
    )

    data = data[
        data["price"].notna() &
        (data["price"] > 0)
    ].copy()

    # Exclude four suspicious hotel prices
    suspicious = (
        (data["room_type"] == "Hotel room") &
        (data["price"] == 50000)
    )
    data = data.loc[~suspicious].copy()

    return data

try:
    df = load_data()
except Exception as e:
    st.error(f"Error loading data: {e}")
    st.stop()

# ----------------------------------
# HEADER
# ----------------------------------
st.title("🏡 Nashville Airbnb Investment Analytics")

st.markdown(
    "Explore short-term rental pricing, compare Nashville "
    "neighborhoods, and estimate potential rental revenue."
)

st.caption(
    "Python | Pandas | SQL | Machine Learning | Streamlit"
)

st.divider()

# ----------------------------------
# SIDEBAR FILTERS
# ----------------------------------
st.sidebar.title("🔎 Market Filters")

room_types = st.sidebar.multiselect(
    "Room Type",
    sorted(df["room_type"].dropna().unique()),
    default=sorted(df["room_type"].dropna().unique())
)

neighborhoods = st.sidebar.multiselect(
    "Neighborhood",
    sorted(df["neighbourhood"].dropna().unique()),
    default=[],
    placeholder="All neighborhoods"
)

# Show every neighborhood if none are selected
if not neighborhoods:
    neighborhoods = df["neighbourhood"].dropna().unique()


filtered = df[
    df["room_type"].isin(room_types) &
    df["neighbourhood"].isin(neighborhoods)
].copy()

# ----------------------------------
# DASHBOARD TABS
# ----------------------------------

tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Market Overview",
    "📍 Neighborhood Analysis",
    "💰 Revenue Simulator",
    "🤖 Price Prediction"
])


# ----------------------------------
# TAB 1: MARKET OVERVIEW
# ----------------------------------
with tab1:

    st.subheader("Nashville Market Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Listings",
        f"{len(filtered):,}"
    )

    col2.metric(
        "Median Nightly Price",
        f"${filtered['price'].median():,.0f}"
        if not filtered.empty else "N/A"
    )

    col3.metric(
        "Average Nightly Price",
        f"${filtered['price'].mean():,.0f}"
        if not filtered.empty else "N/A"
    )

    col4.metric(
        "Neighborhoods",
        filtered["neighbourhood"].nunique()
    )

    st.divider()

    if not filtered.empty:

        room_summary = (
            filtered.groupby("room_type", as_index=False)
            .agg(
                median_price=("price", "median"),
                listings=("price", "size")
            )
        )

        left, right = st.columns(2)

        with left:
            st.subheader("Median Price by Room Type")

            fig = px.bar(
                room_summary,
                x="room_type",
                y="median_price",
                color="room_type",
                labels={
                    "room_type": "Room Type",
                    "median_price": "Median Nightly Price ($)"
                }
            )

            fig.update_layout(showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

        with right:
            st.subheader("Listing Distribution")

            fig = px.pie(
                room_summary,
                names="room_type",
                values="listings",
                hole=0.5
            )

            st.plotly_chart(fig, use_container_width=True)

        
            st.info(
                "Data note: Shared rooms and hotel rooms have "
                "small sample sizes. Their median nightly prices "
                "should be interpreted with caution."
            )


# ----------------------------------
# TAB 2: NEIGHBORHOOD ANALYSIS
# ----------------------------------
with tab2:

    st.subheader("Neighborhood Pricing Comparison")

    neighborhood_summary = (
        filtered.groupby("neighbourhood")
        .agg(
            listings=("price", "size"),
            median_price=("price", "median"),
            avg_price=("price", "mean")
        )
        .query("listings >= 20")
        .sort_values("median_price", ascending=False)
    )

    if not neighborhood_summary.empty:

        top_10 = neighborhood_summary.head(10).reset_index()

        fig = px.bar(
            top_10,
            x="neighbourhood",
            y=["median_price", "avg_price"],
            barmode="group",
            title="Top 10 Neighborhoods by Median Price",
            labels={
                "value": "Nightly Price ($)",
                "neighbourhood": "Neighborhood",
                "variable": "Price Metric"
            }
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Neighborhood Market Data")

        st.dataframe(
            neighborhood_summary.round(2),
            use_container_width=True
        )

        st.info(
            "Neighborhoods require at least 20 priced listings. "
            "Median prices are less sensitive to extreme values "
            "than average prices."
        )
    else:
        st.warning(
            "No neighborhoods meet the minimum listing threshold "
            "with the selected filters."
        )

# ----------------------------------
# TAB 3: REVENUE SIMULATOR
# ----------------------------------
with tab3:

    st.subheader("Estimated Rental Revenue Calculator")

    st.write(
        "Adjust the assumptions below to estimate "
        "potential rental revenue."
    )

    col1, col2 = st.columns(2)

    with col1:
        nightly_rate = st.slider(
            "Nightly Rate ($)",
            30, 1000, 150
        )

        available_days = st.slider(
            "Available Days per Year",
            0, 365, 300
        )

    with col2:
        occupancy = st.slider(
            "Occupancy Rate (%)",
            10, 100, 65
        )

        expense_rate = st.slider(
            "Operating Expenses (% of Revenue)",
            0, 80, 30
        )

    annual_revenue = (
        nightly_rate *
        available_days *
        (occupancy / 100)
    )

    monthly_revenue = annual_revenue / 12

    annual_expenses = annual_revenue * (expense_rate / 100)

    annual_operating_income = annual_revenue - annual_expenses

    st.divider()

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Estimated Monthly Revenue",
        f"${monthly_revenue:,.0f}"
    )

    c2.metric(
        "Estimated Annual Revenue",
        f"${annual_revenue:,.0f}"
    )

    c3.metric(
        "Estimated Annual Operating Income",
        f"${annual_operating_income:,.0f}"
    )

    st.caption(
        "This is a scenario-based estimate, not verified "
        "booking revenue or investment ROI. Operating income "
        "excludes financing costs and any expenses not included "
        "in the selected expense percentage."
    )



# ----------------------------------
# TAB 4: MACHINE LEARNING PREDICTION
# ----------------------------------
with tab4:

    st.subheader("🤖 Airbnb Nightly Price Predictor")

    st.write(
        "Estimate a Nashville Airbnb listing's nightly price "
        "using a trained Random Forest regression model."
    )

    try:
        price_model = load_model()
    except Exception as e:
        st.error(f"Unable to load prediction model: {e}")
        st.stop()

    left, right = st.columns(2)

    with left:
        neighborhood_input = st.selectbox(
            "Neighborhood",
            sorted(df["neighbourhood"].dropna().unique())
        )

        room_input = st.selectbox(
            "Room Type",
            sorted(df["room_type"].dropna().unique())
        )

        minimum_nights_input = st.number_input(
            "Minimum Nights",
            min_value=1,
            max_value=365,
            value=2
        )

        host_listings_input = st.number_input(
            "Host Listing Count",
            min_value=1,
            value=1
        )

    with right:
        reviews_input = st.number_input(
            "Number of Reviews",
            min_value=0,
            value=0
        )

        reviews_month_input = st.number_input(
            "Reviews per Month",
            min_value=0.0,
            value=0.0,
            step=0.1
        )

        availability_input = st.slider(
            "Availability (Days per Year)",
            0, 365, 180
        )

    if st.button("Predict Nightly Price", type="primary"):

        input_data = pd.DataFrame([{
            "neighbourhood": neighborhood_input,
            "room_type": room_input,
            "minimum_nights": minimum_nights_input,
            "number_of_reviews": reviews_input,
            "reviews_per_month": reviews_month_input,
            "availability_365": availability_input,
            "calculated_host_listings_count": host_listings_input
        }])

        predicted_price = price_model.predict(input_data)[0]

        st.success(
            f"Estimated Nightly Listing Price: "
            f"${predicted_price:,.2f}"
        )

        st.caption(
            "Model test MAE: $62.89. Predictions are estimates "
            "of listed nightly prices, not guaranteed booking "
            "rates, revenue, or investment returns."
        )

    st.info(
        "This model was trained on historical listing data. "
        "Review activity is an input, so predictions for new "
        "properties with no review history may be less reliable. "
        "Luxury properties also showed larger prediction errors."
    )


# ----------------------------------
# FOOTER
# ----------------------------------
st.divider()

st.caption(
    "Nashville Airbnb Analytics | Portfolio Project | "
    "Listed prices do not guarantee bookings or revenue."
)
