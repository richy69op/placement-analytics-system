# Placement Analytics System

A machine learning web application built with Streamlit and scikit-learn that predicts student campus placement outcomes from academic, aptitude, and skill metrics, and displays historical placement trends.

## Overview

The system trains a `RandomForestClassifier` on 10,000 student placement records (`college_student_placement_dataset.csv`) stored in MySQL (`placement_db.student_records`). The Streamlit dashboard (`app.py`) loads the trained model and encoders to provide real-time placement predictions, probability scores, criteria feedback, feature importances, and institutional trend charts.

If a local MySQL instance is not available, `app.py` automatically falls back to reading `college_student_placement_dataset.csv` for the historical charts.

## Tech Stack

- **Frontend / Dashboard:** Streamlit, Matplotlib
- **Machine Learning:** scikit-learn (`RandomForestClassifier`, `LabelEncoder`), joblib
- **Data Processing:** pandas, NumPy
- **Database:** MySQL (`mysql-connector-python`, SQLAlchemy, PyMySQL)

## Project Structure

- `app.py` - Streamlit dashboard for prediction and historical trend visualization
- `train_model.py` - Preprocesses data from MySQL, trains the Random Forest model, and saves `.pkl` artifacts
- `load_csv_to_mysql.py` - Loads `college_student_placement_dataset.csv` into MySQL `placement_db.student_records`
- `extract_data.py` - Connects to MySQL and prints dataset summary statistics
- `diagnose_accuracy.py` - Benchmarks baseline models (`DecisionTreeClassifier`, `LogisticRegression`) and single-feature accuracy
- `sanity_check.py` - Verifies saved model predictions on sample positive and negative records
- `college_student_placement_dataset.csv` - 10,000-row student placement dataset
- `placement_model.pkl`, `encoders.pkl`, `feature_cols.pkl` - Serialized model, label encoders, and feature order
- `.streamlit/config.toml` - Streamlit dark theme configuration
- `requirements.txt` - Python dependencies

## Running Locally

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```

3. Open `http://localhost:8501` in your browser.

### Optional: Connecting to MySQL & Retraining

By default, `app.py` uses `college_student_placement_dataset.csv` if MySQL is not configured. To connect to your own MySQL database or retrain the model, set the environment variables:

```powershell
$env:DB_HOST="localhost"
$env:DB_USER="root"
$env:DB_PASSWORD="your_mysql_password"
$env:DB_NAME="placement_db"
```

Then run:

```bash
python load_csv_to_mysql.py
python train_model.py
streamlit run app.py
```
