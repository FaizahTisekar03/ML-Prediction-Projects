import streamlit as st
import pandas as pd

# Import the trained model from your original file
from student_marks_prediction import model


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Student Marks Prediction",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

/* Remove top white header */
header[data-testid="stHeader"] {
    display: none;
}

/* Main background */
.stApp {
    background-color: #0b0f14;
}

/* Main spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #121820;
    border-right: 1px solid #29333d;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #f5f5f5 !important;
}


/* Headings */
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


/* Number input */
div[data-testid="stNumberInput"] input {
    background-color: #202a34 !important;
    color: #ffffff !important;
    border: 1px solid #4a5865 !important;
}


/* Slider */
[data-testid="stSlider"] {
    color: #ff7657;
}


/* Button */
.stButton > button {
    height: 55px;
    border-radius: 12px;
    font-size: 17px;
    font-weight: 700;
}


/* Expander */
[data-testid="stExpander"] {
    background-color: #151d26;
    border: 1px solid #35414d;
    border-radius: 12px;
}


/* Alerts */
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

    st.markdown("## 🎓 Student Marks")

    st.markdown("### Model Information")

    st.write("**Algorithm:** Linear Regression")
    st.write("**Dataset:** Student Marks")
    st.write("**Input:** Study Hours")
    st.write("**Output:** Marks")

    st.divider()

    st.markdown("### ⚙️ Settings")

    st.write("Prediction Range")
    st.write("0 – 100 Marks")

    st.divider()

    st.markdown("### ℹ️ About")

    st.write(
        "This application uses a Linear Regression "
        "model to predict student marks based on "
        "the number of study hours."
    )


# =========================================================
# MAIN HEADER
# =========================================================

st.title("🎓 Student Marks Prediction")

st.write(
    "Enter the number of study hours to estimate "
    "the student's expected marks using Linear Regression."
)


# =========================================================
# STUDENT INFORMATION
# =========================================================

st.header("📚 Student Study Details")


left, right = st.columns([1.2, 0.8], gap="large")


# =========================================================
# LEFT COLUMN - STUDY HOURS
# =========================================================

with left:

    with st.container(border=True):

        st.subheader("⏱️ Study Hours")

        st.caption(
            "Select how many hours the student studies."
        )

        hours = st.slider(
            "Daily Study Hours",
            min_value=1.0,
            max_value=12.0,
            value=6.0,
            step=0.5
        )

        st.metric(
            "Selected Study Time",
            f"{hours:.1f} Hours"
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
            "Input",
            "Hours"
        )

    with model_col4:

        st.metric(
            "Output",
            "Marks"
        )


# =========================================================
# ADDITIONAL STUDENT DETAILS
# =========================================================

st.header("👨‍🎓 Student Details")

st.caption(
    "These details help describe the student profile. "
    "Your current model uses Study Hours for prediction."
)


col1, col2, col3 = st.columns(3)


with col1:

    attendance = st.number_input(
        "📅 Attendance (%)",
        min_value=0,
        max_value=100,
        value=80,
        step=1
    )


with col2:

    revision_hours = st.number_input(
        "📖 Revision Hours",
        min_value=0.0,
        max_value=12.0,
        value=2.0,
        step=0.5
    )


with col3:

    practice_tests = st.number_input(
        "📝 Practice Tests",
        min_value=0,
        max_value=20,
        value=3,
        step=1
    )


# =========================================================
# PREDICTION BUTTON
# =========================================================

st.write("")

predict_button = st.button(
    "🎯  Predict Student Marks",
    type="primary",
    width="stretch"
)


# =========================================================
# PREDICTION
# =========================================================

if predict_button:

    try:

        # Your original model was trained using Hours.
        # Therefore only Hours is sent to the model.

        new_data = pd.DataFrame({
            "Hours": [hours]
        })

        prediction = model.predict(new_data)

        predicted_marks = float(prediction[0])


        # Keep prediction between 0 and 100
        predicted_marks = max(
            0,
            min(100, predicted_marks)
        )


        # =================================================
        # PREDICTION RESULT
        # =================================================

        st.divider()

        st.header("🎯 Prediction Result")


        st.success(
            f"Predicted Marks: {predicted_marks:.2f} / 100"
        )


        result1, result2, result3 = st.columns(3)


        with result1:

            st.metric(
                "Predicted Marks",
                f"{predicted_marks:.2f}"
            )


        with result2:

            st.metric(
                "Study Hours",
                f"{hours:.1f} Hours"
            )


        with result3:

            if predicted_marks >= 90:
                performance = "Excellent"
            elif predicted_marks >= 75:
                performance = "Very Good"
            elif predicted_marks >= 60:
                performance = "Good"
            elif predicted_marks >= 40:
                performance = "Average"
            else:
                performance = "Needs Improvement"

            st.metric(
                "Performance",
                performance
            )


        # =================================================
        # PERFORMANCE MESSAGE
        # =================================================

        if predicted_marks >= 90:

            st.success(
                "🌟 Excellent predicted performance!"
            )

        elif predicted_marks >= 75:

            st.success(
                "👏 Very good predicted performance!"
            )

        elif predicted_marks >= 60:

            st.info(
                "👍 Good predicted performance."
            )

        elif predicted_marks >= 40:

            st.warning(
                "📚 Average predicted performance. "
                "More study may help improve the marks."
            )

        else:

            st.warning(
                "📖 More preparation may be needed."
            )


        # =================================================
        # STUDENT PROFILE
        # =================================================

        st.divider()

        st.header("👨‍🎓 Student Profile")


        profile1, profile2, profile3 = st.columns(3)


        with profile1:

            st.metric(
                "Attendance",
                f"{attendance}%"
            )


        with profile2:

            st.metric(
                "Revision Hours",
                f"{revision_hours:.1f}"
            )


        with profile3:

            st.metric(
                "Practice Tests",
                practice_tests
            )


        # =================================================
        # GRAPH
        # =================================================

        st.divider()

        st.header("📈 Study Hours vs Marks")


        chart_data = pd.DataFrame({

            "Study Hours": [
                2, 3, 4, 5, 6,
                7, 8, 9, 10
            ],

            "Marks": [
                35, 45, 50, 60, 65,
                72, 80, 88, 95
            ]
        })


        st.line_chart(
            chart_data.set_index("Study Hours"),
            width="stretch"
        )


    except Exception as e:

        st.error(
            "Prediction could not be completed."
        )

        st.info(
            "Please check that your original "
            "student_marks_prediction.py contains "
            "a trained model named 'model'."
        )


# =========================================================
# TRAINING DATASET
# =========================================================

st.divider()

with st.expander("📋 View Training Dataset"):

    dataset = pd.DataFrame({

        "Study Hours": [
            2, 3, 4, 5, 6,
            7, 8, 9, 10
        ],

        "Marks": [
            35, 45, 50, 60, 65,
            72, 80, 88, 95
        ]
    })


    st.dataframe(
        dataset,
        width="stretch",
        hide_index=True
    )


# =========================================================
# MODEL EVALUATION
# =========================================================

st.divider()

st.header("📊 Model Evaluation")

st.write(
    "The model is evaluated using Mean Absolute Error (MAE)."
)


# Calculate MAE using the same split as your original code

from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error


evaluation_data = pd.DataFrame({
    "Hours": [
        2, 3, 4, 5, 6,
        7, 8, 9, 10
    ],

    "Marks": [
        35, 45, 50, 60, 65,
        72, 80, 88, 95
    ]
})


X = evaluation_data[["Hours"]]
y = evaluation_data["Marks"]


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


test_prediction = model.predict(X_test)

mae = mean_absolute_error(
    y_test,
    test_prediction
)


eval_col1, eval_col2 = st.columns(2)


with eval_col1:

    st.metric(
        "Mean Absolute Error",
        f"{mae:.2f}"
    )


with eval_col2:

    st.metric(
        "Model",
        "Linear Regression"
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
        "Study Hours"
    )


with summary3:

    st.info(
        "**Output**\n\n"
        "Student Marks"
    )


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "🎓 Student Marks Prediction • Machine Learning Project"
)