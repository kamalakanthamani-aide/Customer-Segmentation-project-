"""Run this file to perform K-Means clustering and save the results."""
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

df = pd.read_csv("customer_data.csv")
features = [
    "Age", "AnnualIncome_kUSD", "SpendingScore",
    "PurchaseFrequency_Month", "AverageOrderValue_USD", "WebsiteVisits_Month"
]
X = df[features]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

k = 4
model = KMeans(n_clusters=k, random_state=42, n_init=10)
df["Cluster"] = model.fit_predict(X_scaled)

print("Silhouette score:", round(silhouette_score(X_scaled, df["Cluster"]), 3))
print("\nCluster sizes:")
print(df["Cluster"].value_counts().sort_index())
print("\nAverage profile by cluster:")
print(df.groupby("Cluster")[features].mean().round(2))

df.to_csv("segmented_customers.csv", index=False)
print("\nSaved: segmented_customers.csv")
