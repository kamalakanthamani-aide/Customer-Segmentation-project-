import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

st.set_page_config(page_title="Customer Segmentation", page_icon="🛍️", layout="wide")
st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #dff4ff 0%, #b9e5ff 100%); }
[data-testid="stHeader"] { background: rgba(0,0,0,0); }
.block-container { padding-top: 2rem; }
h1, h2, h3, p, label { color: #12385a; }
div[data-testid="stMetric"] { background: rgba(255,255,255,.72); padding: 14px; border-radius: 12px; }
.stButton>button { background:#1677d2; color:white; border-radius:9px; border:0; }
</style>
""", unsafe_allow_html=True)

st.title("🛍️ Customer Segmentation Dashboard")
st.write("Group customers using demographic and purchasing behaviour data, then explore each segment.")

@st.cache_data
def load_data():
    return pd.read_csv("customer_data.csv")

try:
    data = load_data()
except FileNotFoundError:
    st.error("customer_data.csv not found. Keep it in the same folder as app.py.")
    st.stop()

features = ["Age", "AnnualIncome_kUSD", "SpendingScore", "PurchaseFrequency_Month",
            "AverageOrderValue_USD", "WebsiteVisits_Month"]
st.sidebar.header("Model settings")
k = st.sidebar.slider("Number of customer groups (K)", 2, 8, 4)
st.sidebar.caption("The model uses K-Means clustering and standardized numeric features.")

X = data[features].copy()
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
model = KMeans(n_clusters=k, random_state=42, n_init=10)
data["Cluster"] = model.fit_predict(X_scaled).astype(str)
sil = silhouette_score(X_scaled, model.labels_)

c1,c2,c3 = st.columns(3)
c1.metric("Customers", f"{len(data):,}")
c2.metric("Customer groups", k)
c3.metric("Silhouette score", f"{sil:.3f}")

st.subheader("Customer overview")
left,right = st.columns(2)
with left:
    fig = px.scatter(data, x="AnnualIncome_kUSD", y="SpendingScore", color="Cluster",
                     hover_data=["CustomerID","Age","PurchaseFrequency_Month"],
                     title="Income vs spending score")
    st.plotly_chart(fig, use_container_width=True)
with right:
    counts = data["Cluster"].value_counts().sort_index().rename_axis("Cluster").reset_index(name="Customers")
    fig2 = px.bar(counts, x="Cluster", y="Customers", color="Cluster", title="Customers in each group")
    st.plotly_chart(fig2, use_container_width=True)

st.subheader("Segment profiles")
profile = data.groupby("Cluster")[features].mean().round(1)
st.dataframe(profile, use_container_width=True)

st.subheader("Explore customers")
chosen = st.selectbox("Choose a customer group", sorted(data["Cluster"].unique()))
st.dataframe(data[data["Cluster"] == chosen].drop(columns=["Cluster"]), use_container_width=True)

st.subheader("Dataset")
st.caption("This project includes a generated demonstration dataset. Replace it with an approved real dataset before making real business decisions.")
st.dataframe(data.head(15), use_container_width=True)

st.download_button("Download segmented customer data", data.to_csv(index=False).encode("utf-8"),
                   file_name="segmented_customers.csv", mime="text/csv")
