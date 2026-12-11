# 🛍️ Shopper Spectrum
### Customer Segmentation and Product Recommendations in E-Commerce

## 📌 Project Overview
Shopper Spectrum is a machine learning-based e-commerce analytics project that helps businesses understand customer purchasing behaviour and recommend similar products.

The project uses **RFM Analysis and K-Means Clustering** for customer segmentation and **Item-Based Collaborative Filtering** for product recommendations.

## 🎯 Objectives
- Analyze customer purchasing behaviour.
- Segment customers based on Recency, Frequency, and Monetary value.
- Identify high-value, regular, occasional, and at-risk customers.
- Recommend similar products based on purchasing patterns.
- Provide an interactive web application using Streamlit.

## ✨ Features

### 1. Customer Segmentation
- Accepts Recency, Frequency, and Monetary values.
- Applies log transformation and feature scaling.
- Uses a trained K-Means model to predict the customer segment.

**Customer Segments:**
- High-Value
- At-Risk
- Occasional
- Regular

### 2. Product Recommendations
- Allows users to select an existing product.
- Uses item-based collaborative filtering.
- Displays the top 5 similar product recommendations.

## 🧠 Machine Learning Techniques
- RFM Analysis
- K-Means Clustering
- Elbow Method
- Silhouette Score
- Item-Based Collaborative Filtering
- Cosine Similarity

## 🛠️ Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib

## 📂 Project Structure

```text
shopper-spectrum/
│
├── app.py
├── requirements.txt
├── recommendations.pkl
├── kmeans_model.pkl
├── scaler.pkl
└── segment_mapping.pkl
```

## ⚙️ Installation and Execution

1. Clone the repository:

```bash
git clone https://github.com/syedhusnatabasum/shopper-spectrum.git
```

2. Navigate to the project folder:

```bash
cd shopper-spectrum
```

3. Install the required packages:

```bash
pip install -r requirements.txt
```

4. Run the Streamlit application:

```bash
streamlit run app.py
```

## 📊 Model Information
- Customer segmentation: K-Means with 4 clusters.
- Silhouette Score: Approximately 0.333.
- Product similarity: Cosine Similarity.
- Product recommendations: Top 5 similar products.

## 🚀 Application
The project provides an interactive Streamlit interface with two main modules:
1. Customer Segmentation
2. Product Recommendations

## 👩‍💻 Author
**Syed Husna Tabasum**

B.Tech – Computer Science and Engineering (AI)

## 📌 Conclusion
Shopper Spectrum combines customer segmentation and product recommendation techniques to help e-commerce businesses understand their customers, improve product discovery, and make data-driven decisions.
