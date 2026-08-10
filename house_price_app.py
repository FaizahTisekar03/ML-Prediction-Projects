import streamlit as st
import pandas as pd

# =========================================================
# IMPORT YOUR ORIGINAL MODEL
# =========================================================

from house_price_prediction import model


# =========================================================
# PAGE SETTINGS
# =========================================================

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# CUSTOM CSS
# No HTML content is used below.
# =========================================================

st.markdown("""
<style>

/* Remove Streamlit top header */
header[data-testid="stHeader"] {
    display: none;
}

/* Main application */
.stApp {
    background-color: #0b0f14;
}

/* Remove excessive top space */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #121820;
    border-right: 1px solid #29333d;
}

/* Sidebar text */
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #f5f5f5 !important;
}

/* Titles */
h1, h2, h3 {
    color: #ffffff !important;
}

/* Normal text */
p, label {
    color: #d7dde3;
}

/* Metrics */
[data-testid="stMetric"] {
    background-color: #151d26;
    border: 1px solid #35414d;
    border-radius: 14px;
    padding: 18px;
}

[data-testid="stMetricLabel"] {
    color: #aeb8c2 !important;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
}

/* Selectbox */
div[data-baseweb="select"] > div {
    background-color: #202a34 !important;
    border: 1px solid #4a5865 !important;
    border-radius: 10px !important;
}

div[data-baseweb="select"] span {
    color: #ffffff !important;
}

/* Number inputs */
div[data-testid="stNumberInput"] input {
    background-color: #202a34 !important;
    color: #ffffff !important;
    border: 1px solid #4a5865 !important;
}

/* Buttons */
.stButton > button {
    height: 55px;
    border-radius: 12px;
    font-size: 17px;
    font-weight: 700;
}

/* Slider value */
[data-testid="stSlider"] {
    color: #ff7657;
}

/* Expander */
[data-testid="stExpander"] {
    background-color: #151d26;
    border: 1px solid #35414d;
    border-radius: 12px;
}

/* Success message */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Horizontal lines */
hr {
    border-color: #303b46;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## 🏠 Model Control")

    st.markdown("### Model Information")

    st.write("**Algorithm:** Linear Regression")
    st.write("**Dataset:** House Prices")
    st.write("**Feature:** Area")
    st.write("**Target:** Price")

    st.divider()

    st.markdown("### ⚙️ Settings")

    # Lakhs is clearly visible as the default option
    currency = st.selectbox(
        "Currency Display",
        ["Lakhs", "INR (₹)"],
        index=0
    )

    st.divider()

    st.markdown("### ℹ️ About")

    st.write(
        "This application uses a Linear Regression "
        "model to estimate house prices based on "
        "property area."
    )


# =========================================================
# MAIN HEADER
# =========================================================

st.title("🏠 House Price Prediction")

st.write(
    "Enter the property details below to estimate "
    "the house price using Linear Regression."
)


# =========================================================
# PROPERTY FEATURES
# =========================================================

st.header("🏠 Property Features")


left, right = st.columns([1.25, 0.9], gap="large")


# =========================================================
# LEFT COLUMN - HOUSE AREA
# =========================================================

with left:

    with st.container(border=True):

        st.subheader("📐 House Area")

        st.caption(
            "Select the total area of the property."
        )

        area = st.slider(
            "House Area (square feet)",
            min_value=600,
            max_value=2500,
            value=1700,
            step=100
        )

        st.metric(
            "Selected Area",
            f"{area:,} sq ft"
        )


# =========================================================
# RIGHT COLUMN - MODEL INFORMATION
# =========================================================

with right:

    st.subheader("📊 Model Information")

    model_col1, model_col2 = st.columns(2)

    with model_col1:

        st.metric(
            "Algorithm",
            "Linear Regression"
        )

    with model_col2:

        st.metric(
            "Training Records",
            "9"
        )

    model_col3, model_col4 = st.columns(2)

    with model_col3:

        st.metric(
            "Input Feature",
            "Area"
        )

    with model_col4:

        st.metric(
            "Target",
            "House Price"
        )


# =========================================================
# ADDITIONAL PROPERTY DETAILS
# =========================================================

st.header("🏠 Additional Details")

st.caption(
    "These details are collected for the property profile. "
    "Your existing model was trained using Area."
)


col1, col2, col3 = st.columns(3)


with col1:

    bedrooms = st.number_input(
        "🛏️ Bedrooms",
        min_value=1,
        max_value=10,
        value=3,
        step=1
    )


with col2:

    bathrooms = st.number_input(
        "🚿 Bathrooms",
        min_value=1,
        max_value=10,
        value=2,
        step=1
    )


with col3:

    parking = st.number_input(
        "🚗 Parking Spaces",
        min_value=0,
        max_value=10,
        value=1,
        step=1
    )


col4, col5, col6 = st.columns(3)


with col4:

    property_age = st.number_input(
        "🏗️ Property Age",
        min_value=0,
        max_value=100,
        value=5,
        step=1
    )


with col5:

    floors = st.number_input(
        "🏢 Floors",
        min_value=1,
        max_value=20,
        value=2,
        step=1
    )


with col6:

    balconies = st.number_input(
        "🌿 Balconies",
        min_value=0,
        max_value=10,
        value=1,
        step=1
    )


# =========================================================
# PREDICT BUTTON
# =========================================================

st.write("")

predict_button = st.button(
    "🔮  Predict House Price",
    type="primary",
    width="stretch"
)


# =========================================================
# PREDICTION
# =========================================================

if predict_button:

    try:

        # IMPORTANT:
        # Your original model uses Area as its input.
        # Therefore we only send Area to the model.

        new_data = pd.DataFrame({
            "Area": [area]
        })

        prediction = model.predict(new_data)

        predicted_price = float(prediction[0])


        # =================================================
        # RESULT
        # =================================================

        st.divider()

        st.header("💰 Prediction Result")


        # Currency display
        if currency == "Lakhs":

            price = f"₹{predicted_price:.2f} Lakhs"

        else:

            price = f"₹{predicted_price * 100000:,.0f}"


        # Main result
        st.success(
            f"Estimated House Price:  {price}"
        )


        # Result metrics
        result1, result2, result3 = st.columns(3)


        with result1:

            st.metric(
                "Estimated Price",
                price
            )


        with result2:

            st.metric(
                "Property Area",
                f"{area:,} sq ft"
            )


        with result3:

            st.metric(
                "Bedrooms",
                bedrooms
            )


        st.write("")


        result4, result5, result6 = st.columns(3)


        with result4:

            st.metric(
                "Bathrooms",
                bathrooms
            )


        with result5:

            st.metric(
                "Parking",
                parking
            )


        with result6:

            st.metric(
                "Property Age",
                f"{property_age} years"
            )


        # =================================================
        # GRAPH
        # =================================================

        st.divider()

        st.header("📈 Area vs House Price")

        chart_data = pd.DataFrame({

            "Area": [
                600,
                800,
                1000,
                1200,
                1500,
                1800,
                2000,
                2200,
                2500
            ],

            "Price (Lakhs)": [
                30,
                40,
                50,
                60,
                75,
                90,
                100,
                110,
                125
            ]
        })

        st.line_chart(
            chart_data.set_index("Area"),
            width="stretch"
        )


    except Exception as e:

        st.error(
            "Prediction could not be completed."
        )

        st.info(
            "Please check that your original "
            "house_price_prediction.py contains "
            "a trained model named 'model'."
        )


# =========================================================
# TRAINING DATASET
# =========================================================

st.divider()

with st.expander("📋 View Training Dataset"):

    dataset = pd.DataFrame({

        "Area (sq ft)": [
            600,
            800,
            1000,
            1200,
            1500,
            1800,
            2000,
            2200,
            2500
        ],

        "Price (Lakhs)": [
            30,
            40,
            50,
            60,
            75,
            90,
            100,
            110,
            125
        ]
    })

    st.dataframe(
        dataset,
        width="stretch",
        hide_index=True
    )


# =========================================================
# PROJECT SUMMARY
# =========================================================

st.divider()

st.header("📌 Project Summary")

summary1, summary2, summary3 = st.columns(3)


with summary1:

    st.info(
        "**Algorithm**\n\n"
        "Linear Regression"
    )


with summary2:

    st.info(
        "**Input**\n\n"
        "House Area"
    )


with summary3:

    st.info(
        "**Output**\n\n"
        "House Price"
    )


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "🏠 House Price Prediction • Machine Learning Project"
)