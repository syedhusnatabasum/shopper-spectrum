
import streamlit as st
import joblib
import numpy as np

# Page configuration
st.set_page_config(
    page_title="Shopper Spectrum",
    page_icon="🛍️",
    layout="wide"
)

# Load saved models
recommendations = joblib.load("recommendations.pkl")
kmeans = joblib.load("kmeans_model.pkl")
scaler = joblib.load("scaler.pkl")
segment_mapping = joblib.load("segment_mapping.pkl")

# Application title
st.title("🛍️ Shopper Spectrum")
st.subheader("Customer Segmentation and Product Recommendations")
st.write("Understand your customers and discover similar products!")

st.divider()

# Two application sections
tab1, tab2 = st.tabs([
    "👥 Customer Segmentation",
    "🛒 Product Recommendations"
])

# CUSTOMER SEGMENTATION
with tab1:
    st.header("Customer Segmentation")
    st.write("Enter the customer's RFM values.")

    col1, col2, col3 = st.columns(3)

    with col1:
        recency = st.number_input(
            "Recency (Days)", min_value=0, value=30
        )

    with col2:
        frequency = st.number_input(
            "Frequency (Purchases)", min_value=1, value=5
        )

    with col3:
        monetary = st.number_input(
            "Monetary (Total Spending)", min_value=0.0, value=1000.0
        )

    if st.button("Predict Customer Segment"):
        if monetary <= 0:
            st.error("Monetary value must be greater than zero.")
        else:
            input_data = np.array([[
                recency, frequency, monetary
            ]])

            input_log = np.log1p(input_data)
            input_scaled = scaler.transform(input_log)

            cluster = kmeans.predict(input_scaled)[0]
            segment = segment_mapping[cluster]

            st.success(f"Customer Segment: {segment}")

# PRODUCT RECOMMENDATIONS
with tab2:
    st.header("Product Recommendations")
    st.write("Select a product to discover five similar products.")

    product_list = sorted(recommendations.keys())

    selected_product = st.selectbox(
        "Choose a Product",
        product_list
    )

    if st.button("Recommend Products"):
        suggested_products = recommendations[selected_product]

        st.success("Top 5 Recommended Products")

        for i, product in enumerate(suggested_products, 1):
            st.write(f"**{i}.** {product}")

st.divider()
st.caption("Shopper Spectrum | E-Commerce Analytics Project")
