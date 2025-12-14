# Sleep Productivity Predictor

1.  Project Overview
Sleep Productivity Predictor is a data-driven web application that predicts a user's productivity level based on daily sleep hours.  
The goal of this project is to demonstrate practical use of Python, Machine Learning, SQL, and basic data visualization.

#  Features
- Predicts productivity score based on sleep duration
- Simple Linear Regression model
- Stores user inputs and predictions in MySQL database
- Displays stored prediction data inside the application
- Interactive UI built using Streamlit

#  Tech Stack
- Python
- Streamlit
- Pandas, NumPy
- Scikit-learn
- MySQL
- Matplotlib

 # Project Structure
sleep_productivity_predictor/
│
├── app.py - Main application logic
├── sleep_data.csv - Dataset used for training
├── requirements.txt - Project dependencies
├── README.md - Project documentation
└── .gitignore - Ignored files

2. Navigate to project directory
cd sleep-productivity-predictor

3. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate

4. Install dependencies
pip install -r requirements.txt

5. Run the application
streamlit run app.py

# Database Details

Database: MySQL

Stores sleep hours and predicted productivity

Database connection is configurable in app.py

# Learning Outcomes

Hands-on experience with Machine Learning basics

Working with MySQL databases in Python

Building end-to-end Python applications

Using Git and GitHub for version control

# Future Improvements

Improve prediction accuracy using advanced ML models

Add authentication system

Deploy application on cloud

Real-time analytics dashboard

# Application Screenshots

 1️⃣ User Input
![User Input](screenshots/app_graph.png)

 2️⃣ Productivity Prediction
![Prediction Output](screenshots/app_input&prediction.png)

 3️⃣ Sleep vs Productivity Graph
![Graph Output](screenshots/app_past_data.png)


# Author

Prathmesh Vijay Pawar
- Python & Cloud Enthusiast