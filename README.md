# Customer Segmentation Project

## 1. Project objective
The objective is to divide customers into groups with similar demographic and purchasing behaviour. These groups can help a business understand different customer types and plan suitable marketing strategies.

## 2. Tools used
- Python
- Pandas and NumPy – data handling
- Scikit-learn – StandardScaler and K-Means clustering
- Streamlit and Plotly – interactive dashboard and charts

## 3. Dataset
`customer_data.csv` contains 240 generated demonstration customer records. It includes:
- Gender and age
- Annual income (in thousands of USD)
- Spending score (1–100)
- Monthly purchase frequency
- Average order value (USD)
- Monthly website visits
- Loyalty membership

**Important:** This is synthetic practice data, not a real customer database. Mention this clearly in your submission. If your lecturer supplied a dataset, replace this CSV and update the feature names in the code.

## 4. How to run (Windows)
1. Extract the ZIP file.
2. Install Python 3.10 or later.
3. Open the extracted project folder.
4. Click the folder address bar, type `cmd`, and press Enter.
5. Create a virtual environment:
   `python -m venv venv`
6. Activate it:
   `venv\\Scripts\\activate`
7. Install packages:
   `pip install -r requirements.txt`
8. Start the dashboard:
   `streamlit run app.py`
9. A browser tab should open automatically. If it does not, copy the local URL shown in Command Prompt (usually `http://localhost:8501`).

To run only the analysis script:
`python clustering_analysis.py`

## 5. Methodology
1. Load the customer CSV file.
2. Select numeric demographic and behaviour features.
3. Standardize features with StandardScaler because the columns use different scales.
4. Apply K-Means clustering. The default number of clusters is K=4.
5. Calculate the silhouette score as a simple clustering-quality check.
6. Compare the average feature values and group sizes.
7. Visualize the groups in the Streamlit dashboard.

## 6. How to interpret the output
- Income vs Spending Score: shows how customer groups are distributed.
- Customers in each group: shows the size of each cluster.
- Segment profiles: shows the average values for each group.
- Explore customers: displays individual records in the selected group.
- Silhouette score: closer to 1 generally indicates better-separated clusters; values near 0 indicate overlapping groups. It is not a percentage or an accuracy score.

Cluster numbers (0, 1, 2, 3) are labels only. A higher cluster number does not mean a better customer.

## 7. Suggested conclusion
The project demonstrates how K-Means can group customers using demographic and purchasing behaviour features. The dashboard makes it easier to compare group sizes and average customer characteristics. A business could use these patterns to design different communication or product strategies for different customer groups. Since the supplied data is synthetic, the results are for demonstration only and should not be treated as evidence about actual customers.

## 8. Viva preparation
**Q: What is customer segmentation?**  
A: It is the process of dividing customers into groups with similar characteristics or behaviour.

**Q: Which algorithm is used?**  
A: K-Means clustering, an unsupervised machine-learning algorithm.

**Q: Why is StandardScaler used?**  
A: Features have different units and ranges. Scaling prevents large-number features from dominating distance calculations.

**Q: Why is K-Means called unsupervised learning?**  
A: It finds groups from input features without using pre-existing target labels.

**Q: What does K mean?**  
A: K is the number of clusters requested from the algorithm.

**Q: What is a silhouette score?**  
A: It measures how close each point is to its own cluster compared with other clusters. A larger value generally indicates clearer separation.

**Q: Is the dataset real?**  
A: No. The included dataset is generated sample data for demonstrating the workflow.

## 9. Project files
- `app.py` – interactive dashboard with sky-blue background
- `clustering_analysis.py` – standalone clustering script
- `customer_data.csv` – sample dataset
- `requirements.txt` – required Python packages
- `REPORT_TEMPLATE.md` – report structure to complete with your own screenshots/results
