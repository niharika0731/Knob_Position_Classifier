
import pandas as pd
import os

project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

file_path = os.path.join(
    project_folder, "dataset", "simulated_knob_data.csv"
)

df = pd.read_csv(file_path)

print("===== DATASET VALIDATION =====")

print("\nTotal number of rows:", len(df))

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())

invalid_adc = df[
    (df["adc_value"] < 0) |
    (df["adc_value"] > 4095)
]
print("\nInvalid ADC readings:", len(invalid_adc))

valid_labels = ["LOW", "MID", "HIGH"]
invalid_labels = df[~df["label"].isin(valid_labels)]

print("Invalid labels:", len(invalid_labels))

print("\nClass distribution:")
print(df["label"].value_counts())

print("\n===== VALIDATION COMPLETED =====")
