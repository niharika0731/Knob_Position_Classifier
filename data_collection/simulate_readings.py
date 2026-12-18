
import pandas as pd
import random
import os

# Make results reproducible
random.seed(42)

data = []

# Generate 200 LOW readings
for i in range(200):
    adc = random.randint(0, 1365)
    data.append([adc, "LOW"])

# Generate 200 MID readings
for i in range(200):
    adc = random.randint(1366, 2730)
    data.append([adc, "MID"])

# Generate 200 HIGH readings
for i in range(200):
    adc = random.randint(2731, 4095)
    data.append([adc, "HIGH"])

# Shuffle the readings
random.shuffle(data)

# Convert to DataFrame
df = pd.DataFrame(data, columns=["adc_value", "label"])

# Find the main project directory
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Save the CSV file
output_path = os.path.join(
    project_folder, "dataset", "simulated_knob_data.csv"
)

df.to_csv(output_path, index=False)

print("Simulated dataset created successfully!")
print("\nFirst five readings:")
print(df.head())

print("\nClass distribution:")
print(df["label"].value_counts())

print("\nDataset saved at:")
print(output_path)
