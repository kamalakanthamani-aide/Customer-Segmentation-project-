# Customer Segmentation Project Report

## 1. Title
Customer Segmentation Based on Demographic and Purchasing Behaviour

## 2. Abstract
This project demonstrates customer segmentation using the K-Means clustering algorithm. Demographic and purchasing behaviour features are standardized and used to group customers. An interactive Streamlit dashboard presents cluster sizes, customer distributions and average segment profiles. The included dataset is generated demonstration data; therefore, the findings illustrate the method rather than describing a real business population.

## 3. Problem statement
Businesses serve customers with different demographic characteristics and purchasing patterns. Treating every customer in the same way may not address these differences. This project explores whether customers can be grouped according to selected demographic and behaviour features.

## 4. Objectives
1. Prepare customer demographic and purchasing behaviour data.
2. Apply K-Means clustering to identify customer groups.
3. Compare the characteristics and sizes of the groups.
4. Present the results through visualizations and an interactive dashboard.

## 5. Software and libraries
Python, Pandas, NumPy, Scikit-learn, Streamlit and Plotly.

## 6. Dataset description
The project contains 240 generated sample records. Features include age, annual income, spending score, monthly purchase frequency, average order value and monthly website visits. The data is synthetic and does not represent actual customers.

## 7. Methodology
Data is loaded from CSV. Numeric features are selected and standardized using StandardScaler. K-Means is fitted with K=4 and a fixed random state for reproducibility. Cluster sizes, average profiles and silhouette score are calculated. Results are displayed using a Streamlit dashboard.

## 8. Results
Run `python clustering_analysis.py` and insert the printed silhouette score and cluster sizes here. Open the dashboard and add screenshots of:
- Income vs Spending Score chart
- Customer count by cluster
- Segment profile table

Describe the actual patterns shown by your run. Do not invent results.

## 9. Conclusion
K-Means provides a practical way to explore customer groups from numeric demographic and behaviour data. Visual summaries make it easier to compare the groups. The sample dataset is synthetic, so real business conclusions require a suitable real-world dataset and further validation.

## 10. Limitations and future enhancement
- The supplied dataset is synthetic.
- K-Means requires the number of clusters to be selected.
- Results may change with different features, scaling or cluster counts.
- Future work can use a real anonymized retail dataset, compare different K values, and test other clustering algorithms.
