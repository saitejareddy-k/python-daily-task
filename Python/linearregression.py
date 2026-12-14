import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# 1. Prepare the data
# X (independent variable) must be a 2D array for scikit-learn
X = np.array([1, 2, 3, 4, 5, 6, 7, 8]).reshape(-1, 1)  # Hours studied
y = np.array([35, 42, 50, 55, 65, 70, 78, 85])        # Exam scores

# 2. Create and train the model
model = LinearRegression()
model.fit(X, y)

# 3. Extract slope (m) and intercept (c)
slope = model.coef_[0]
intercept = model.intercept_
r_squared = model.score(X, y)

print(f"Equation: y = {slope:.2f}x + {intercept:.2f}")
print(f"R² Score: {r_squared:.4f}")

# 4. Predict a new value (e.g., score for 6.5 hours studied)
new_hours = np.array([[6.5]])
predicted_score = model.predict(new_hours)
print(f"Predicted score for 6.5 hours: {predicted_score[0]:.2f}")

# 5. Visualize the data and regression line
plt.scatter(X, y, color="blue", label="Actual Data")
plt.plot(X, model.predict(X), color="red", label="Regression Line")
plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.title("Simple Linear Regression")
plt.legend()
plt.show()
