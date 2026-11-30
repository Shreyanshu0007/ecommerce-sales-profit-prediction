import streamlit as st 
import joblib 
model = joblib.load("models/linear_regression_profit.pkl")

st.set_page_config(page_title="E-Commerce Profit Predictor", layout="centered")
st.write("Enter Sales, Quantity and Discount, and get the predicted Profit from the Linear Regression model.")

st.markdown("""
<style>
.stButton > button {
background-color: #4CAF50;
color: white;
padding: 12px 28px;
border-radius: 12px;
font-size: 18px;
border: none;
}

.stApp {
background-color: #F2F6FF;
color: #111111;
}
div[data-testid="stNumberInput"] input {
background-color: white;
border: 2px solid #4CAF50;
border-radius: 10px;
color: #111111;
}

div[data-testid="stNumberInput"] label p {
color: #111111;
font-weight: 600;
}

</style>
""", unsafe_allow_html=True)

st.title("E-Commerce Sales and Profit Prediction")
col1, col2, col3 = st.columns(3)
with col1:
    sales = st.number_input("Sales", min_value=0.0)
with col2:
    quantity = st.number_input("Quantity", min_value=1)
with col3:
    discount = st.number_input("Discount", min_value=0.0, max_value=1.0)

if st.button("Predict Profit"):
    prediction = model.predict([[sales, quantity, discount]])
    st.success(f"Predicted Profit: {prediction[0]:.2f}")