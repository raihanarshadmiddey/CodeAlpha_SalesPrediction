import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
df = pd.read_csv("Advertising.csv")
print("First Five Rows:")
print(df.head())
print("\nDataset Information:")
print(df.info())
print("\nStatistical Summary:")
print(df.describe())
df = df.drop_duplicates()
df = df.dropna()
if "Unnamed: 0" in df.columns:
    df = df.drop("Unnamed: 0", axis=1)
X = df.drop("Sales", axis=1)
y = df["Sales"]
print("\nSelected Features:")
print(X.columns)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
model = LinearRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print("\nPredicted Sales:")
print(y_pred)
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)
print("\nModel Performance:")
print("Mean Absolute Error:", mae)
print("Mean Squared Error:", mse)
print("Root Mean Squared Error:", rmse)
print("R2 Score:", r2)
plt.figure(figsize=(8, 5))
plt.scatter(y_test, y_pred)
plt.xlabel("Actual Sales")
plt.ylabel("Predicted Sales")
plt.title("Actual vs Predicted Sales")
plt.show()
coefficients = pd.DataFrame({
    "Advertising Platform": X.columns,
    "Impact on Sales": model.coef_
})
print("\nAdvertising Impact:")
print(coefficients)
plt.figure(figsize=(8, 5))
sns.barplot(
    x="Advertising Platform",
    y="Impact on Sales",
    data=coefficients
)
plt.title("Impact of Advertising on Sales")
plt.xlabel("Advertising Platform")
plt.ylabel("Sales Impact")
plt.show()
new_data = pd.DataFrame({
    "TV": [200],
    "Radio": [40],
    "Newspaper": [30]
})
predicted_sales = model.predict(new_data)
print("\nPredicted Sales for New Advertising Data:")
print(predicted_sales[0])