import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
import mysql.connector

# -----------------------------------
# DATABASE CONNECT FUNCTION
# -----------------------------------
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Your password",
        database="sleep_productivity"
    )

# -----------------------------------
# SAVE PREDICTION TO DATABASE
# -----------------------------------
def save_to_db(sleep, productivity):
    db = connect_db()
    cursor = db.cursor()
    query = "INSERT INTO user_sleep_data (sleep_hours, predicted_productivity) VALUES (%s, %s)"
    values = (sleep, productivity)
    cursor.execute(query, values)
    db.commit()
    cursor.close()
    db.close()

# -----------------------------------
# FETCH ALL DATA FROM DATABASE
# -----------------------------------
def fetch_data():
    db = connect_db()
    query = "SELECT * FROM user_sleep_data ORDER BY id DESC"
    df = pd.read_sql(query, db)
    db.close()
    return df

# -----------------------------------
# BASIC PAGE UI SETUP
# -----------------------------------
st.set_page_config(page_title="Sleep & Productivity Predictor", layout="centered")
st.title("😴 Sleep Deprivation & Productivity Predictor")
st.caption("Created by Prathmesh Pawar")
st.write("Enter your daily sleep hours and get your predicted productivity + suggestions.")

# -----------------------------------
# CSS BUTTON STYLING
# -----------------------------------
st.markdown("""
    <style>
    .custom-button {
        background-color: #4CAF50;
        color: white;
        padding: 10px 24px;
        border: none;
        border-radius: 8px;
        cursor: pointer;
        font-size: 16px;
        transition: 0.3s;
        width: 100%;
    }
    .custom-button:hover {
        background-color: #45a049;
    }
    </style>
""", unsafe_allow_html=True)

# -----------------------------------
# SIMPLE TRAINING DATA
# -----------------------------------
sleep_hours = np.array([4, 5, 6, 7, 8, 9]).reshape(-1, 1)
productivity = np.array([40, 50, 60, 70, 80, 85])

model = LinearRegression()
model.fit(sleep_hours, productivity)

# -----------------------------------
# USER INPUT
# -----------------------------------
user_sleep = st.number_input(
    "How many hours did you sleep last night?",
    min_value=0.0,
    max_value=12.0,
    step=0.5
)

predict = st.button("Predict Productivity", key="predict_btn")

# -----------------------------------
# MAKE PREDICTION
# -----------------------------------
if predict:
    predicted_productivity = model.predict([[user_sleep]])[0]
    save_to_db(user_sleep, predicted_productivity)

    st.subheader("📈 Your Predicted Productivity")
    st.markdown(f"""
    <div style='padding: 10px; background: #f0f0f0; border-radius: 8px; text-align:center;'>
        <h3>{predicted_productivity:.2f}% productivity</h3>
    </div>
    """, unsafe_allow_html=True)

    # -----------------------------------
    # RECOMMENDATIONS
    # -----------------------------------
    st.subheader("💡 Recommendation")
    if predicted_productivity < 50:
        st.warning("⚠️ Very low sleep. You need at least 7 hours for better focus.")
    elif predicted_productivity < 70:
        st.info("🙂 You're okay — increase sleep by 1 hour to improve performance.")
    else:
        st.success("🔥 Excellent! You are well-rested and productive today.")

# -----------------------------------
# GRAPH SECTION
# -----------------------------------
st.subheader("📊 Sleep vs Productivity Graph")

x = [4, 5, 6, 7, 8, 9]
y = [40, 50, 60, 70, 80, 85]

fig, ax = plt.subplots()
ax.plot(x, y, marker='o')
ax.set_xlabel("Sleep Hours")
ax.set_ylabel("Productivity (%)")
ax.set_title("More Sleep = More Productivity")
st.pyplot(fig)

# -----------------------------------
# SHOW SQL DATA INSIDE STREAMLIT
# -----------------------------------
st.subheader("🗂 Stored Predictions (SQL Data)")

try:
    df = fetch_data()
    st.dataframe(df)
except Exception as e:
    st.error("Database error: Unable to fetch data.")
    st.error(str(e))

