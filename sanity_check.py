import joblib
from train_model import load_data_from_mysql, preprocess_data

df = load_data_from_mysql()
X, y, enc, cols = preprocess_data(df)
model = joblib.load("placement_model.pkl")

print("Real 'Yes' rows ->", model.predict(X[y == 1].head(10)))
print("Real 'No' rows  ->", model.predict(X[y == 0].head(10)))