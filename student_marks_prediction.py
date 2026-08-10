# Student Marks Prediction using Linear Regression.

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

# Dataset
data = {
    "Hours":[2,3,4,5,6,7,8,9,10],
    "Marks":[35,45,50,60,65,72,80,88,95]
}

df = pd.DataFrame(data)

X = df[["Hours"]]
y = df["Marks"]

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size = 0.2, random_state = 42
)

# Train the Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

new_data = pd.DataFrame({"Hours":[9]})
prediction = model.predict(new_data)

# Predit marks for 9 study hours
print("Predicted Marks:", round(prediction[0], 2))

#Predict on test data
test_prediction = model.predict(X_test)

# Evaluate the model using Mean Absolute Error (MAE)
print("MAE:", round (mean_absolute_error(y_test, test_prediction), 2))

