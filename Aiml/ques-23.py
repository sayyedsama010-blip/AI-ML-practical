import matplotlib.pyplot as plt
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df["Species"] = pd.Categorical.from_codes(iris.target, iris.target_names)

counts = df["Species"].value_counts().sort_index()
counts.plot(kind="bar", color=["skyblue", "lightgreen", "salmon"])
plt.title("Bar Chart: Number of Records by Iris Species")
plt.xlabel("Species")
plt.ylabel("Number of Records")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

plt.figure()
plt.pie(counts, labels=counts.index, autopct="%1.1f%%", startangle=90,
        colors=["skyblue", "lightgreen", "salmon"])
plt.title("Pie Chart: Species Distribution")
plt.axis("equal")
plt.tight_layout()
plt.show()

df[iris.feature_names].hist(figsize=(12, 8), bins=15, edgecolor="black")
plt.suptitle("Histograms of Iris Feature Distributions", fontsize=14)
plt.tight_layout()
plt.show()

print("Interpretation:")
print("1. The bar chart shows that the dataset contains 50 records of each species.")
print("2. The pie chart confirms that all species are represented equally (33.3% each).")
print("3. Feature histograms show whether values are concentrated or spread out.")
print("   Petal measurements generally separate species better than sepal measurements,")
print("   so petal length and petal width are likely to be useful classification features.")
print("4. Skewed or strongly overlapping distributions may require scaling or additional preprocessing.")
print("   This balanced dataset is suitable for evaluating classification algorithms.")
