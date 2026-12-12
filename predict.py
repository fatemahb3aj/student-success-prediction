import pandas as pd
from datetime import datetime, timezone
from database import predictions
from model import train_model


def predict_student(model, scaler, study_hours, attendance, previous_score):
  if not 0 <= study_hours <= 10:
    raise ValueError("Study hours must be between 0 and 10")

  if not 0 <= attendance <= 100:
    raise ValueError("Attendance must be between 0 and 100")

  if not 0 <= previous_score <= 100:
    raise ValueError("Previous score must be between 0 and 100")

  data = pd.DataFrame([{
    "study_hours": study_hours,
    "attendance": attendance,
    "previous_score": previous_score
  }])

  scaled_data = scaler.transform(data)

  prediction = model.predict(scaled_data)[0]
  probability = model.predict_proba(scaled_data)[0][1]

  if prediction == 1:
    result = "Pass"
  else:
    result = "Fail"

  record = {
    "study_hours": study_hours,
    "attendance": attendance,
    "previous_score": previous_score,
    "prediction": result,
    "pass_probability": round(float(probability) * 100, 2),
    "created_at": datetime.now(timezone.utc)
  }

  predictions.insert_one(record)

  return result, record["pass_probability"]


if __name__ == "__main__":
  model, scaler, metrics = train_model()

  result, probability = predict_student(
    model, scaler, 8, 90, 85
  )

  print("Prediction:", result)
  print("Pass probability:", probability, "%")
  print("Prediction saved to MongoDB successfully!")