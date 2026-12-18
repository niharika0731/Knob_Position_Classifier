
import pandas as pd
import matplotlib.pyplot as plt
import os

# Find project directory
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# File locations
data_path = os.path.join(
    project_folder, "dataset", "simulated_knob_data.csv"
)

results_folder = os.path.join(project_folder, "results")
os.makedirs(results_folder, exist_ok=True)

# Load dataset
df = pd.read_csv(data_path)

# Display dataset information
print("===== DATASET ANALYSIS =====")

print("\nDataset information:")
print(df.describe())

print("\nClass distribution:")
print(df["label"].value_counts())

print("\nADC statistics for each class:")
print(df.groupby("label")["adc_value"].agg(
    ["min", "max", "mean"]
))

# Graph 1: Class distribution
plt.figure(figsize=(7, 5))

df["label"].value_counts().reindex(
    ["LOW", "MID", "HIGH"]
).plot(kind="bar")

plt.title("Number of Readings in Each Knob Position")
plt.xlabel("Knob Position")
plt.ylabel("Number of Readings")
plt.tight_layout()

plt.savefig(
    os.path.join(results_folder, "class_distribution.png")
)

plt.show()

# Graph 2: ADC distribution
plt.figure(figsize=(7, 5))

plt.hist(df["adc_value"], bins=20)

plt.title("ADC Reading Distribution")
plt.xlabel("ADC Value")
plt.ylabel("Frequency")
plt.tight_layout()

plt.savefig(
    os.path.join(results_folder, "adc_distribution.png")
)

plt.show()

print("\nGraphs saved successfully in results folder.")
print("\n===== ANALYSIS COMPLETED =====")