<<<<<<< HEAD
# ecommerce-sales-profit-prediction
=======
# E-Commerce Sales and Profit Prediction

## Problem
A shop wants to know how much profit it will make, which products make high profit, and which orders will be profitable, so it can reduce discount and avoid loss-making orders.

## Dataset
Superstore Sales Dataset from Kaggle, 9,994 orders, 2014 to 2017.
Columns used: Sales, Quantity, Discount, Profit, Category, Sub-Category, Region, Segment, Order Date.

## What I Did
1. Loaded and cleaned the data with Python, Pandas, and NumPy.
2. Did EDA with Matplotlib, Seaborn, and Plotly.
3. Used SQL with SQLite, GROUP BY, CASE WHEN, and RANK().
4. Trained Linear Regression to predict Profit.
5. Trained Logistic Regression to predict if an order is profitable or not.
6. Used K-Means and PCA to make 3 groups of orders.
7. Made a Power BI dashboard with DAX measures.
8. Made a Streamlit app to predict Profit from Sales, Quantity, and Discount.

## Results
Total Revenue: 2.30M
Total Profit: 286.40K
Profit Margin: 12.47%
Total Orders: 9,994

Linear Regression, after removing Profit outliers with IQR:
- MAE: 10.97
- RMSE: 15.93
- R2: 0.31

Logistic Regression:
- Accuracy: 93.65%
- Precision: 92.94%
- Recall: 99.75%
- F1: 96.22%

## Business Insights
- Technology makes the highest revenue, then Furniture, then Office Supplies.
- Revenue increased from 2014 to 2017.
- Discount has a negative relation with Profit. High discount reduces profit.
- R2 improved from -0.72 to 0.31 after removing Profit outliers with IQR, from 9,994 rows to 8,113 rows.

## Power BI Dashboard
![Power BI Dashboard](powerbi/dashboard.png)

## How to Run the App
pip install streamlit
streamlit run app.py

## Tools Used
Python, Pandas, NumPy, Matplotlib, Seaborn, Plotly, SQL, SQLite, Scikit-learn, Power BI, DAX, Streamlit, Git, GitHub, joblib

