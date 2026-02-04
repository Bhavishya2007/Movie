import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
import pickle
import os

# Load the dataset
df = pd.read_csv('Task_Dataset_Movie_Interests_DecisionTree.csv')

# Prepare features and target
X = df[['Age', 'Gender']]
y = df['Interest']

# Train the Decision Tree model
model = DecisionTreeClassifier(random_state=42, max_depth=5)
model.fit(X, y)

# Create a LabelEncoder for Interest
le = LabelEncoder()
le.fit(y)

# Save model and encoder as pickle files
with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

with open('encoder.pkl', 'wb') as f:
    pickle.dump(le, f)

print("Model and encoder saved successfully!")
print(f"Unique movie interests: {le.classes_}")
print(f"Model accuracy on training data: {model.score(X, y):.2f}")
