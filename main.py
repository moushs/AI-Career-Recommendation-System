import pandas as pd

# Load dataset
df = pd.read_excel("career_database.xlsx")

# ===============================
# USER INPUT SECTION
# ===============================

user_text = input("Describe your interests and skills: ").lower()

# Convert sentence into words
words = user_text.replace(",", "").split()

# Extract all known skills from dataset
all_skills = set()

for index, row in df.iterrows():
    required = row['Required_Skills'].lower().split(",")
    required = [skill.strip() for skill in required]
    all_skills.update(required)

# Keep only detected skills
user_skills = [word for word in words if word in all_skills]

print("\nDetected Skills:", user_skills)

user_gpa = float(input("Enter your GPA: "))

print("\nPersonality Types:")
print("Realistic, Investigative, Artistic, Social, Enterprising, Conventional")

user_personality = input("Enter your personality type: ").strip().capitalize()

results = []

for index, row in df.iterrows():

    required_skills = row['Required_Skills'].lower().split(",")
    required_skills = [skill.strip() for skill in required_skills]

    min_gpa = row['Min_GPA']
    career_personality = row['RIASEC_Type']

    matched_skills = set(user_skills) & set(required_skills)
    match_percentage = (len(matched_skills) / len(required_skills)) * 100

    if (
        match_percentage >= 30
        and user_gpa >= min_gpa
        and user_personality == career_personality
    ):
        results.append({
            "Career": row['Career'],
            "Score": match_percentage,
            "Matched": matched_skills,
            "Skill_Gap": set(required_skills) - set(user_skills),
            "Certifications": row['Certifications'],
            "Min_GPA": min_gpa
        })

# Sort by highest score
results = sorted(results, key=lambda x: x["Score"], reverse=True)

# Show top 3 results
if results:
    print("\n🏆 Top Career Matches:\n")

    for career in results[:3]:
        print("====================================")
        print("Career:", career["Career"])
        print("Match Score:", round(career["Score"], 2), "%")
        print("Matched Skills:", career["Matched"])
        print("Skill Gap:", career["Skill_Gap"])
        print("Minimum GPA Required:", career["Min_GPA"])
        print("Recommended Certifications:", career["Certifications"])
else:
    print("\nNo careers matched your profile.")