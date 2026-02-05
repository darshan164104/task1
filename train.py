# train.py
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
import joblib

# Load data
train_df = pd.read_csv("data/train.csv")

# Select basic numeric features + target
features = ["GrLivArea", "TotalBsmtSF", "1stFlrSF", "YearBuilt", "BedroomAbvGr", "FullBath", "TotRmsAbvGrd"]
X = train_df[features]
y = train_df["SalePrice"]

# Train-test split
X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)

# Linear regression model
lr_model = LinearRegression()

# Fit model
lr_model.fit(X_train, y_train)

# Evaluate
pred_val = lr_model.predict(X_val)
rmse = np.sqrt(mean_squared_error(y_val, pred_val))
print(f"Validation RMSE: {rmse:.2f}")

# Save model
joblib.dump(lr_model, "saved_model/house_price_model.pkl")
print("Model saved!")
