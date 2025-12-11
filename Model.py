import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from joblib import dump

def load_data(file_path):
    """Loads data from a CSV file and separates features and target."""
    data = pd.read_csv(file_path)
    features = data[["sepal_length", "sepal_width", "petal_length", "petal_width"]]
    target = data["species"]
    return features, target

def train_model(features, target):
    """Splits data, trains a logistic regression model, and returns the model and test data."""
    X_train, X_test, y_train, y_test = train_test_split(features, target, test_size=0.2, random_state=42)
    model = LogisticRegression(solver="lbfgs", max_iter=200)
    model.fit(X_train, y_train)
    return model, X_test, y_test

def evaluate_model(model, X_test, y_test):
    """Evaluates the model and prints the accuracy."""
    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    print(f"Model Accuracy: {accuracy:.2f}")

def save_model(model, file_path):
    """Saves the trained model to a file."""
    dump(model, file_path)

if __name__ == "__main__":
    features, target = load_data("iris.csv")
    model, X_test, y_test = train_model(features, target)
    evaluate_model(model, X_test, y_test)
    save_model(model, "model.joblib")
    print("Model trained and saved to model.joblib")
