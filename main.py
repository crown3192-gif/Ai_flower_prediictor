# AI Flower Predictor
# Iris flower ka naam predict karega

from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier

# Data load karo
iris = load_iris()
X = iris.data
y = iris.target

# Model banao aur train karo
model = DecisionTreeClassifier()
model.fit(X, y)

print("Flower Predictor Ready Hai!")
print("4 number daalo: sepal length, sepal width, petal length, petal width")
print("Example: 5.1 3.5 1.4 0.2")

# User se input lo
data = input("Apne 4 number space dekar likho: ")
numbers = [float(x) for x in data.split()]

# Predict karo
result = model.predict([numbers])
flower_name = iris.target_names[result[0]]

print("Ye flower hai:", flower_name)
