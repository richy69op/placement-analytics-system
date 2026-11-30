import os
import pandas as pd
import numpy as np
import mysql.connector
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def load_data_from_mysql():
    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "placement_db")
    )
    query = "SELECT * FROM student_records;"
    df = pd.read_sql(query, conn)
    conn.close()
    return df


def preprocess_data(df: pd.DataFrame):
    df = df.drop_duplicates()

    if "college_id" in df.columns:
        df = df.drop(columns=["college_id"])

    numeric_cols = [
        "iq", "prev_sem_result", "cgpa", "academic_performance",
        "extra_curricular_score", "communication_skills", "projects_completed"
    ]
    for col in numeric_cols:
        if col in df.columns:
            df[col] = df[col].fillna(df[col].median())

    if "internship_experience" in df.columns:
        df["internship_experience"] = df["internship_experience"].fillna(
            df["internship_experience"].mode()[0]
        )

    df = df.dropna(subset=["placement"])

    encoders = {}

    le_internship = LabelEncoder()
    df["internship_experience_encoded"] = le_internship.fit_transform(df["internship_experience"])
    encoders["internship_experience"] = le_internship

    if not pd.api.types.is_numeric_dtype(df["placement"]):
        le_placement = LabelEncoder()
        df["placement_encoded"] = le_placement.fit_transform(df["placement"])
        encoders["placement"] = le_placement
        target_col = "placement_encoded"
    else:
        target_col = "placement"

    feature_cols = [
        "iq", "prev_sem_result", "cgpa", "academic_performance",
        "internship_experience_encoded", "extra_curricular_score",
        "communication_skills", "projects_completed"
    ]
    feature_cols = [c for c in feature_cols if c in df.columns]

    X = df[feature_cols]
    y = df[target_col]

    return X, y, encoders, feature_cols


def train_model(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=8,
        random_state=42
    )
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    print("Accuracy:", accuracy_score(y_test, y_pred))
    print("\nClassification Report:\n", classification_report(y_test, y_pred))
    print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

    importance_df = pd.DataFrame({
        "feature": X.columns,
        "importance": model.feature_importances_
    }).sort_values("importance", ascending=False)
    print("\nFeature Importances:\n", importance_df)

    return model


if __name__ == "__main__":
    print("Loading data from MySQL...")
    df = load_data_from_mysql()
    print(f"Loaded {len(df)} rows.")

    print("Preprocessing data...")
    X, y, encoders, feature_cols = preprocess_data(df)

    print("Training model...")
    model = train_model(X, y)

    joblib.dump(model, "placement_model.pkl")
    joblib.dump(encoders, "encoders.pkl")
    joblib.dump(feature_cols, "feature_cols.pkl")

    print("\nSaved: placement_model.pkl, encoders.pkl, feature_cols.pkl")