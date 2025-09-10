import pickle
import pandas as pd
import streamlit as st

# =======================
# 1. Load Trained Model
# =======================
with open("RandomForestRegressor (1).pkl", "rb") as f:
    model = pickle.load(f)

# Features used in training
features = ['Company', 'TypeName', 'Inches', 'Ram', 'Weight',
            'TouchScreen', 'IPS', 'ppi', 'Cpu brand', 'SSD', 'HDD',
            'Gpu Brand', 'OS']


# =======================
# 2. Streamlit App
# =======================
st.title("💻 Laptop Price Prediction")

st.write("Enter laptop details to predict the price:")

user_data = {}
for feature in features:
    if feature in ['Inches', 'Ram', 'Weight', 'ppi', 'SSD', 'HDD']:
        user_data[feature] = st.number_input(f"{feature}", value=0.0)
    elif feature in ['TouchScreen', 'IPS']:
        user_data[feature] = st.selectbox(f"{feature}", [0, 1])
    else:
        user_data[feature] = st.text_input(f"{feature}")


# =======================
# 3. Prediction
# =======================
def predict_price(user_data):
    df = pd.DataFrame([user_data])
    pred = model.predict(df)[0]
    return pred


if st.button("Predict Price"):
    price = predict_price(user_data)
    st.success(f"💰 Predicted Laptop Price: {round(price, 2)}")
