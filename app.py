# app.py
import streamlit as st
from model import predict_price

st.title("House Price Predictor")

st.write("Enter the details of the house:")

GrLivArea = st.number_input("Above ground living area (sq ft)")
TotalBsmtSF = st.number_input("Total basement area (sq ft)")
FirstFlrSF = st.number_input("1st floor area (sq ft)")
YearBuilt = st.number_input("Year Built")
BedroomAbvGr = st.number_input("Number of bedrooms")
FullBath = st.number_input("Number of full bathrooms")
TotRmsAbvGrd = st.number_input("Total rooms above ground")

if st.button("Predict Price"):
    features = [GrLivArea, TotalBsmtSF, FirstFlrSF, YearBuilt, BedroomAbvGr, FullBath, TotRmsAbvGrd]
    price = predict_price(features)
    st.success(f"🏠 Predicted Sale Price: ${price:,.2f}")
