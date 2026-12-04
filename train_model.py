
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import accuracy_score, classification_report

# Step 1: Load the dataset
data = pd.read_csv("knob_data.csv")

print("Dataset loaded successfully!")
print(data.head())

# Step 2: Separate input and output
X = data[["adc_value"]]
y = data["label"]

# Step 3: Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Step 4: Create Decision Tree model
model = DecisionTreeClassifier(
    max_depth=3,
    random_state=42
)

# Step 5: Train the model
model.fit(X_train, y_train)

print("\nModel training completed!")

# Step 6: Make predictions
predictions = model.predict(X_test)

# Step 7: Calculate accuracy
accuracy = accuracy_score(y_test, predictions)

print("\nModel Accuracy:", accuracy * 100, "%")

# Step 8: Display classification report
print("\nClassification Report:")
print(classification_report(y_test, predictions))

# Step 9: Display learned decision tree rules
print("\nDecision Tree Rules:")
print(export_text(model, feature_names=["adc_value"]))
