import numpy as np

# Example: predicting something simple
hours = np.array([[2]])   # input
weight = np.array([[10]]) # importance
bias = np.array([5])      # base value

prediction = hours @ weight + bias

print("Prediction:", prediction)