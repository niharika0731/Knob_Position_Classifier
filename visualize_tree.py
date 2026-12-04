
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.tree import DecisionTreeClassifier
from sklearn.tree import plot_tree

# Load dataset
data = pd.read_csv("knob_data.csv")

X = data[["adc_value"]]
y = data["label"]

# Train model using the complete sample dataset
model = DecisionTreeClassifier(
    max_depth=3,
    random_state=42
)

model.fit(X, y)

# Visualize decision tree
plt.figure(figsize=(12, 7))

plot_tree(
    model,
    feature_names=["adc_value"],
    class_names=["LOW", "MID", "HIGH"],
    filled=True,
    rounded=True
)

plt.title("Knob Position Decision Tree")

plt.savefig("decision_tree.png")

plt.show()
