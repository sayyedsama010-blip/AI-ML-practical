import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


X, y = make_classification(n_samples=1000, n_features=2, n_informative=2, n_redundant=0, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

def simple_threshold_classifier(X, threshold):
	
	return (np.sum(X, axis=1) > threshold).astype(int)

thresholds = np.linspace(np.min(np.sum(X_train, axis=1)), np.max(np.sum(X_train, axis=1)), 50)
train_accuracies = []
test_accuracies = []

for t in thresholds:
	y_pred_train = simple_threshold_classifier(X_train, t)
	y_pred_test = simple_threshold_classifier(X_test, t)
	train_accuracies.append(accuracy_score(y_train, y_pred_train))
	test_accuracies.append(accuracy_score(y_test, y_pred_test))


plt.figure(figsize=(10,6))
plt.plot(thresholds, train_accuracies, label='Train Accuracy')
plt.plot(thresholds, test_accuracies, label='Test Accuracy')
plt.xlabel('Threshold')
plt.ylabel('Accuracy')
plt.title('Bias-Variance Tradeoff: Threshold vs Accuracy')
plt.legend()
plt.grid(True)
plt.show()

print("\nAnalysis:")
print("- At very low or high thresholds, the model is too simple (high bias), resulting in poor accuracy.")
print("- At optimal thresholds, the model balances bias and variance, achieving best test accuracy.")
print("- If the threshold is tuned too closely to training data, overfitting (high variance) may occur, reducing test accuracy.")
