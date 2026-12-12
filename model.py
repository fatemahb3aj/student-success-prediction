import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.metrics import precision_score
from sklearn.metrics import recall_score
from sklearn.metrics import f1_score
from database import students


def train_model():
  data = list(students.find({}, {"_id": 0}))

  df = pd.DataFrame(data)

  df = df.drop_duplicates()
  df = df.dropna()

  X = df[["study_hours", "attendance", "previous_score"]]
  y = df["result"]

  X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
  )

  scaler = StandardScaler()

  X_train = scaler.fit_transform(X_train)
  X_test = scaler.transform(X_test)

  model = LogisticRegression()
  model.fit(X_train, y_train)

  y_pred = model.predict(X_test)

  metrics = {
    "accuracy": accuracy_score(y_test, y_pred),
    "precision": precision_score(y_test, y_pred),
    "recall": recall_score(y_test, y_pred),
    "f1_score": f1_score(y_test, y_pred)
  }

  return model, scaler, metrics


if __name__ == "__main__":
  model, scaler, metrics = train_model()

  print("Model trained successfully!")
  print("Accuracy:", round(metrics["accuracy"] * 100, 2), "%")
  print("Precision:", round(metrics["precision"] * 100, 2), "%")
  print("Recall:", round(metrics["recall"] * 100, 2), "%")
  print("F1-score:", round(metrics["f1_score"] * 100, 2), "%")