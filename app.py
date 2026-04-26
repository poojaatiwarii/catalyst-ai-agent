import streamlit as st

st.set_page_config(page_title="AI Skill Agent", layout="wide")

st.title("🧠 AI Skill Assessment & Learning Agent")

st.markdown("### Upload Job Description and Resume to analyze skill gaps")

col1, col2 = st.columns(2)

with col1:
    jd = st.text_area("📄 Job Description", height=250)

with col2:
    resume = st.text_area("📄 Resume", height=250)

st.divider()

def extract_skills(text):
    skills = ["python", "sql", "machine learning", "flask", "data analysis", "django"]
    return [s for s in skills if s in text.lower()]

def assess(required, candidate):
    result = {}
    for skill in required:
        if skill in candidate:
            result[skill] = "🟢 Intermediate"
        else:
            result[skill] = "🔴 Not Demonstrated"
    return result

def learning_plan(assessment):
    plan = {}
    for skill, level in assessment.items():
        if "Not" in level:
            plan[skill] = {
                "Topics": [
                    f"Basics of {skill}",
                    f"Core concepts of {skill}",
                    f"Hands-on practice"
                ],
                "Resources": [
                    "YouTube tutorials",
                    "FreeCodeCamp",
                    "GeeksForGeeks"
                ],
                "Time": "1–2 weeks"
            }
    return plan

if st.button("🚀 Run Skill Analysis"):

    required = extract_skills(jd)
    candidate = extract_skills(resume)

    st.subheader("📌 Extracted Skills")

    col3, col4 = st.columns(2)
    with col3:
        st.markdown("**Required Skills**")
        st.success(required)

    with col4:
        st.markdown("**Candidate Skills**")
        st.info(candidate)

    st.divider()

    assessment = assess(required, candidate)

    st.subheader("📊 Skill Assessment")
    st.json(assessment)

    st.divider()

    plan = learning_plan(assessment)

    st.subheader("📚 Personalized Learning Path")

    for skill, details in plan.items():
        with st.expander(f"📍 {skill.upper()}"):
            st.write("**Topics:**")
            st.write(details["Topics"])

            st.write("**Resources:**")
            st.write(details["Resources"])

            st.write("**Time Estimate:**")
            st.success(details["Time"])

    st.success("Analysis Complete 🚀")