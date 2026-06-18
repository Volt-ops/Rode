import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report, accuracy_score
import json

def train_model(filepath):
    print("🤖 Training ML model...")

    # Load data
    df = pd.read_csv(filepath)

    # Encode protocol column (TCP/UDP/ICMP → numbers)
    le = LabelEncoder()
    df['protocol_encoded'] = le.fit_transform(df['protocol'])

    # Features & labels
    X = df[['bytes_sent', 'bytes_received', 'duration', 'protocol_encoded']]
    y = (df['label'] == 'threat').astype(int)

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Train Random Forest model
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # Evaluate
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)

    print(f"✅ Model trained successfully!")
    print(f"🎯 Accuracy: {accuracy * 100:.2f}%")
    print("\n📊 Classification Report:")
    print(classification_report(y_test, y_pred,
      labels=[0, 1],
      target_names=['Normal', 'Threat'],
      zero_division=0))

    return model, le

def predict(model, le, filepath):
    print("\n🔍 Running ML predictions...")

    df = pd.read_csv(filepath)
    df['protocol_encoded'] = le.transform(df['protocol'])

    X = df[['bytes_sent', 'bytes_received', 'duration', 'protocol_encoded']]
    predictions = model.predict(X)
    df['ml_prediction'] = ['threat' if p == 1 else 'normal' for p in predictions]

    threats = df[df['ml_prediction'] == 'threat']
    print(f"⚠️  ML detected {len(threats)} threats!")

    return df, threats