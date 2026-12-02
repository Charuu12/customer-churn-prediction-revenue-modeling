import streamlit as st
import requests
import os

API_URL = os.getenv(
    "API_URL",
    "https://customer-churn-api-c6y7.onrender.com/predict"
)

st.set_page_config(
    page_title="Customer Churn Intelligence",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: linear-gradient(135deg, #000000 0%, #050b1f 35%, #0a1f4d 70%, #0d3b8c 100%);
        background-attachment: fixed;
        color: #e6edf7;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    footer {
        visibility: hidden;
    }

    .block-container {
        padding-top: 2rem;
        max-width: 1200px;
    }

    /* Hero title */
    .hero-title {
        font-size: 2.3rem;
        font-weight: 700;
        background: linear-gradient(90deg, #ffffff, #4da3ff, #00d4ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }

    .hero-subtitle {
        color: #9bb3d6;
        font-size: 0.9rem;
        margin-bottom: 1.5rem;
    }

    /* Section headings */
    h3 {
        color: #ffffff !important;
        font-size: 1.15rem !important;
        font-weight: 600 !important;
        border-left: 4px solid #00d4ff;
        padding-left: 12px;
        margin-top: 0.5rem;
    }

    /* Glass cards */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(77, 163, 255, 0.25) !important;
        border-radius: 16px;
        backdrop-filter: blur(12px);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.45);
        padding: 0.5rem 0.75rem;
        transition: all 0.3s ease;
    }

    div[data-testid="stVerticalBlockBorderWrapper"]:hover {
        border-color: rgba(0, 212, 255, 0.6) !important;
        box-shadow: 0 8px 40px rgba(0, 150, 255, 0.25);
    }

    /* Labels */
    label, .stMarkdown p {
        color: #c9d8f0 !important;
        font-size: 0.9rem !important;
    }

    /* Inputs */
    div[data-baseweb="input"],
    div[data-baseweb="input"] > div,
    div[data-baseweb="select"] > div,
    div[data-testid="stNumberInputContainer"] {
        background-color: rgba(10, 25, 60, 0.85) !important;
        border: 1px solid rgba(77, 163, 255, 0.35) !important;
        border-radius: 10px !important;
        color: #ffffff !important;
    }

    input,
    div[data-baseweb="select"] input,
    div[data-baseweb="select"] span {
        background-color: transparent !important;
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
    }

    input::placeholder {
        color: #7f9cc7 !important;
        -webkit-text-fill-color: #7f9cc7 !important;
    }

    /* Number input buttons */
    div[data-testid="stNumberInput"] button {
        background-color: rgba(13, 59, 140, 0.6) !important;
        color: #ffffff !important;
        border: none !important;
        box-shadow: none !important;
        transform: none !important;
    }

    /* Dropdown */
    div[data-baseweb="popover"],
    div[data-baseweb="popover"] ul,
    ul[role="listbox"] {
        background-color: #0a1f4d !important;
        color: #ffffff !important;
    }

    li[role="option"] {
        background-color: #0a1f4d !important;
        color: #ffffff !important;
    }

    li[role="option"]:hover,
    li[aria-selected="true"] {
        background-color: #0d3b8c !important;
    }

    /* Focus glow */
    div[data-baseweb="input"]:focus-within,
    div[data-baseweb="select"] > div:focus-within {
        border-color: #00d4ff !important;
        box-shadow: 0 0 12px rgba(0, 212, 255, 0.4);
    }

    /* Primary button */
    .stButton > button {
        background: linear-gradient(90deg, #0066ff, #00d4ff);
        color: white;
        font-weight: 600;
        font-size: 0.95rem;
        border: none;
        border-radius: 12px;
        padding: 0.7rem 1rem;
        box-shadow: 0 0 20px rgba(0, 150, 255, 0.45);
        transition: all 0.3s ease;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 0 30px rgba(0, 212, 255, 0.7);
        color: white;
    }

    /* Metric cards */
    div[data-testid="stMetric"] {
        background: linear-gradient(
            145deg,
            rgba(13, 59, 140, 0.35),
            rgba(0, 0, 0, 0.35)
        );
        border: 1px solid rgba(77, 163, 255, 0.3);
        border-radius: 14px;
        padding: 14px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4);
        animation: fadeUp 0.6s ease;
    }

    div[data-testid="stMetricLabel"] p {
        color: #8fb4e8 !important;
        font-size: 0.78rem !important;
    }

    div[data-testid="stMetricValue"] {
        color: #ffffff !important;
        font-size: 1.4rem !important;
        font-weight: 650 !important;
    }

    div[data-testid="stMetricValue"] > div {
        white-space: normal !important;
        overflow-wrap: anywhere;
        font-size: 1.4rem !important;
    }

    /* Progress bar */
    div[data-testid="stProgress"] > div > div > div > div {
        background: linear-gradient(90deg, #00d4ff, #0066ff);
    }

    hr {
        border-color: rgba(77, 163, 255, 0.2) !important;
    }

    @keyframes fadeUp {
        from {
            opacity: 0;
            transform: translateY(15px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    div[data-testid="stAlert"] {
        border-radius: 12px;
        backdrop-filter: blur(8px);
    }

    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="hero-title">📊 Customer Churn Intelligence</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-subtitle">Predict customer churn risk using subscription, '
    'viewing behaviour, and customer engagement information.</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# ACCOUNT INFORMATION
# --------------------------------------------------

with st.container(border=True):

    st.subheader("💳 1. Account Information")

    col1, col2 = st.columns(2)

    with col1:

        account_age_years = st.number_input(
            "Account Age (years)",
            min_value=1/12,
            max_value=119/12,
            value=None,
            step=1/12,
            format="%.2f",
            placeholder="e.g. 2.5",
            help="Enter subscription duration in years. Training data ranges from 1 to 119 months (approximately 0.08 to 9.92 years)."
        )

        monthly_charges = st.number_input(
            "Monthly Charges (currency/month)",
            min_value=4.99,
            max_value=19.99,
            value=None,
            step=0.01,
            format="%.2f",
            placeholder="e.g. 12.50",
            help="Monthly subscription amount. Training range: 4.99–19.99."
        )

    with col2:

        total_charges = st.number_input(
            "Total Charges (currency)",
            min_value=4.99,
            max_value=2378.73,
            value=None,
            step=0.01,
            format="%.2f",
            placeholder="e.g. 360.00",
            help="Total amount paid throughout the subscription. Training maximum: approximately 2378.72."
        )


# --------------------------------------------------
# VIEWING BEHAVIOUR
# --------------------------------------------------

with st.container(border=True):

    st.subheader("🎬 2. Viewing Behaviour")

    col1, col2 = st.columns(2)

    with col1:

        viewing_hours = st.number_input(
            "Viewing Hours per Week (hours/week)",
            min_value=1.0,
            max_value=40.0,
            value=None,
            step=0.5,
            placeholder="e.g. 15",
            help="Average weekly viewing time. Training range: 1–40 hours."
        )

        average_duration = st.number_input(
            "Average Viewing Duration (minutes)",
            min_value=5.0,
            max_value=180.0,
            value=None,
            step=1.0,
            placeholder="e.g. 90",
            help="Average viewing session duration. Training range: 5–180 minutes."
        )

    with col2:

        downloads = st.number_input(
            "Content Downloads per Month",
            min_value=0,
            max_value=49,
            value=None,
            step=1,
            placeholder="e.g. 20",
            help="Number of monthly content downloads. Training maximum: 49."
        )

        watchlist_size = st.number_input(
            "Watchlist Size (number of titles)",
            min_value=0,
            max_value=24,
            value=None,
            step=1,
            placeholder="e.g. 10",
            help="Number of titles saved in the customer's watchlist. Training maximum: 24."
        )


# --------------------------------------------------
# SUBSCRIPTION DETAILS
# --------------------------------------------------

with st.container(border=True):

    st.subheader("📦 3. Subscription Details")

    col1, col2 = st.columns(2)

    with col1:

        subscription_type = st.selectbox(
            "Subscription Type",
            ["Basic", "Standard", "Premium"],
            index=None,
            placeholder="Select subscription type"
        )

        payment_method = st.selectbox(
            "Payment Method",
            [
                "Mailed check",
                "Credit card",
                "Electronic check",
                "Bank transfer"
            ],
            index=None,
            placeholder="Select payment method"
        )

    with col2:

        paperless_billing = st.selectbox(
            "Paperless Billing",
            ["No", "Yes"],
            index=None,
            placeholder="Select an option"
        )

        multi_device = st.selectbox(
            "Multi-Device Access",
            ["No", "Yes"],
            index=None,
            placeholder="Select an option"
        )


# --------------------------------------------------
# CUSTOMER SUPPORT
# --------------------------------------------------

with st.container(border=True):

    st.subheader("🎧 4. Customer Support")

    col1, col2 = st.columns(2)

    with col1:

        support_tickets = st.number_input(
            "Support Tickets per Month",
            min_value=0,
            max_value=9,
            value=None,
            step=1,
            placeholder="e.g. 2",
            help="Number of monthly support tickets. Training maximum: 9."
        )

    with col2:

        gender = st.selectbox(
            "Gender",
            ["Male", "Female"],
            index=None,
            placeholder="Select gender"
        )


# --------------------------------------------------
# CONTENT PREFERENCES
# --------------------------------------------------

with st.container(border=True):

    st.subheader("🍿 5. Content Preferences")

    col1, col2 = st.columns(2)

    with col1:

        content_type = st.selectbox(
            "Content Type",
            ["Both", "Movies", "TV Shows"],
            index=None,
            placeholder="Select content type"
        )

        device_registered = st.selectbox(
            "Registered Device",
            ["Mobile", "Tablet", "Computer", "TV"],
            index=None,
            placeholder="Select registered device"
        )

        genre_preference = st.selectbox(
            "Genre Preference",
            ["Sci-Fi", "Action", "Fantasy", "Drama", "Comedy"],
            index=None,
            placeholder="Select preferred genre"
        )

    with col2:

        user_rating = st.number_input(
            "User Rating (1–5)",
            min_value=1.0,
            max_value=5.0,
            value=None,
            step=0.5,
            placeholder="e.g. 4.0",
            help="Customer's average content rating. Training range: 1–5."
        )

        parental_control = st.selectbox(
            "Parental Control",
            ["No", "Yes"],
            index=None,
            placeholder="Select an option"
        )

        subtitles_enabled = st.selectbox(
            "Subtitles Enabled",
            ["No", "Yes"],
            index=None,
            placeholder="Select an option"
        )


st.write("")


# --------------------------------------------------
# PREDICTION
# --------------------------------------------------

if st.button(
    "🚀 Predict Customer Churn",
    type="primary",
    use_container_width=True
):

    required_fields = {

        "Account Age": account_age_years,
        "Monthly Charges": monthly_charges,
        "Total Charges": total_charges,
        "Viewing Hours": viewing_hours,
        "Average Viewing Duration": average_duration,
        "Content Downloads": downloads,
        "Watchlist Size": watchlist_size,
        "Subscription Type": subscription_type,
        "Payment Method": payment_method,
        "Paperless Billing": paperless_billing,
        "Multi-Device Access": multi_device,
        "Support Tickets": support_tickets,
        "Gender": gender,
        "Content Type": content_type,
        "Registered Device": device_registered,
        "Genre Preference": genre_preference,
        "User Rating": user_rating,
        "Parental Control": parental_control,
        "Subtitles Enabled": subtitles_enabled

    }

    missing_fields = [
        field for field, value in required_fields.items()
        if value is None
    ]

    if missing_fields:

        st.warning(
            "Please complete all fields before generating a prediction."
        )

        st.write("Missing fields:")
        st.write(", ".join(missing_fields))

    else:

        input_data = {

            "AccountAgeYears": account_age_years,
            "MonthlyCharges": monthly_charges,
            "TotalCharges": total_charges,
            "SubscriptionType": subscription_type,
            "PaymentMethod": payment_method,
            "PaperlessBilling": paperless_billing,
            "ContentType": content_type,
            "MultiDeviceAccess": multi_device,
            "DeviceRegistered": device_registered,
            "ViewingHoursPerWeek": viewing_hours,
            "AverageViewingDuration": average_duration,
            "ContentDownloadsPerMonth": downloads,
            "GenrePreference": genre_preference,
            "UserRating": user_rating,
            "SupportTicketsPerMonth": support_tickets,
            "Gender": gender,
            "WatchlistSize": watchlist_size,
            "ParentalControl": parental_control,
            "SubtitlesEnabled": subtitles_enabled

        }

        try:

            with st.spinner("Analyzing customer information..."):

                # Send input to FastAPI
                response = requests.post(
                    API_URL,
                    json=input_data,
                    timeout=60
                )

                # Raise an exception for HTTP errors
                response.raise_for_status()

                # Extract prediction from API response
                result = response.json()["response"]

            st.success("Prediction generated successfully!")

            # ==========================================
            # CUSTOMER CHURN PREDICTION
            # ==========================================

            with st.container(border=True):

                st.subheader("🎯 Customer Churn Prediction")

                col1, col2, col3 = st.columns(3)

                with col1:

                    st.metric(
                        "Churn Probability",
                        f"{result['churn_probability']:.2f}%"
                    )

                with col2:

                    st.metric(
                        "Prediction",
                        result["churn_status"]
                    )

                with col3:

                    st.metric(
                        "Risk Level",
                        result["risk_level"]
                    )

                probability = result["churn_probability"] / 100

                st.write("Churn Risk Probability")

                st.progress(
                    min(max(probability, 0.0), 1.0)
                )

            # ==========================================
            # REVENUE ANALYSIS
            # ==========================================

            with st.container(border=True):

                st.subheader("💰 Revenue Analysis")

                col1, col2 = st.columns(2)

                with col1:

                    st.metric(
                        "Monthly Charges",
                        f"{result['monthly_charges']:.2f}"
                    )

                with col2:

                    st.metric(
                        "Annual Revenue",
                        f"{result['annual_revenue']:.2f}"
                    )

        except requests.exceptions.HTTPError:

            try:
                error_details = response.json().get(
                    "detail",
                    response.text
                )
            except ValueError:
                error_details = response.text

            st.error(
                f"API Error ({response.status_code}): {error_details}"
            )

        except requests.exceptions.ConnectionError:

            st.error(
                "Could not connect to the prediction API. "
                "Please ensure the FastAPI backend is running."
            )

        except requests.exceptions.Timeout:

            st.error(
                "The prediction request timed out. Please try again."
            )

        except requests.exceptions.RequestException as e:

            st.error(f"Request failed: {str(e)}")

        except (KeyError, ValueError):

            st.error(
                "Received an unexpected response from the prediction API."
            )

        except Exception as e:

            st.error(f"Something went wrong: {str(e)}")