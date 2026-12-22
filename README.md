# 🚗 Car Price Prediction System

## 1. Project Overview

The **Car Price Prediction System** is a Machine Learning project that predicts the estimated selling price (MSRP) of a car based on its features.

The project uses car details such as Make, Model, Manufacturing Year, Engine HP, Fuel Type, Transmission Type, Mileage, and other specifications to predict the car price.

A user-friendly web application is developed using Streamlit, where users can select car details and get an estimated price.

## 2. Project Objective

The main objective of this project is to build a Machine Learning model that can accurately estimate car prices based on different car features.

## 3. Dataset Description

The project uses a car pricing dataset (`car_MSRP.csv`).

The dataset contains information such as:

- Make
- Model
- Year
- Engine Fuel Type
- Engine HP
- Engine Cylinders
- Transmission Type
- Driven Wheels
- Number of Doors
- Market Category
- Vehicle Size
- Vehicle Style
- Highway MPG
- City MPG
- Popularity
- MSRP (Target Variable)

## 4. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook
- Streamlit
- Joblib

## 5. Project Workflow

1. Data Collection
2. Data Understanding
3. Exploratory Data Analysis (EDA)
4. Data Cleaning
5. Data Preprocessing
6. Train-Test Split
7. Model Building
8. Model Evaluation
9. Hyperparameter Tuning
10. Best Model Selection
11. Model Saving
12. Streamlit Deployment

## 6. Machine Learning Algorithms

The following regression algorithms were implemented:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

Different models were evaluated and compared to identify the best-performing model.

**Best Performing Model:** Decision Tree Regressor

## 7. Model Evaluation

The models were evaluated using the R² Score to understand how well they predict car prices.

The Decision Tree Regressor achieved an R² Score of approximately **0.9718**.

## 8. Web Application

A web application was developed using Streamlit.

Users can:

- Select the car manufacturer.
- Choose the car model.
- Select manufacturing year and engine specifications.
- Choose transmission and other car features.
- Click the Predict Car Price button.
- View the estimated car price.

## 9. How to Run the Project

**Step 1:** Clone the repository.

```bash
git clone https://github.com/Gadimudi30/Car-Price-Prediction-System.git
```

**Step 2:** Navigate to the project folder.

```bash
cd Car-Price-Prediction-System
```

**Step 3:** Install the required libraries.

```bash
pip install pandas numpy matplotlib seaborn scikit-learn streamlit joblib
```

**Step 4:** Run the Streamlit application.

```bash
streamlit run app.py
```

**Step 5:** Open the local URL displayed in your terminal to use the application.

## 10. Conclusion

This project demonstrates how Machine Learning can be used to predict car prices based on various vehicle specifications. By comparing multiple regression algorithms, the Decision Tree Regressor was selected as the best-performing model.

The Streamlit application makes the prediction process simple and interactive for users.

## 11. Future Enhancements

- Improve prediction accuracy using additional algorithms.
- Add more car specifications.
- Enhance the user interface.
- Deploy the application online.

---

**Project Title:** Car Price Prediction System  
**Domain:** Machine Learning  
**Task:** Regression  
**Developed Using:** Python and Streamlit
