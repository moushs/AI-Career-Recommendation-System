import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# PDF Libraries
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.units import inch

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="AI Career Recommendation System", layout="wide")

st.title("🎓 AI-Based Career Recommendation System")
st.markdown("This system recommends suitable careers based on your skills and GPA.")
st.divider()

# ---------------- LOAD EXCEL DATA ----------------
@st.cache_data
def load_data():
    return pd.read_excel("career_database.xlsx")  # Make sure filename matches

df = load_data()

# ---------------- USER INPUT ----------------
st.subheader("Enter Your Details")

col1, col2 = st.columns(2)

with col1:
    skills_input = st.text_input("Enter your skills (comma separated)")

with col2:
    gpa_input = st.number_input("Enter your GPA", min_value=0.0, max_value=10.0, step=0.1)

# ---------------- MATCH FUNCTION ----------------
def calculate_match(user_skills, career_skills):
    user_set = set([skill.strip().lower() for skill in user_skills])
    career_set = set([skill.strip().lower() for skill in career_skills.split(",")])

    if len(career_set) == 0:
        return 0

    match = len(user_set & career_set) / len(career_set)
    return round(match * 100, 2)

# ---------------- PDF GENERATION FUNCTION ----------------
def generate_pdf(data):
    file_name = "Career_Recommendation_Report.pdf"
    doc = SimpleDocTemplate(file_name)
    elements = []

    styles = getSampleStyleSheet()
    elements.append(Paragraph("Career Recommendation Report", styles["Title"]))
    elements.append(Spacer(1, 0.3 * inch))

    table_data = [["Career", "Match %", "Min GPA"]]

    for index, row in data.iterrows():
        table_data.append([
            row["Career"],
            str(row["Match %"]) + "%",
            str(row["Min_GPA"])
        ])

    table = Table(table_data)
    table.setStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
    ])

    elements.append(table)
    doc.build(elements)

    return file_name

# ---------------- BUTTON ACTION ----------------
if st.button("🔍 Get Career Recommendations"):

    if skills_input == "":
        st.warning("Please enter your skills.")
    else:
        user_skills = skills_input.split(",")

        # GPA Filter
        filtered_df = df[df["Min_GPA"] <= gpa_input].copy()

        if filtered_df.empty:
            st.error("No careers match your GPA.")
        else:
            # Calculate Match %
            filtered_df["Match %"] = filtered_df["Required_Skills"].apply(
                lambda x: calculate_match(user_skills, x)
            )

            # Sort by Match %
            filtered_df = filtered_df.sort_values(by="Match %", ascending=False)

            st.success("Recommended Careers Based on Your Profile")

            # Show Table
            st.dataframe(
                filtered_df[["Career", "Required_Skills", "Min_GPA", "Match %", "Certifications"]]
            )

            # ---------------- GRAPH ----------------
            st.subheader("Top 5 Career Match Percentage")

            top_df = filtered_df.head(5)

            plt.figure(figsize=(10, 6))

            bars = plt.bar(top_df["Career"], top_df["Match %"])

            plt.title("Top 5 Career Recommendations Based on Skill Match", fontsize=14)
            plt.xlabel("Career", fontsize=12)
            plt.ylabel("Match Percentage (%)", fontsize=12)

            plt.xticks(rotation=30)
            plt.ylim(0, 100)
            plt.grid(axis='y', linestyle='--', alpha=0.6)

            for bar in bars:
                height = bar.get_height()
                plt.text(bar.get_x() + bar.get_width()/2, height + 1,
                         f'{height}%', ha='center', fontsize=10)

            plt.tight_layout()

            st.pyplot(plt)

            # ---------------- SKILL GAP ANALYSIS ----------------
            st.subheader("Skill Gap Analysis")

            for index, row in top_df.iterrows():
                career_skills = set([skill.strip().lower() for skill in row["Required_Skills"].split(",")])
                user_skill_set = set([skill.strip().lower() for skill in user_skills])
                missing_skills = career_skills - user_skill_set

                st.write(f"**{row['Career']}**")

                if missing_skills:
                    st.write("Missing Skills:", ", ".join(missing_skills))
                else:
                    st.write("You match all required skills!")

            # ---------------- DOWNLOAD PDF ----------------
            pdf_file = generate_pdf(top_df)

            with open(pdf_file, "rb") as file:
                st.download_button(
                    label="📥 Download Career Report",
                    data=file,
                    file_name="Career_Recommendation_Report.pdf",
                    mime="application/pdf"
                )

            st.divider()
            st.info("Improve missing skills to increase your career match percentage.")