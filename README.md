# 🩺 Heart Disease Prediction ML System

An end-to-end **Machine Learning web application** for predicting the risk of heart disease using clinical data.  
Built with a **FastAPI + scikit-learn backend** and a **React (TypeScript) frontend**, this system deploys a trained model for real-time predictions along with a model comparison dashboard and patient history storage.

---

## 🚀 Features

✔ Real-time disease risk prediction using trained ML model  
✔ Model comparison dashboard (Accuracy, Precision, Recall, F1, AUC, CV-Score)  
✔ UI built with React + Tailwind, designed for healthcare use  
✔ FastAPI backend exposing `/predict` and `/metrics` APIs  
✔ Patient history stored securely in Supabase  
✔ Visual risk assessment and disease type explanation  
✔ Dashboard-based performance insights

---

## 🧠 Machine Learning

| Component | Details |
|----------|---------|
| Dataset | UCI Cleveland Heart Disease Dataset |
| Models Trained | Logistic Regression, KNN, SVM, Decision Tree, Random Forest |
| Best Model | Random Forest (Based on AUC & Cross-Validation) |
| Evaluation Metrics | Accuracy, Precision, Recall, F1-Score, ROC-AUC |

📌 `model.joblib` and `metrics.json` are automatically generated during training.

---

## 🏗️ Tech Stack

### Frontend
- React + TypeScript
- Vite
- Tailwind CSS
- Lucide Icons

### Backend
- FastAPI
- Python + scikit-learn
- Pandas / NumPy
- Joblib

### Database
- Supabase (PostgreSQL)

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/metrics` | Returns ML model performance scores |
| `POST` | `/predict` | Returns risk probability based on patient input |

---

