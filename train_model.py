import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

# Create synthetic dataset with realistic values
np.random.seed(42)
num_samples = 2000

# Soil parameters
data = {
    'N': np.random.randint(0, 150, num_samples),
    'P': np.random.randint(5, 145, num_samples),
    'K': np.random.randint(5, 210, num_samples),
    'ph': np.round(np.random.uniform(5.0, 9.0, num_samples), 1),
    'rainfall': np.random.randint(500, 3000, num_samples),
    'temperature': np.round(np.random.uniform(8.0, 45.0, num_samples), 1),
    'humidity': np.random.randint(20, 100, num_samples),
}

# Create realistic crop recommendations based on conditions
def determine_crop(row):
    if (row['temperature'] > 25 and row['rainfall'] > 1500 and row['humidity'] > 70):
        return 'Rice'
    elif (row['temperature'] > 20 and row['temperature'] < 30 and row['rainfall'] > 800 and row['humidity'] > 60):
        return 'Maize'
    elif (row['temperature'] > 15 and row['temperature'] < 25 and row['rainfall'] > 600):
        return 'Wheat'
    elif (row['temperature'] > 20 and row['temperature'] < 35 and row['rainfall'] > 500 and row['ph'] > 6):
        return 'Soybean'
    elif (row['temperature'] > 25 and row['humidity'] > 60 and row['rainfall'] > 1000):
        return 'Cotton'
    elif (row['temperature'] > 10 and row['temperature'] < 25 and row['rainfall'] > 500):
        return 'Barley'
    elif (row['temperature'] > 20 and row['ph'] > 6 and row['ph'] < 7.5):
        return 'Sugarcane'
    elif (row['temperature'] > 15 and row['temperature'] < 25 and row['rainfall'] > 700):
        return 'Potato'
    elif (row['temperature'] > 25 and row['humidity'] > 70):
        return 'Coconut'
    elif (row['temperature'] > 20 and row['temperature'] < 30 and row['ph'] > 6.5):
        return 'Coffee'
    elif (row['temperature'] > 15 and row['temperature'] < 25):
        return 'Tea'
    elif (row['temperature'] > 25 and row['rainfall'] < 500):
        return 'Millet'
    elif (row['temperature'] > 10 and row['temperature'] < 20):
        return 'Apple'
    elif (row['temperature'] > 20 and row['temperature'] < 30 and row['ph'] > 6 and row['ph'] < 7):
        return 'Orange'
    elif (row['temperature'] > 15 and row['temperature'] < 25 and row['humidity'] > 60):
        return 'Tomato'
    elif (row['temperature'] > 20 and row['ph'] > 6.5 and row['ph'] < 7.5):
        return 'Banana'
    elif (row['temperature'] > 25 and row['humidity'] > 75):
        return 'Pineapple'
    elif (row['temperature'] > 15 and row['temperature'] < 25 and row['rainfall'] > 800):
        return 'Peas'
    else:
        return 'Groundnut'

df = pd.DataFrame(data)
df['crop'] = df.apply(determine_crop, axis=1)

# Split data
X = df.drop('crop', axis=1)
y = df['crop']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
print(f"Model Accuracy: {accuracy_score(y_test, y_pred)}")

# Save model
joblib.dump(model, 'model.pkl')