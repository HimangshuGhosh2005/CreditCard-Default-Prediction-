# 💳 Credit Card Default Prediction

An end-to-end Machine Learning application that predicts whether a credit card customer is likely to default on their next payment. The project combines Machine Learning models, a Fast API, database management, and an interactive web interface to provide customer-level default risk predictions.

## 🚀 Project Overview

Credit card default is a major risk for financial institutions. Identifying customers who are likely to default helps financial organizations make better credit-risk management decisions.

This project uses historical customer and transaction data to predict credit card default probability using three Machine Learning models.

The application also integrates a MySQL database, FastAPI backend, and Streamlit frontend to manage customer information, transaction records, and prediction results.

## ✨ Key Features

- **Multiple ML Models:** Uses Random Forest, XGBoost, and Logistic Regression.
- **Ensemble Prediction:** Combines predictions from three models using majority voting.
- **Probability Estimation:** Provides default probability scores from individual models.
- **Customer Management:** Add, retrieve, update, and delete customer records.
- **Transaction Management:** Manage current balances, payments, and transaction history.
- **REST API:** FastAPI-based backend for handling application requests.
- **Interactive Dashboard:** Streamlit frontend for customer information and prediction results.
- **Database Integration:** MySQL database managed using SQLAlchemy ORM.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn, XGBoost |
| Model Persistence | Joblib |
| Backend | FastAPI |
| API Validation | Pydantic |
| Database | MySQL |
| ORM | SQLAlchemy |
| Frontend | Streamlit |
| API Server | Uvicorn |

## 🧠 Machine Learning Approach

The application uses three trained classification models:

1. **Random Forest Classifier**
2. **XGBoost Classifier**
3. **Logistic Regression**

### Feature Engineering

The prediction system uses customer and transaction-related features, including:

- `LIMIT_BAL` – Credit limit of the customer.
- `AGE` – Customer's age.
- `PAY_0` – Previous payment status.
- `BILL_AMT1` – Current bill amount.
- `Total_bill` – Total bill amount.
- `Total_pay` – Total payment amount.
- `Outstanding` – Total outstanding balance.

### Ensemble Prediction

Each model generates a default probability and applies its respective classification threshold.

| Model | Threshold |
|---|---:|
| Random Forest | 0.44 |
| XGBoost | 0.46 |
| Logistic Regression | 0.48 |

The final prediction is determined using **Majority Voting**.

- `1` – Customer is predicted to default.
- `0` – Customer is predicted not to default.

The API returns individual model probabilities along with the final verdict.

## 🏗️ System Architecture

```text
          Streamlit Frontend
                  |
                  v
            FastAPI Backend
                  |
          +-------+-------+
          |               |
          v               v
      MySQL Database   ML Prediction
          |               |
          |         +-----+------+
          |         |     |      |
          |         RF   XGBoost LR
          |         |     |      |
          |         +-----+------+
          |               |
          |          Majority Vote
          |               |
          +---------------+
                  |
                  v
           Prediction Result
                  |
                  v
           Streamlit Dashboard
```

## 📂 Project Structure

```text
CreditCard-Default-Prediction/
│
├── app.py                  # FastAPI application
├── crud.py                 # Database CRUD operations
├── database.py             # Database connection
├── database_models.py      # SQLAlchemy models
├── pydantic_models.py      # Pydantic schemas
├── model_predict.py        # ML prediction and ensemble logic
├── server_frontend.py      # Streamlit frontend
│
├── rf_model.joblib         # Random Forest model
├── lr_model.joblib         # Logistic Regression model
└── xgb_model.json          # XGBoost model
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/HimangshuGhosh2005/CreditCard-Default-Prediction-.git

cd CreditCard-Default-Prediction-
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install pandas numpy scikit-learn xgboost joblib fastapi uvicorn sqlalchemy pymysql streamlit
```

### 4. Configure MySQL Database

- Install and start MySQL Server.
- Create a database named `test`.
- Configure the database connection in `database.py`.
- Ensure that the required database tables are created before running the application.

### 5. Run the FastAPI Backend

```bash
uvicorn app:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Run the Streamlit Frontend

Open another terminal and execute:

```bash
streamlit run server_frontend.py
```

The application will open in your browser.

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| POST | `/adduser/` | Add a new customer |
| GET | `/accountnolist/{account_no}` | Search customer accounts |
| GET | `/getuser/{account_no}` | Retrieve customer details |
| PUT | `/updateuser/` | Update customer details |
| DELETE | `/deleteuser/{account_no}` | Delete a customer |
| GET | `/gettransaction/{account_no}` | Retrieve transaction details |
| GET | `/gettransactionhistory/{account_no}` | Retrieve transaction history |
| PUT | `/updatetransaction/` | Update transaction information |
| GET | `/prediction/{account_no}` | Generate default prediction |

## 🎯 Project Objectives

- Apply Machine Learning to a real-world financial risk prediction problem.
- Compare multiple classification algorithms.
- Combine individual model predictions using an ensemble approach.
- Integrate Machine Learning models with a REST API.
- Implement database operations using SQLAlchemy and MySQL.
- Build an interactive application using Streamlit.




---

⭐ If you find this project interesting, consider giving the repository a star!
