import streamlit as st
import pandas as pd
from model import train_model
from predict import predict_student
from database import students, predictions

st.set_page_config(
  page_title="Student Success Prediction",
  page_icon="🎓",
  layout="wide"
)

st.title("Student Success Prediction System")
st.write("Predict student performance using machine learning.")

model, scaler, metrics = train_model()

st.sidebar.title("Navigation")

page = st.sidebar.radio(
  "Select a page",
  ["Dashboard", "Make Prediction", "Student Data", "Prediction History"]
)

if page == "Dashboard":
  st.header("Dashboard")

  col1, col2, col3 = st.columns(3)

  col1.metric("Total Students", students.count_documents({}))
  col2.metric("Passed Students", students.count_documents({"result": 1}))
  col3.metric("Failed Students", students.count_documents({"result": 0}))

  st.subheader("Model Performance")

  col1, col2, col3, col4 = st.columns(4)

  col1.metric("Accuracy", f"{metrics['accuracy']:.2%}")
  col2.metric("Precision", f"{metrics['precision']:.2%}")
  col3.metric("Recall", f"{metrics['recall']:.2%}")
  col4.metric("F1-score", f"{metrics['f1_score']:.2%}")

  st.subheader("Student Results")

  chart_data = pd.DataFrame({
    "Result": ["Pass", "Fail"],
    "Students": [
      students.count_documents({"result": 1}),
      students.count_documents({"result": 0})
    ]
  })

  st.bar_chart(chart_data.set_index("Result"))

elif page == "Make Prediction":
  st.header("Predict Student Success")

  study_hours = st.slider("Study Hours", 0, 10, 5)
  attendance = st.slider("Attendance (%)", 0, 100, 75)
  previous_score = st.slider("Previous Exam Score", 0, 100, 60)

  if st.button("Predict Result"):
    result, probability = predict_student(
      model, scaler, study_hours, attendance, previous_score
    )

    if result == "Pass":
      st.success("Predicted Result: Pass")
    else:
      st.error("Predicted Result: Fail")

    st.metric("Estimated Pass Probability", f"{probability}%")
    st.info("Prediction saved to MongoDB successfully!")

elif page == "Student Data":
  st.header("Student Dataset")

  data = list(students.find({}, {"_id": 0}))
  df = pd.DataFrame(data)

  st.dataframe(df, use_container_width=True)

elif page == "Prediction History":
  st.header("Prediction History")

  data = list(
    predictions.find({}, {"_id": 0}).sort("created_at", -1)
  )

  if data:
    df = pd.DataFrame(data)
    st.dataframe(df, use_container_width=True)
  else:
    st.info("No predictions available.")

st.sidebar.caption("Python | MongoDB | Docker | Machine Learning")
st.sidebar.caption("Demonstration using synthetic student data.")