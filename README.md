🎯 AI Career Recommendation System

📌 Project Overview

The AI Career Recommendation System is a smart web-based application that recommends suitable career paths based on a user’s skills, GPA, and personality type (RIASEC model).

The system applies intelligent filtering and scoring techniques to analyze user input and generate personalized career suggestions along with visual insights.

🚀 Key Features

✅ Skill-based career matching

✅ GPA eligibility filtering

✅ Personality type (RIASEC) matching

✅ Career scoring mechanism

✅ Graphical visualization of recommendations

✅ Interactive Streamlit web interface

🛠 Technologies Used

Python – Core programming

Pandas – Data processing

Streamlit – Web application interface

Matplotlib – Graph visualization

Excel (.xlsx) – Career dataset storage

📊 System Workflow

User inputs skills, GPA, and personality type.

The system filters careers based on minimum GPA requirement.

Skills are matched using keyword comparison logic.

Personality type is validated against career preferences.

Careers are scored and ranked based on matching percentage.

Top career recommendations are displayed with a professional bar chart visualization.
---------------------------------------------------------------------------------------------
▶ How to Run the Project

Step 1 – Install Dependencies
pip install -r requirements.txt

Step 2 – Run the Application
streamlit run app.py

The application will open in your browser automatically.
---------------------------------------------------------------------------------------------
📂 Project Structure
AI-Career-Recommendation-System/
│
├── app.py
├── main.py
├── career_database.xlsx
├── requirements.txt
└── README.md
🎓 Academic Purpose

This project was developed as a Final Year Project to demonstrate the practical application of data analytics, intelligent filtering algorithms, and interactive visualization in career guidance systems.

💡 Future Enhancements

NLP-based skill extraction

Machine learning recommendation model

Resume upload feature

Live web deployment.
