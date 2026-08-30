```python
import streamlit as st
from pypdf import PdfReader
import pandas as pd


# ---------------------------------------------
# PAGE SETTINGS
# IMPORTANT: Must be the first Streamlit command
# ---------------------------------------------

st.set_page_config(
    page_title="ResumeIQ - AI-Powered Resume & Skill Gap Analyzer",
    page_icon="📄",
    layout="wide"
)


# ---------------------------------------------
# GOOGLE SEARCH CONSOLE VERIFICATION
# ---------------------------------------------

verification_code = "w6d_BT2uMGeLRDxl6ElWJEpL3f88ZLeq7QlOcGI7wjg"

st.markdown(
    f"""
    <meta
        name="google-site-verification"
        content="{verification_code}"
    >
    """,
    unsafe_allow_html=True
)


# ---------------------------------------------
# CUSTOM CSS
# ---------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #EAF7EE;
}

section[data-testid="stSidebar"] {
    background-color: #145A32;
}

section[data-testid="stSidebar"] * {
    color: white;
}

.hero {
    background-color: #145A32;
    padding: 40px;
    border-radius: 20px;
    text-align: center;
    margin-bottom: 30px;
}

.hero h1 {
    color: white;
    font-size: 52px;
}

.hero p {
    color: #DDF5E4;
    font-size: 20px;
}

.card {
    background-color: white;
    padding: 25px;
    border-radius: 15px;
    border: 1px solid #CFE8D5;
    margin-bottom: 20px;
}

.footer {
    text-align: center;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------------------
# SKILLS DATABASE
# ---------------------------------------------

skills_database = [
    "python",
    "c++",
    "java",
    "c",
    "html",
    "css",
    "javascript",
    "sql",
    "mysql",
    "mongodb",
    "machine learning",
    "artificial intelligence",
    "data analysis",
    "pandas",
    "numpy",
    "streamlit",
    "flask",
    "django",
    "aws",
    "docker",
    "git",
    "github",
    "excel",
    "power bi",
    "tableau",
    "scikit-learn",
    "tensorflow",
    "keras",
    "data structures",
    "algorithms",
    "cloud computing"
]


# ---------------------------------------------
# JOB SKILLS
# ---------------------------------------------

job_skills = {

    "Python Developer": [
        "python",
        "sql",
        "git",
        "github"
    ],

    "Web Developer": [
        "html",
        "css",
        "javascript",
        "git",
        "github"
    ],

    "Data Analyst": [
        "python",
        "sql",
        "pandas",
        "numpy",
        "data analysis",
        "excel"
    ],

    "Machine Learning Engineer": [
        "python",
        "machine learning",
        "numpy",
        "pandas",
        "scikit-learn",
        "git"
    ],

    "AI Engineer": [
        "python",
        "machine learning",
        "artificial intelligence",
        "numpy",
        "pandas"
    ],

    "Backend Developer": [
        "python",
        "sql",
        "mysql",
        "flask",
        "django",
        "git"
    ],

    "Cloud Engineer": [
        "python",
        "aws",
        "cloud computing",
        "docker",
        "git"
    ]
}


# ---------------------------------------------
# RECOMMENDATIONS
# ---------------------------------------------

recommendations = {

    "python": "Learn Python fundamentals and practice problem-solving.",

    "sql": "Learn SQL queries, joins, and database fundamentals.",

    "html": "Learn how to structure web pages using HTML.",

    "css": "Learn CSS styling and responsive web design.",

    "javascript": "Learn JavaScript fundamentals and DOM manipulation.",

    "pandas": "Learn Pandas for data analysis and manipulation.",

    "numpy": "Learn NumPy for numerical computing.",

    "machine learning": "Learn regression, classification, and model evaluation.",

    "artificial intelligence": "Study AI fundamentals and intelligent systems.",

    "scikit-learn": "Learn to build and evaluate machine learning models.",

    "flask": "Learn Flask for backend development.",

    "django": "Learn Django for complete web applications.",

    "aws": "Learn cloud fundamentals including EC2, S3, and IAM.",

    "cloud computing": "Learn cloud infrastructure and deployment.",

    "docker": "Learn containers and application deployment.",

    "git": "Learn version control using Git.",

    "github": "Practice repositories, commits, and collaboration.",

    "mysql": "Learn relational database management using MySQL.",

    "excel": "Learn data analysis, formulas, and pivot tables."
}


# ---------------------------------------------
# FUNCTIONS
# ---------------------------------------------

def extract_resume_text(uploaded_file):

    reader = PdfReader(uploaded_file)

    resume_text = ""

    for page in reader.pages:

        text = page.extract_text()

        if text:
            resume_text += text + "\n"

    return resume_text


def find_skills(resume_text):

    resume_text = resume_text.lower()

    found_skills = []

    for skill in skills_database:

        if skill in resume_text:
            found_skills.append(skill)

    return sorted(set(found_skills))


def calculate_match(found_skills, required_skills):

    matched_skills = []

    for skill in required_skills:

        if skill in found_skills:
            matched_skills.append(skill)

    score = (
        len(matched_skills) / len(required_skills)
    ) * 100

    return round(score, 2)


def career_suggestions(found_skills):

    suggestions = []

    for career, required in job_skills.items():

        matches = 0

        for skill in required:

            if skill in found_skills:
                matches += 1

        if matches >= 2:
            suggestions.append(career)

    return suggestions


# ---------------------------------------------
# SIDEBAR
# ---------------------------------------------

with st.sidebar:

    st.title("📄 ResumeIQ")

    st.write("AI-Powered Resume & Skill Gap Analyzer")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "🏠 Home",
            "📤 Resume Analyzer",
            "ℹ️ About ResumeIQ"
        ]
    )

    st.divider()

    target_job = st.selectbox(
        "🎯 Select Target Career",
        list(job_skills.keys())
    )

    st.divider()

    st.caption("ResumeIQ Prototype 2026")

    st.caption("Developed by Avni Parashar")


# ---------------------------------------------
# HOME PAGE
# ---------------------------------------------

if page == "🏠 Home":

    st.markdown("""
    <div class="hero">
        <h1>ResumeIQ</h1>
        <p>Analyze. Improve. Achieve.</p>
        <p>AI-Powered Resume & Skill Gap Analyzer</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Your Career. Your Skills. Your Next Step.")

    st.write(
        "ResumeIQ helps students and job seekers analyze their skills "
        "and identify the gaps between their current profile and their "
        "target career."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown("""
        <div class="card">
            <h3>📄 Upload Resume</h3>
            <p>Upload your resume in PDF format.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="card">
            <h3>🔍 Analyze Skills</h3>
            <p>Identify skills mentioned in your resume.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:

        st.markdown("""
        <div class="card">
            <h3>🚀 Improve Career</h3>
            <p>Discover skill gaps and improvement areas.</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("How ResumeIQ Works")

    st.write("1️⃣ Upload your resume.")
    st.write("2️⃣ Select your target career.")
    st.write("3️⃣ ResumeIQ detects your skills.")
    st.write("4️⃣ Your skills are compared with job requirements.")
    st.write("5️⃣ Missing skills are identified.")
    st.write("6️⃣ You receive improvement recommendations.")

    st.divider()

    st.markdown("""
    <div class="footer">
        <h3>ResumeIQ</h3>
        <p>Analyze. Improve. Achieve.</p>
        <p>Developed by <b>Avni Parashar</b></p>
    </div>
    """, unsafe_allow_html=True)


# ---------------------------------------------
# RESUME ANALYZER PAGE
# ---------------------------------------------

elif page == "📤 Resume Analyzer":

    st.title("📤 Resume Analyzer")

    st.write(
        "Upload your resume and analyze your skills."
    )

    st.info(
        f"🎯 Target Career: {target_job}"
    )

    uploaded_file = st.file_uploader(
        "Upload Your Resume PDF",
        type=["pdf"]
    )

    if uploaded_file is not None:

        st.success("Resume uploaded successfully!")

        try:

            resume_text = extract_resume_text(
                uploaded_file
            )

            if resume_text.strip() == "":

                st.error(
                    "No readable text was found in this PDF."
                )

            else:

                if st.button("🔍 Analyze Resume"):

                    found_skills = find_skills(
                        resume_text
                    )

                    required_skills = job_skills[
                        target_job
                    ]

                    missing_skills = []

                    for skill in required_skills:

                        if skill not in found_skills:

                            missing_skills.append(
                                skill
                            )

                    match_percentage = calculate_match(
                        found_skills,
                        required_skills
                    )

                    st.divider()

                    st.header("📊 Resume Analysis Report")

                    col1, col2, col3 = st.columns(3)

                    with col1:

                        st.metric(
                            "Skills Detected",
                            len(found_skills)
                        )

                    with col2:

                        st.metric(
                            "Required Skills",
                            len(required_skills)
                        )

                    with col3:

                        st.metric(
                            "Job Match Score",
                            f"{match_percentage}%"
                        )

                    st.progress(
                        int(match_percentage)
                    )

                    st.divider()

                    st.subheader("✅ Skills Detected")

                    if found_skills:

                        for skill in found_skills:

                            st.success(
                                skill.title()
                            )

                    else:

                        st.warning(
                            "No matching skills were detected."
                        )

                    st.divider()

                    st.subheader(
                        f"🎯 Skills Required for {target_job}"
                    )

                    for skill in required_skills:

                        st.info(
                            skill.title()
                        )

                    st.divider()

                    st.subheader("⚠️ Missing Skills")

                    if missing_skills:

                        for skill in missing_skills:

                            st.error(
                                skill.title()
                            )

                    else:

                        st.success(
                            "No major skill gaps found!"
                        )

                    st.divider()

                    st.subheader(
                        "📚 Learning Recommendations"
                    )

                    if missing_skills:

                        for skill in missing_skills:

                            if skill in recommendations:

                                st.info(
                                    f"{skill.title()}: "
                                    f"{recommendations[skill]}"
                                )

                    else:

                        st.success(
                            "Keep building projects and improving "
                            "your existing skills."
                        )

                    st.divider()

                    st.subheader(
                        "🚀 Suggested Career Paths"
                    )

                    suggested_careers = career_suggestions(
                        found_skills
                    )

                    if suggested_careers:

                        for career in suggested_careers:

                            st.success(
                                career
                            )

                    else:

                        st.info(
                            "Add more skills to receive career suggestions."
                        )

                    st.divider()

                    st.subheader(
                        "📋 Detailed Skill Analysis"
                    )

                    skill_data = []

                    for skill in required_skills:

                        if skill in found_skills:

                            status = "Detected"

                        else:

                            status = "Missing"

                        skill_data.append(
                            {
                                "Skill": skill.title(),
                                "Status": status
                            }
                        )

                    df = pd.DataFrame(
                        skill_data
                    )

                    st.dataframe(
                        df,
                        use_container_width=True
                    )


                    # ---------------------------------------------
                    # DOWNLOAD REPORT
                    # ---------------------------------------------

                    report = f"""
RESUMEIQ - ANALYSIS REPORT

Developed By:
Avni Parashar

Target Career:
{target_job}

Job Match Score:
{match_percentage}%

Skills Detected:
{", ".join(found_skills) if found_skills else "None"}

Missing Skills:
{", ".join(missing_skills) if missing_skills else "None"}

Suggested Careers:
{", ".join(suggested_careers) if suggested_careers else "None"}

Analyze. Improve. Achieve.
"""

                    st.download_button(
                        "📥 Download Analysis Report",
                        data=report,
                        file_name="ResumeIQ_Report.txt",
                        mime="text/plain"
                    )

        except Exception as e:

            st.error(
                "Error while reading the PDF."
            )

            st.code(
                str(e)
            )


# ---------------------------------------------
# ABOUT PAGE
# ---------------------------------------------

elif page == "ℹ️ About ResumeIQ":

    st.title("ℹ️ About ResumeIQ")

    st.markdown("""
    <div class="card">

        <h3>AI-Powered Resume & Skill Gap Analyzer</h3>

        <p>
        ResumeIQ is designed to help students and job seekers
        understand their current skills, identify skill gaps,
        and improve their career readiness.
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.subheader("What ResumeIQ Does")

    features = [

        "📄 Extracts readable text from PDF resumes",

        "🔍 Identifies technical skills",

        "🎯 Compares skills with career requirements",

        "⚠️ Identifies missing skills",

        "📊 Calculates a career match score",

        "📚 Provides learning recommendations",

        "🚀 Suggests suitable career paths",

        "📥 Generates a downloadable report"
    ]

    for feature in features:

        st.success(feature)

    st.divider()

    st.markdown("""
    <div class="card">

        <h3>Developed By</h3>

        <p style="font-size:20px;">

            <b>Avni Parashar</b>

            <br>

            Developer & Project Creator

        </p>

        <p>
        ResumeIQ was designed and developed as an academic
        and hackathon project.
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("""
    <div class="footer">

        <h2>ResumeIQ</h2>

        <p>Analyze. Improve. Achieve.</p>

        <p>
        Developed by <b>Avni Parashar</b>
        </p>

        <p>
        © 2026 ResumeIQ
        </p>

    </div>
    """, unsafe_allow_html=True)
```
