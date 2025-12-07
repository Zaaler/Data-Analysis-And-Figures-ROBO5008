#! /usr/bin/env python3
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from itertools import product
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix

penguin_data_cleaned = pd.read_csv("../penguins_cleaned.csv", delimiter=",")


# Simplify species names
species_map = {
    "Adelie Penguin (Pygoscelis Adeliae)": "Adelie",
    "Chinstrap Penguin (Pygoscelis Antarctica)": "Chinstrap",
    "Gentoo Penguin (Pygoscelis Papua)": "Gentoo"
}

penguin_data_cleaned["Species"] = penguin_data_cleaned["Species"].replace(species_map)

# Choose numerical features (no sex, to match "numerical measurements")
feature_cols = [
    'Body Mass (g)',
    'Culmen Length (mm)',
    'Culmen Depth (mm)',
    'Flipper Length (mm)'
]

# Seperate features and labels
X = penguin_data_cleaned[feature_cols].values
y = penguin_data_cleaned['Species'].values

# Generate train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=99,
    stratify=y  # keeps species proportions similar in train and test
)

# Create a pipeline with standardization and logistic regression
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('logreg', LogisticRegression(max_iter=500))
])

# Train the model
pipeline.fit(X_train, y_train)

# Evaluate Accuracy and Classification Report
y_pred = pipeline.predict(X_test)
print("Overall accuracy:", np.mean(y_pred == y_test))

# Plot the Confusion Matrix
cm = confusion_matrix(y_test, y_pred, labels=np.unique(y))
species_labels = np.unique(y)

fig, ax = plt.subplots(figsize=(6, 5))
im = ax.imshow(cm, cmap='cividis')

# Tick labels
ax.set_xticks(np.arange(len(species_labels)))
ax.set_yticks(np.arange(len(species_labels)))
ax.set_xticklabels(species_labels, rotation=45, ha='right')
ax.set_yticklabels(species_labels)

ax.set_xlabel("Predicted Species")
ax.set_ylabel("True Species")
ax.set_title("Confusion Matrix: Species Classification")

# Annotate counts on the matrix
for i, j in product(range(cm.shape[0]), range(cm.shape[1])):
    ax.text(j, i, cm[i, j],
            ha="center", va="center")

fig.tight_layout()
plt.show()

# Save the confusion matrix figure
fig.savefig("confusion_matrix_penguin_species.svg", format="svg")

print(classification_report(y_test, y_pred))

# Print the failed predictions
failed_indices = np.where(y_test != y_pred)[0]
if len(failed_indices) > 0:
    print("Failed Predictions:")
    for idx in failed_indices:
        true_species = y_test[idx]
        predicted_species = y_pred[idx]
        features = X_test[idx]
        print(f"True: {true_species}, Predicted: {predicted_species}, Features: {features}")
else:
    print("No failed predictions.") 

# Analyze feature importance (coefficients)
logreg = pipeline.named_steps['logreg']
scaler = pipeline.named_steps['scaler']
feature_names = feature_cols
coefficients = logreg.coef_
scales = scaler.scale_             # shape: (n_features,) = (4,)
scaled_coefficients = coefficients / scales

for i, species in enumerate(logreg.classes_):
    print(f"\nFeature importance for class '{species}':")
    for feature_name, coef in zip(feature_names, scaled_coefficients[i]):
        print(f"  {feature_name}: {coef:.4f}")

# Build a nice DataFrame: features as rows, classes as columns
coef_df = pd.DataFrame(
    scaled_coefficients.T,          # (n_features, n_classes)
    index=feature_cols,             # your list of feature names
    columns=logreg.classes_         # species names
)

print(coef_df)