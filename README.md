# 🏥 Medical Insurance Cost Prediction

A machine learning project that estimates a person's yearly medical insurance cost from basic details such as age, BMI, smoking status and region. The trained model is served through a **FastAPI** backend and used by a simple **HTML/CSS/JavaScript** web form.

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Dataset](#-dataset)
- [Project Structure](#-project-structure)
- [Model Training](#-model-training)
- [Results](#-results)
- [Installation](#-installation)
- [Running the Project](#-running-the-project)
- [API Reference](#-api-reference)
- [Future Improvements](#-future-improvements)

---

## 🔍 Overview

Insurance companies price policies based on the risk profile of each customer. This project trains regression models on a medical insurance dataset to predict the **charges** (yearly cost) for a person, then exposes the best model through a REST API and a clean web interface.

**Workflow:**

1. Explore and visualize the data (EDA)
2. Encode categorical features
3. Train and compare multiple regression models
4. Tune hyperparameters with `RandomizedSearchCV`
5. Save the best model with `joblib`
6. Serve predictions via FastAPI and consume them from a web form

---

## ✨ Features

- Exploratory data analysis with distribution and count plots
- Comparison of Linear Regression, Decision Tree and Random Forest
- Hyperparameter tuning with 5-fold cross-validation
- Evaluation using MAE, RMSE and R²
- REST API built with FastAPI (with auto-generated docs at `/docs`)
- Simple, responsive frontend to get a prediction instantly

---

## 🛠 Tech Stack

| Area | Tools |
|------|-------|
| Language | Python, JavaScript |
| Data & ML | Pandas, NumPy, Scikit-learn |
| Visualization | Matplotlib, Seaborn |
| Backend | FastAPI, Uvicorn, Pydantic |
| Model persistence | Joblib |
| Frontend | HTML, CSS, JavaScript |

---

## 📊 Dataset

The dataset contains **1,338 records** with no missing values.

| Feature | Description | Type |
|---------|-------------|------|
| `age` | Age of the person | Numeric |
| `sex` | `male` / `female` | Categorical |
| `bmi` | Body Mass Index | Numeric |
| `children` | Number of dependents | Numeric |
| `smoker` | `yes` / `no` | Categorical |
| `region` | `southeast`, `southwest`, `northeast`, `northwest` | Categorical |
| `charges` | Yearly medical cost (**target**) | Numeric |

**Encoding used:**

| Feature | Mapping |
|---------|---------|
| `sex` | male → 0, female → 1 |
| `smoker` | no → 0, yes → 1 |
| `region` | southeast → 0, southwest → 1, northeast → 2, northwest → 3 |

---

## 📁 Project Structure

```
Medical-Insurance-Cost-Prediction/
│
├── data/
│   ├── insurance.csv              # Training dataset
│   └── test_data.csv              # Sample data for testing
│
├── training/
│   ├── model.ipynb                # Baseline: Linear Regression
│   ├── model2.ipynb               # Multi-model comparison + tuning
│   ├── model_hyperparam.ipynb     # Hyperparameter tuning experiments
│   └── saved_models/
│       ├── insurance_model.pkl        # Final model used by the API
│       ├── insurance_features.pkl     # Feature column order
│       └── insurance_regressor.pkl    # Baseline Linear Regression model
│
├── backend/
│   └── server.py                  # FastAPI application
│
├── frontend/
│   ├── index.html                 # Web form
│   ├── style.css                  # Styling
│   └── script.js                  # Calls the API
│
├── requirements.txt
├── .gitignore
└── README.md
```

> Adjust the folder names above if your repository layout is different.

---

## 🧠 Model Training

Three models were trained and tuned with `RandomizedSearchCV` (5-fold CV) on an 80/20 train-test split (`random_state=42`):

- **Linear Regression**
- **Decision Tree Regressor**
- **Random Forest Regressor**

The model with the highest R² on the test set was saved automatically and is the one used by the API.

---

## 📈 Results

Performance on the held-out test set (268 samples):

| Model | MAE | RMSE | R² |
|-------|----:|-----:|---:|
| **Random Forest Regressor** ✅ | 2454.77 | 4304.15 | **0.8807** |
| Decision Tree Regressor | 1886.33 | 4532.20 | 0.8677 |
| Linear Regression | 4190.22 | 5803.93 | 0.7830 |

**Random Forest** performed best overall and was selected as the final model.

---

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/<your-username>/Medical-Insurance-Cost-Prediction.git
cd Medical-Insurance-Cost-Prediction
```

**2. Create and activate a virtual environment (recommended)**

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

**1. Start the API server**

```bash
cd backend
python server.py
```

The API will run at `http://127.0.0.1:8000`. Interactive docs are available at `http://127.0.0.1:8000/docs`.

**2. Open the frontend**

Open `frontend/index.html` in your browser (or use a tool like VS Code Live Server), fill in the form and click **Predict cost**.

**3. (Optional) Retrain the model**

Open the notebooks in the `training/` folder with Jupyter and run all cells. The best model will be saved to `training/saved_models/`.

---

## 🔌 API Reference

### `GET /`

Health check.

```json
{ "message": "Insurance cost API is running. Go to /docs to try it." }
```

### `POST /predict`

Returns the predicted yearly insurance cost.

**Request body**

```json
{
  "age": 31,
  "sex": "female",
  "bmi": 25.74,
  "children": 0,
  "smoker": "no",
  "region": "southeast"
}
```

**Response**

```json
{ "predicted_cost": 4863.35 }
```

**Allowed values**

| Field | Values |
|-------|--------|
| `sex` | `male`, `female` |
| `smoker` | `yes`, `no` |
| `region` | `southeast`, `southwest`, `northeast`, `northwest` |

**cURL example**

```bash
curl -X POST "http://127.0.0.1:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{"age":31,"sex":"female","bmi":25.74,"children":0,"smoker":"no","region":"southeast"}'
```

---

## 🚀 Future Improvements

- Try gradient boosting models (XGBoost, LightGBM)
- Use one-hot encoding for `region` instead of label encoding
- Add input validation and clearer error messages in the API
- Containerize the app with Docker
- Deploy the API and frontend online

---

## ⚠️ Disclaimer

This project is for educational purposes only. The predictions are estimates based on a sample dataset and should not be used for real insurance pricing decisions.

---

## 👤 Author

**Your Name**
GitHub: [(ByteAmey)(https://github.com/ByteAmey)]

⭐ If you found this project useful, consider giving it a star!
