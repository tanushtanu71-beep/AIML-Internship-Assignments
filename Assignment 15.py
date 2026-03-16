import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt


data = pd.DataFrame({
    "Customer": ["Navya", "Tanush", "Manjula", "Renuka", "Kiran", "Sharan", "ShanthKumar", "Vidya"],
    "Annual_Income": [15, 16, 17, 18, 25, 28, 30, 35],
    "Spending_Score": [39, 81, 6, 77, 40, 76, 6, 94]
})

print("Dataset:")
print(data)


X = data[["Annual_Income", "Spending_Score"]]


kmeans = KMeans(n_clusters=2, random_state=0)
kmeans.fit(X)
data["Cluster"] = kmeans.labels_

print("\nDataset with Cluster Labels:")
print(data)


plt.scatter(data["Annual_Income"], data["Spending_Score"], c=data["Cluster"], cmap='rainbow')
plt.xlabel("Annual Income (k$)")
plt.ylabel("Spending Score (1-100)")
plt.title("Customer Segmentation using K-Means")
plt.show()


print("\nCustomer Groups Description:")
for cluster in sorted(data["Cluster"].unique()):
    group = data[data["Cluster"] == cluster]
    print(f"Cluster {cluster}:")
    print(f"  Number of customers: {len(group)}")
    print(f"  Avg Income: {group['Annual_Income'].mean():.2f} k$")
    print(f"  Avg Spending Score: {group['Spending_Score'].mean():.2f}\n")