import streamlit as st
from pypdf import PdfReader
import pandas as pd
import re
from datetime import datetime


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="ResumeIQ",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# PROFESSIONAL UI DESIGN
# ============================================================

st.markdown("""
<style>

/* --------------------------------------------------------- */
/* MAIN BACKGROUND */
/* --------------------------------------------------------- */

.stApp {
    background: linear-gradient(
        135deg,
        #EAF6ED,
        #F6FFF8
    );
}


/* --------------------------------------------------------- */
/* SIDEBAR */
/* --------------------------------------------------------- */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #063B2B,
        #0B563D
    );
}

[data-testid="stSidebar"] * {
    color: white;
}

[data-testid="stSidebar"] .stRadio label {
    font-size: 16px;
}


/* --------------------------------------------------------- */
/* MAIN HEADINGS */
/* --------------------------------------------------------- */

h1 {
    color: #0B3D2E !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #145A3A !important;
}


/* --------------------------------------------------------- */
/* BUTTONS */
/* --------------------------------------------------------- */

.stButton > button {
    background: linear-gradient(
        135deg,
        #0B563D,
        #1F7A52
    );

    color: white;
    border: 2px solid #000000;
    border-radius: 10px;

    font-size: 16px;
    font-weight: bold;

    width: 100%;
    height: 48px;

    box-shadow:
        0px 5px 10px
        rgba(0, 0, 0, 0.20);

    transition: all 0.3s ease;
}

.stButton > button:hover {

    background: #000000;

    color: white;

    transform: translateY(-2px);

    box-shadow:
        0px 8px 15px
        rgba(0, 0, 0, 0.30);
}


/* --------------------------------------------------------- */
/* METRIC CARDS */
/* --------------------------------------------------------- */

[data-testid="stMetric"] {

    background-color: white;

    border: 2px solid #000000;

    border-radius: 15px;

    padding: 18px;

    box-shadow:
        0px 6px 12px
        rgba(0, 0, 0, 0.15);
}


/* --------------------------------------------------------- */
/* PROFESSIONAL CARD */
/* --------------------------------------------------------- */

.card {

    background: white;

    border: 2px solid #000000;

    border-radius: 15px;

    padding: 25px;

    margin-top: 10px;

    margin-bottom: 20px;

    box-shadow:
        0px 8px 18px
        rgba(0, 0, 0, 0.15);

}


/* --------------------------------------------------------- */
/* HERO SECTION */
/* --------------------------------------------------------- */

.hero {

    background: linear-gradient(
        135deg,
        #063B2B,
        #1F7A52
    );

    border: 2px solid #000000;

    border-radius: 18px;

    padding: 40px;

    color: white;

    text-align: center;

    margin-bottom: 25px;

    box-shadow:
        0px 10px 25px
        rgba(0, 0, 0, 0.25);

}

.hero h1 {

    color: white !important;

    font-size: 48px !important;

    margin-bottom: 5px;

}

.hero p {

    font-size: 22px;

    color: #EAF6ED;

}


/* --------------------------------------------------------- */
/* TAGLINE */
/* --------------------------------------------------------- */

.tagline {

    font-size: 20px;

    font-weight: 600;

    letter-spacing: 2px;

    color: #DDF5E4;

}


/* --------------------------------------------------------- */
/* SECTION BOX */
/* --------------------------------------------------------- */

.section-box {

    background-color: white;

    border-left: 6px solid #0B563D;

    border-top: 2px solid #000000;

    border-right: 2px solid #000000;

    border-bottom: 2px solid #000000;

    border-radius: 12px;

    padding: 20px;

    margin-bottom: 20px;

}


/* --------------------------------------------------------- */
/* SUCCESS / WARNING / INFO */
/* --------------------------------------------------------- */

[data-testid="stAlert"] {

    border-radius: 10px;

}


/* --------------------------------------------------------- */
/* DOWNLOAD BUTTON */
/* --------------------------------------------------------- */

.stDownloadButton > button {

    background: #0B563D;

    color: white;

    border: 2px solid black;

    border-radius: 10px;

    font-weight: bold;

    width: 100%;

    height: 48px;

}


/* --------------------------------------------------------- */
/* DIVIDERS */
/* --------------------------------------------------------- */

hr {

    border: none;

    height: 2px;

    background: #000000;

    opacity: 0.15;

}


/* --------------------------------------------------------- */
/* FILE UPLOADER */
/* --------------------------------------------------------- */

[data-testid="stFileUploader"] {

    background: white;

    border: 2px dashed #0B563D;

    border-radius: 12px;

    padding: 15px;

}

</style>
""", unsafe_allow_html=True)


# ============================================================
# SESSION STATE
# ============================================================

if "analysis_done" not in st.session_state:
    st.session_state.analysis_done = False

if "analysis_data" not in st.session_state:
    st.session_state.analysis_data = {}

if "report_history" not in st.session_state:
    st.session_state.report_history = []


# ============================================================
# SKILLS DATABASE
# ============================================================

skills_database = [

    "python",
    "c",
    "c++",
    "java",

    "html",
    "css",
    "javascript",
    "react",
    "node.js",

    "sql",
    "mysql",
    "mongodb",

    "machine learning",
    "deep learning",
    "artificial intelligence",

    "data analysis",
    "data science",
    "pandas",
    "numpy",

    "excel",
    "power bi",
    "tableau",
    "statistics",

    "streamlit",
    "flask",
    "django",
    "fastapi",

    "aws",
    "azure",
    "google cloud",
    "cloud computing",

    "docker",
    "kubernetes",
    "devops",

    "git",
    "github",

    "linux",
    "rest api",
    "api",

    "tensorflow",
    "pytorch",

    "cybersecurity",
    "networking",

    "data structures",
    "algorithms"
]


# ============================================================
# CAREER SKILLS DATABASE
# ============================================================

job_skills = {

    "Python Developer": [
        "python",
        "sql",
        "git",
        "github",
        "data structures"
    ],

    "Web Developer": [
        "html",
        "css",
        "javascript",
        "react",
        "git",
        "github"
    ],

    "Full Stack Developer": [
        "html",
        "css",
        "javascript",
        "react",
        "node.js",
        "sql",
        "mongodb",
        "git"
    ],

    "Software Developer": [
        "c++",
        "java",
        "python",
        "data structures",
        "algorithms",
        "git"
    ],

    "Backend Developer": [
        "python",
        "sql",
        "mysql",
        "mongodb",
        "flask",
        "django",
        "fastapi",
        "rest api",
        "git"
    ],

    "Data Analyst": [
        "python",
        "sql",
        "pandas",
        "numpy",
        "excel",
        "statistics",
        "power bi"
    ],

    "Data Scientist": [
        "python",
        "machine learning",
        "statistics",
        "pandas",
        "numpy",
        "sql",
        "data science"
    ],

    "Machine Learning Engineer": [
        "python",
        "machine learning",
        "pandas",
        "numpy",
        "statistics",
        "tensorflow",
        "pytorch"
    ],

    "AI Engineer": [
        "python",
        "machine learning",
        "artificial intelligence",
        "deep learning",
        "tensorflow",
        "pytorch"
    ],

    "Cloud Engineer": [
        "python",
        "aws",
        "azure",
        "cloud computing",
        "docker",
        "kubernetes",
        "linux"
    ],

    "DevOps Engineer": [
        "linux",
        "docker",
        "kubernetes",
        "devops",
        "aws",
        "git",
        "github"
    ],

    "Cybersecurity Analyst": [
        "cybersecurity",
        "networking",
        "linux",
        "python"
    ]
}


# ============================================================
# LEARNING RECOMMENDATIONS
# ============================================================

recommendations = {

    "python": "Practice Python fundamentals, functions, OOP, and problem solving.",

    "c": "Practice C programming fundamentals, arrays, functions, and pointers.",

    "c++": "Learn OOP, STL, data structures, and problem solving.",

    "java": "Learn Java fundamentals, OOP, collections, and backend concepts.",

    "html": "Learn HTML to build the structure of web pages.",

    "css": "Practice Flexbox, Grid, responsive design, and modern layouts.",

    "javascript": "Learn JavaScript fundamentals, DOM manipulation, and ES6 concepts.",

    "react": "Build interactive frontend projects using React.",

    "node.js": "Learn backend development and API creation using Node.js.",

    "sql": "Practice SQL queries, joins, normalization, and database concepts.",

    "mysql": "Learn relational database design and MySQL queries.",

    "mongodb": "Learn NoSQL concepts and CRUD operations.",

    "machine learning": "Start with regression, classification, clustering, and model evaluation.",

    "deep learning": "Learn neural networks, CNNs, and deep learning concepts.",

    "artificial intelligence": "Study AI fundamentals and practical applications.",

    "pandas": "Practice data cleaning and analysis using Pandas.",

    "numpy": "Learn numerical computing and array operations using NumPy.",

    "statistics": "Learn probability, distributions, and data interpretation.",

    "excel": "Learn formulas, pivot tables, charts, and data analysis.",

    "power bi": "Build dashboards and interactive data visualizations.",

    "tableau": "Create professional dashboards and visual reports.",

    "streamlit": "Build interactive Python web applications.",

    "flask": "Learn backend development and REST APIs.",

    "django": "Learn full-stack development using Django.",

    "fastapi": "Learn modern API development.",

    "aws": "Learn AWS services such as EC2, S3, and IAM.",

    "azure": "Learn Microsoft Azure cloud services.",

    "google cloud": "Learn Google Cloud Platform services.",

    "cloud computing": "Understand cloud services and deployment models.",

    "docker": "Learn containerization and deployment using Docker.",

    "kubernetes": "Learn container orchestration and deployment.",

    "devops": "Learn CI/CD, automation, and cloud deployment.",

    "git": "Practice version control, commits, and branches.",

    "github": "Learn repository management and collaboration.",

    "linux": "Learn Linux commands, permissions, and shell basics.",

    "rest api": "Learn REST principles, HTTP methods, and APIs.",

    "data structures": "Practice arrays, linked lists, stacks, queues, trees, and graphs.",

    "algorithms": "Practice searching, sorting, recursion, and problem solving.",

    "tensorflow": "Build and train deep learning models.",

    "pytorch": "Learn neural networks and deep learning with PyTorch.",

    "cybersecurity": "Learn security fundamentals and vulnerabilities.",

    "networking": "Learn networking protocols and fundamentals."
}


# ============================================================
# RESUME SECTIONS
# ============================================================

resume_sections = {

    "Education": [
        "education",
        "university",
        "college",
        "school",
        "b.tech",
        "btech",
        "bachelor",
        "master",
        "degree"
    ],

    "Skills": [
        "skills",
        "technical skills",
        "programming skills",
        "technologies"
    ],

    "Projects": [
        "projects",
        "project",
        "academic project",
        "personal project"
    ],

    "Experience": [
        "experience",
        "work experience",
        "internship",
        "intern",
        "employment"
    ],

    "Certifications": [
        "certification",
        "certifications",
        "certificate",
        "certificates"
    ],

    "Achievements": [
        "achievement",
        "achievements",
        "award",
        "awards",
        "accomplishment"
    ]
}


# ============================================================
# FUNCTIONS
# ============================================================

def extract_skills(text):

    text = text.lower()

    found_skills = []

    for skill in skills_database:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):

            found_skills.append(skill)

    return list(dict.fromkeys(found_skills))


def extract_pdf_text(uploaded_file):

    reader = PdfReader(uploaded_file)

    resume_text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:

            resume_text += page_text + "\n"

    return resume_text


def calculate_readiness(matched_skills, required_skills):

    if len(required_skills) == 0:

        return 0

    score = (
        len(matched_skills) /
        len(required_skills)
    ) * 100

    return round(score, 1)


def analyze_resume_sections(resume_text):

    text = resume_text.lower()

    present_sections = []
    missing_sections = []

    for section, keywords in resume_sections.items():

        found = False

        for keyword in keywords:

            if keyword in text:

                found = True
                break

        if found:

            present_sections.append(section)

        else:

            missing_sections.append(section)

    return present_sections, missing_sections


def calculate_resume_score(
    resume_text,
    found_skills,
    matched_skills,
    present_sections
):

    score = 0

    if len(resume_text) >= 1500:
        score += 20

    elif len(resume_text) >= 800:
        score += 15

    elif len(resume_text) >= 400:
        score += 10

    else:
        score += 5


    if len(found_skills) >= 12:
        score += 25

    elif len(found_skills) >= 8:
        score += 20

    elif len(found_skills) >= 5:
        score += 15

    else:
        score += 10


    if len(matched_skills) >= 7:
        score += 30

    elif len(matched_skills) >= 5:
        score += 25

    elif len(matched_skills) >= 3:
        score += 20

    else:
        score += 10


    section_score = (
        len(present_sections) /
        len(resume_sections)
    ) * 25

    score += section_score

    return min(round(score), 100)


def get_performance_level(score):

    if score >= 80:

        return (
            "Excellent",
            "Your resume has strong skill coverage and good career alignment."
        )

    elif score >= 60:

        return (
            "Good",
            "Your resume has a good foundation but can be improved further."
        )

    elif score >= 40:

        return (
            "Needs Improvement",
            "Your resume needs stronger skills and more complete sections."
        )

    else:

        return (
            "Needs Major Improvement",
            "Focus on skills, projects, and important resume sections."
        )


def get_best_career(found_skills):

    best_career = "No Match Found"

    best_score = 0

    for career, required_skills in job_skills.items():

        matched = [

            skill for skill in required_skills

            if skill in found_skills
        ]

        score = calculate_readiness(
            matched,
            required_skills
        )

        if score > best_score:

            best_score = score

            best_career = career

    return best_career, best_score


def get_resume_improvements(data):

    suggestions = []

    for section in data["missing_sections"]:

        suggestions.append(
            "Add a " +
            section +
            " section to improve the completeness of your resume."
        )

    if len(data["missing_skills"]) > 0:

        suggestions.append(
            "Develop the missing skills required for your selected career."
        )

    if data["resume_score"] < 60:

        suggestions.append(
            "Add more technical skills, projects, and measurable achievements."
        )

    if data["career_readiness"] < 50:

        suggestions.append(
            "Follow the learning roadmap and build practical projects."
        )

    if not suggestions:

        suggestions.append(
            "Your resume is well structured. Focus on advanced projects and practical experience."
        )

    return suggestions


def create_report(data):

    report = f"""

=================================================
              RESUMEIQ ANALYSIS REPORT
=================================================

Analyze. Improve. Achieve.

Analysis Date:
{data["date"]}

Target Career:
{data["career"]}

Resume Score:
{data["resume_score"]}/100

Performance:
{data["performance_level"]}

Career Readiness:
{data["career_readiness"]}%

Best Career Match:
{data["best_career"]}

Best Career Match Score:
{data["best_career_score"]}%

=================================================
SKILLS DETECTED
=================================================

{", ".join(data["found_skills"])}

=================================================
MATCHED SKILLS
=================================================

{", ".join(data["matched_skills"])}

=================================================
MISSING SKILLS
=================================================

{", ".join(data["missing_skills"])}

=================================================
SECTIONS PRESENT
=================================================

{", ".join(data["present_sections"])}

=================================================
SECTIONS TO IMPROVE
=================================================

{", ".join(data["missing_sections"])}

=================================================
"""

    return report


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        """
        <h1 style="color:white; text-align:center;">
        ResumeIQ
        </h1>

        <p style="
        text-align:center;
        color:#DDF5E4;
        font-size:16px;
        ">
        Analyze. Improve. Achieve.
        </p>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    page = st.radio(

        "Navigation",

        [
            "Dashboard",
            "Resume Analyzer",
            "Job Description Matcher",
            "Resume Improvement",
            "AI Resume Feedback",
            "My Reports",
            "Learning Roadmap",
            "Career Suggestions",
            "About ResumeIQ"
        ]
    )

    st.divider()

    st.caption(
        "AI-Powered Resume & Skill Gap Analyzer"
    )


# ============================================================
# DASHBOARD
# ============================================================

if page == "Dashboard":

    st.markdown(
        """
        <div class="hero">

        <h1>ResumeIQ</h1>

        <p class="tagline">
        Analyze. Improve. Achieve.
        </p>

        <p>
        Your AI-Powered Resume & Career Intelligence Platform
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

    if not st.session_state.analysis_done:

        st.markdown(
            """
            <div class="card">

            <h3>Welcome to ResumeIQ</h3>

            <p>
            Upload your resume and discover your technical skills,
            identify missing skills, analyze your resume structure,
            and find career paths that match your profile.
            </p>

            </div>
            """,
            unsafe_allow_html=True
        )

        st.info(
            "Start by opening Resume Analyzer from the navigation menu."
        )

    else:

        data = st.session_state.analysis_data

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            st.metric(
                "Resume Score",
                str(data["resume_score"]) + "/100"
            )

        with col2:

            st.metric(
                "Performance",
                data["performance_level"]
            )

        with col3:

            st.metric(
                "Career Readiness",
                str(data["career_readiness"]) + "%"
            )

        with col4:

            st.metric(
                "Skills Detected",
                len(data["found_skills"])
            )

        st.divider()

        st.subheader("Skill Gap Overview")

        chart_data = pd.DataFrame({

            "Category": [
                "Matched Skills",
                "Missing Skills"
            ],

            "Count": [

                len(data["matched_skills"]),

                len(data["missing_skills"])
            ]
        })

        st.bar_chart(
            chart_data.set_index(
                "Category"
            )
        )

        st.divider()

        st.subheader("Best Career Match")

        st.success(
            data["best_career"]
        )

        st.progress(
            int(data["best_career_score"])
        )


# ============================================================
# RESUME ANALYZER
# ============================================================

elif page == "Resume Analyzer":

    st.markdown(
        """
        <div class="card">

        <h2>Resume Analyzer</h2>

        <p>
        Upload your resume PDF and select the career you want to analyze.
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

    selected_career = st.selectbox(
        "Select Target Career",
        list(job_skills.keys())
    )

    uploaded_file = st.file_uploader(
        "Upload Resume PDF",
        type=["pdf"]
    )

    if st.button("Analyze Resume"):

        if uploaded_file is None:

            st.error(
                "Please upload a resume PDF first."
            )

        else:

            try:

                resume_text = extract_pdf_text(
                    uploaded_file
                )

                if not resume_text.strip():

                    st.error(
                        "No readable text was found."
                    )

                else:

                    found_skills = extract_skills(
                        resume_text
                    )

                    required_skills = job_skills[
                        selected_career
                    ]

                    matched_skills = [

                        skill

                        for skill in required_skills

                        if skill in found_skills
                    ]

                    missing_skills = [

                        skill

                        for skill in required_skills

                        if skill not in found_skills
                    ]

                    present_sections, missing_sections = (
                        analyze_resume_sections(
                            resume_text
                        )
                    )

                    resume_score = calculate_resume_score(

                        resume_text,

                        found_skills,

                        matched_skills,

                        present_sections
                    )

                    performance_level, performance_message = (
                        get_performance_level(
                            resume_score
                        )
                    )

                    career_readiness = (
                        calculate_readiness(

                            matched_skills,

                            required_skills
                        )
                    )

                    best_career, best_career_score = (
                        get_best_career(
                            found_skills
                        )
                    )

                    data = {

                        "career": selected_career,

                        "date": datetime.now().strftime(
                            "%d %B %Y, %I:%M %p"
                        ),

                        "resume_score": resume_score,

                        "performance_level": performance_level,

                        "performance_message": performance_message,

                        "career_readiness": career_readiness,

                        "found_skills": found_skills,

                        "matched_skills": matched_skills,

                        "missing_skills": missing_skills,

                        "present_sections": present_sections,

                        "missing_sections": missing_sections,

                        "best_career": best_career,

                        "best_career_score": best_career_score
                    }

                    st.session_state.analysis_data = data

                    st.session_state.analysis_done = True

                    st.session_state.report_history.append(
                        data
                    )

                    st.success(
                        "Resume analyzed successfully!"
                    )

            except Exception as error:

                st.error(
                    "Error: " +
                    str(error)
                )


    if st.session_state.analysis_done:

        data = st.session_state.analysis_data

        st.divider()

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            st.metric(
                "Resume Score",
                str(data["resume_score"]) + "/100"
            )

        with col2:

            st.metric(
                "Readiness",
                str(data["career_readiness"]) + "%"
            )

        with col3:

            st.metric(
                "Matched Skills",
                len(data["matched_skills"])
            )

        with col4:

            st.metric(
                "Missing Skills",
                len(data["missing_skills"])
            )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Matched Skills")

            for skill in data["matched_skills"]:

                st.success(
                    skill.title()
                )

        with col2:

            st.subheader("Skills to Improve")

            for skill in data["missing_skills"]:

                st.warning(
                    skill.title()
                )

        st.divider()

        st.subheader(
            "Resume Section Analysis"
        )

        col1, col2 = st.columns(2)

        with col1:

            st.write("Sections Present")

            for section in data["present_sections"]:

                st.success(
                    section
                )

        with col2:

            st.write("Sections Missing")

            for section in data["missing_sections"]:

                st.warning(
                    section
                )

        report = create_report(
            data
        )

        st.download_button(

            "Download Resume Report",

            report,

            "ResumeIQ_Report.txt",

            "text/plain"
        )


# ============================================================
# JOB DESCRIPTION MATCHER
# ============================================================

elif page == "Job Description Matcher":

    st.title(
        "Job Description Matcher"
    )

    if not st.session_state.analysis_done:

        st.warning(
            "Please analyze your resume first."
        )

    else:

        job_description = st.text_area(
            "Paste Job Description",
            height=250
        )

        if st.button(
            "Match Resume With Job"
        ):

            job_required_skills = extract_skills(
                job_description
            )

            resume_skills = (
                st.session_state.analysis_data[
                    "found_skills"
                ]
            )

            matched = [

                skill

                for skill in job_required_skills

                if skill in resume_skills
            ]

            missing = [

                skill

                for skill in job_required_skills

                if skill not in resume_skills
            ]

            match_score = calculate_readiness(
                matched,
                job_required_skills
            )

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Required Skills",
                    len(job_required_skills)
                )

            with col2:

                st.metric(
                    "Matched",
                    len(matched)
                )

            with col3:

                st.metric(
                    "Match Score",
                    str(match_score) + "%"
                )

            st.progress(
                int(match_score)
            )

            st.divider()

            col1, col2 = st.columns(2)

            with col1:

                st.subheader(
                    "Matched Skills"
                )

                for skill in matched:

                    st.success(
                        skill.title()
                    )

            with col2:

                st.subheader(
                    "Missing Skills"
                )

                for skill in missing:

                    st.warning(
                        skill.title()
                    )


# ============================================================
# RESUME IMPROVEMENT
# ============================================================

elif page == "Resume Improvement":

    st.title(
        "Resume Improvement Suggestions"
    )

    if not st.session_state.analysis_done:

        st.warning(
            "Analyze your resume first."
        )

    else:

        suggestions = get_resume_improvements(
            st.session_state.analysis_data
        )

        for number, suggestion in enumerate(
            suggestions,
            start=1
        ):

            st.info(
                str(number) +
                ". " +
                suggestion
            )


# ============================================================
# AI RESUME FEEDBACK
# ============================================================

elif page == "AI Resume Feedback":

    st.title(
        "AI Resume Feedback"
    )

    if not st.session_state.analysis_done:

        st.warning(
            "Analyze your resume first."
        )

    else:

        data = st.session_state.analysis_data

        st.metric(
            "Performance",
            data["performance_level"]
        )

        st.progress(
            data["resume_score"]
        )

        st.info(
            data["performance_message"]
        )

        st.divider()

        suggestions = get_resume_improvements(
            data
        )

        for suggestion in suggestions:

            st.warning(
                suggestion
            )


# ============================================================
# MY REPORTS
# ============================================================

elif page == "My Reports":

    st.title(
        "My Reports"
    )

    if not st.session_state.report_history:

        st.info(
            "No reports available."
        )

    else:

        for index, data in enumerate(

            reversed(
                st.session_state.report_history
            ),

            start=1
        ):

            st.subheader(
                "Report " +
                str(index)
            )

            st.write(
                "Career: " +
                data["career"]
            )

            st.write(
                "Score: " +
                str(
                    data["resume_score"]
                ) +
                "/100"
            )

            report = create_report(
                data
            )

            st.download_button(

                "Download Report " +
                str(index),

                report,

                "ResumeIQ_Report_" +
                str(index) +
                ".txt",

                key=
                "report_" +
                str(index)
            )

            st.divider()


# ============================================================
# LEARNING ROADMAP
# ============================================================

elif page == "Learning Roadmap":

    st.title(
        "Personalized Learning Roadmap"
    )

    if not st.session_state.analysis_done:

        st.warning(
            "Analyze your resume first."
        )

    else:

        data = st.session_state.analysis_data

        for number, skill in enumerate(

            data["missing_skills"],

            start=1
        ):

            st.subheader(
                "Step " +
                str(number) +
                ": Learn " +
                skill.title()
            )

            st.write(
                recommendations.get(
                    skill,
                    "Practice this skill through projects."
                )
            )

            st.divider()


# ============================================================
# CAREER SUGGESTIONS
# ============================================================

elif page == "Career Suggestions":

    st.title(
        "Career Suggestions"
    )

    if not st.session_state.analysis_done:

        st.warning(
            "Analyze your resume first."
        )

    else:

        found_skills = (
            st.session_state.analysis_data[
                "found_skills"
            ]
        )

        career_scores = {}

        for career, required_skills in job_skills.items():

            matched = [

                skill

                for skill in required_skills

                if skill in found_skills
            ]

            score = calculate_readiness(
                matched,
                required_skills
            )

            career_scores[
                career
            ] = score

        sorted_careers = sorted(

            career_scores.items(),

            key=lambda item: item[1],

            reverse=True
        )

        for career, score in sorted_careers:

            st.subheader(
                career
            )

            st.progress(
                int(score)
            )

            st.write(
                "Career Match: " +
                str(score) +
                "%"
            )

            st.divider()


# ============================================================
# ABOUT RESUMEIQ
# ============================================================

elif page == "About ResumeIQ":

    st.markdown(
        """
        <div class="hero">

        <h1>About ResumeIQ</h1>

        <p class="tagline">
        Analyze. Improve. Achieve.
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="card">

        <h3>AI-Powered Resume & Skill Gap Analyzer</h3>

        <p>
        ResumeIQ helps students and job seekers analyze their resumes,
        identify technical skills, discover skill gaps, evaluate career
        readiness, and explore suitable career paths.
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.subheader(
        "Key Features"
    )

    features = [

        "PDF Resume Upload",

        "Resume Text Extraction",

        "Technical Skill Detection",

        "Career Skill Matching",

        "Skill Gap Analysis",

        "Resume Score",

        "Career Readiness Analysis",

        "Resume Section Analysis",

        "Job Description Matching",

        "Resume Improvement Suggestions",

        "Learning Roadmap",

        "Career Suggestions",

        "Downloadable Reports"
    ]

    for feature in features:

        st.success(
            feature
        )