
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Load dataset
data = pd.read_csv("knob_data.csv")

X = data[["adc_value"]]
y = data["label"]

# Train model
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X, y)

# Class names
labels = {
    0: "LOW",
    1: "MID",
    2: "HIGH"
}

print("KNOB POSITION CLASSIFIER")
print("------------------------")

while True:
    value = input("\nEnter ADC value (or q to quit): ")

    if value.lower() == "q":
        break

    try:
        adc = int(value)

        if adc < 0 or adc > 4095:
            print("Enter a value between 0 and 4095.")
            continue

        prediction = model.predict(
    pd.DataFrame({"adc_value": [adc]})
)[0]

        print("Predicted Position:", labels[prediction])

    except ValueError:
        print("Please enter a valid number.")
