import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

from train_model import load_data_from_mysql, preprocess_data

df = load_data_from_mysql()
X, y, encoders, feature_cols = preprocess_data(df)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

shallow_tree = DecisionTreeClassifier(max_depth=2, random_state=42)
shallow_tree.fit(X_train, y_train)
shallow_acc = accuracy_score(y_test, shallow_tree.predict(X_test))
print(f"Depth-2 decision tree accuracy: {shallow_acc:.3f}")

logreg = LogisticRegression(max_iter=1000)
logreg.fit(X_train, y_train)
logreg_acc = accuracy_score(y_test, logreg.predict(X_test))
print(f"Logistic Regression accuracy: {logreg_acc:.3f}")

print("\nAccuracy using only ONE feature at a time:")
for col in feature_cols:
    single_tree = DecisionTreeClassifier(max_depth=3, random_state=42)
    single_tree.fit(X_train[[col]], y_train)
    acc = accuracy_score(y_test, single_tree.predict(X_test[[col]]))
    print(f"  {col:30s} -> {acc:.3f}")
