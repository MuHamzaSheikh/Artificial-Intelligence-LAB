import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler

# ==========================================
# Task 1: Preprocess Data
# ==========================================
def load_and_preprocess(filepath):
    # Load Data
    try:
        df = pd.read_csv(filepath)
    except FileNotFoundError:
        # Creating a dummy dataset for demonstration if file not found
        data = {
            'gender': ['Male', 'Female', 'Female', 'Male', 'Female'],
            'age': [80.0, 54.0, 28.0, 36.0, 76.0],
            'hypertension': [0, 0, 0, 0, 1],
            'heart_disease': [1, 0, 0, 0, 1],
            'smoking_history': ['never', 'No Info', 'never', 'current', 'current'],
            'bmi': [25.19, 27.32, 27.32, 23.45, 20.14],
            'HbA1c_level': [6.6, 6.6, 5.7, 5.0, 4.8],
            'blood_glucose_level': [140, 80, 158, 155, 155],
            'diabetes': [0, 0, 0, 0, 0]
        }
        df = pd.DataFrame(data)
        print("Warning: CSV not found. Using dummy data for demonstration.")

    # 1. Convert Categorical Features
    # Gender: Female=0, Male=1 (Handle 'Other' if present by assigning 0 or mode)
    df['gender'] = df['gender'].apply(lambda x: 1 if x == 'Male' else 0)

    # Smoking History: Manual mapping as requested
    # never=0, former=1, current=2, others mapped arbitrarily for this lab
    smoking_map = {'never': 0, 'No Info': -1, 'former': 1, 'current': 2, 'ever': 1, 'not current': 0}
    df['smoking_history'] = df['smoking_history'].map(smoking_map).fillna(0)

    # Separate Target
    y = df['diabetes'].values
    X_raw = df.drop('diabetes', axis=1)
    
    # 2. Normalize Numerical Features to [0, 1]
    scaler = MinMaxScaler()
    X_normalized = scaler.fit_transform(X_raw)
    
    return X_normalized, y, X_raw.columns

# Load data (Replace 'diabetes_prediction_dataset.csv' with your actual file path)
X, y, feature_names = load_and_preprocess('diabetes_prediction_dataset.csv')

print(f"Features in dataset: {list(feature_names)}")
print(f"Shape of X: {X.shape}")

# ==========================================
# Task 2: Core Tasks (Forward Pass)
# ==========================================

def sigmoid(z):
    return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))

def predict(X, weights, bias):
    # z = w.x + b
    z = np.dot(X, weights) + bias
    return sigmoid(z)

def get_accuracy(y_true, y_pred_probs, threshold=0.5):
    # Round outputs to 0/1
    y_pred_classes = [1 if p >= threshold else 0 for p in y_pred_probs]
    # Calculate accuracy
    acc = np.mean(np.array(y_pred_classes) == y_true)
    return acc

# Initial Random Weights (Small random values)
np.random.seed(42) # For reproducibility
initial_weights = np.random.randn(X.shape[1]) * 0.1
initial_bias = 0.05

# ==========================================
# Task 3: Weight Tuning Experiment
# ==========================================

results = {}

# Experiment A: Baseline (Random Weights)
probs_base = predict(X, initial_weights, initial_bias)
acc_base = get_accuracy(y, probs_base)
results['Baseline'] = acc_base
print(f"Baseline Accuracy: {acc_base*100:.2f}%")

# Experiment B: Increase HbA1c_level weight
# We need to find the index of HbA1c_level
hba1c_idx = list(feature_names).index('HbA1c_level')
weights_hba1c = initial_weights.copy()
weights_hba1c[hba1c_idx] = 2.0 # Significantly increase weight (high importance)

probs_hba1c = predict(X, weights_hba1c, initial_bias)
acc_hba1c = get_accuracy(y, probs_hba1c)
results['High HbA1c Weight'] = acc_hba1c
print(f"High HbA1c Weight Accuracy: {acc_hba1c*100:.2f}%")

# Experiment C: Set Gender weight to 0
gender_idx = list(feature_names).index('gender')
weights_no_gender = initial_weights.copy()
weights_no_gender[gender_idx] = 0.0 # Zero importance

probs_no_gen = predict(X, weights_no_gender, initial_bias)
acc_no_gen = get_accuracy(y, probs_no_gen)
results['Gender Weight 0'] = acc_no_gen
print(f"No Gender Weight Accuracy: {acc_no_gen*100:.2f}%")

# ==========================================
# Task 4: Error Analysis & Visualization
# ==========================================

# 1. Bias Experiment (Question 2)
probs_bias_neg = predict(X, initial_weights, bias=-1.0)
acc_bias_neg = get_accuracy(y, probs_bias_neg)

probs_bias_pos = predict(X, initial_weights, bias=1.0)
acc_bias_pos = get_accuracy(y, probs_bias_pos)

print(f"\nBias -1 Accuracy: {acc_bias_neg*100:.2f}%")
print(f"Bias +1 Accuracy: {acc_bias_pos*100:.2f}%")

# 2. Bar Plot (Question 3)
plt.figure(figsize=(10, 6))
experiments = list(results.keys())
accuracies = list(results.values())

plt.bar(experiments, accuracies, color=['blue', 'green', 'orange'])
plt.ylim(0, 1.0)
plt.ylabel('Accuracy')
plt.title('Accuracy vs Weight Tuning Experiments')
for i, v in enumerate(accuracies):
    plt.text(i, v + 0.02, f"{v*100:.1f}%", ha='center')

plt.show()