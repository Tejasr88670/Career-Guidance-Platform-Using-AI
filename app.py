import os
import pickle
from pathlib import Path
import numpy as np
import pandas as pd
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    session,
    url_for,
    flash,
)
from werkzeug.security import (
    generate_password_hash,
    check_password_hash,
)

import database

# -------------------------------------------------
# APPLICATION CONFIGURATION
# -------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates"),
    static_folder=str(BASE_DIR / "static"),
)

app.secret_key = os.environ.get(
    "FLASK_SECRET_KEY",
    "career-ai-secret-key-production-safe-2026"
)

# Initialize database schema (MySQL or SQLite fallback)
database.init_db()


# -------------------------------------------------
# LOAD MACHINE LEARNING MODEL
# -------------------------------------------------

MODEL_PATH = BASE_DIR / "career_model.pkl"

with open(MODEL_PATH, "rb") as model_file:
    model = pickle.load(model_file)

FEATURE_NAMES = [
    "programming",
    "mathematics",
    "communication",
    "ai_interest",
    "data_analysis",
    "creativity",
    "problem_solving",
]


# -------------------------------------------------
# DYNAMIC CAREER SKILLS & ACTION ROADMAPS
# -------------------------------------------------

CAREER_INFO = {
    "Data Scientist": {
        "skills": [
            {"icon": "🐍", "name": "Python & Data Science Stack", "desc": "Master Pandas, NumPy, and Scikit-learn for end-to-end data processing."},
            {"icon": "📊", "name": "Statistical Modeling & Probability", "desc": "Understand distributions, hypothesis testing, and quantitative reasoning."},
            {"icon": "🤖", "name": "Machine Learning Algorithms", "desc": "Build predictive regression, classification, and clustering models."},
            {"icon": "🗄️", "name": "Advanced SQL & Data Warehousing", "desc": "Query large-scale relational datasets and write optimized queries."},
            {"icon": "📈", "name": "Data Visualization & Storytelling", "desc": "Communicate complex insights using Matplotlib, Seaborn, and Power BI."}
        ],
        "steps": [
            {"title": "Master Core Data Science Tools", "desc": "Deepen your expertise in Python, Pandas, and exploratory data analysis."},
            {"title": "Build Real-World Portfolio Projects", "desc": "Analyze real Kaggle datasets and publish documented Jupyter notebooks on GitHub."},
            {"title": "Study Statistical Foundations", "desc": "Strengthen your understanding of inferential statistics and experimental design."},
            {"title": "Prepare for Data Science Interviews", "desc": "Practice SQL queries, ML case studies, and presentation of insights."}
        ]
    },
    "Machine Learning Engineer": {
        "skills": [
            {"icon": "🤖", "name": "Deep Learning & Neural Networks", "desc": "Build neural architectures with PyTorch and TensorFlow."},
            {"icon": "⚙️", "name": "MLOps & Model Deployment", "desc": "Containerize models with Docker and deploy via FastAPI or cloud endpoints."},
            {"icon": "⚡", "name": "Data Pipelines & Feature Stores", "desc": "Construct automated ETL pipelines for training and streaming inference."},
            {"icon": "💻", "name": "Software Engineering Best Practices", "desc": "Write modular, tested, and version-controlled production code."},
            {"icon": "☁️", "name": "Cloud AI Services", "desc": "Leverage AWS SageMaker, GCP Vertex AI, or Azure ML for distributed training."}
        ],
        "steps": [
            {"title": "Master PyTorch or TensorFlow", "desc": "Implement modern deep learning architectures from scratch."},
            {"title": "Learn Deployment & Serving", "desc": "Serve ML models with REST APIs and deploy them with Docker."},
            {"title": "Contribute to Open Source / Kaggle", "desc": "Compete in competitive ML challenges and share reproducible solutions."},
            {"title": "Study Systems & Model Optimization", "desc": "Learn quantization, ONNX runtime, and latency minimization."}
        ]
    },
    "AI Engineer": {
        "skills": [
            {"icon": "🧠", "name": "Generative AI & LLMs", "desc": "Implement RAG systems, prompt engineering, and fine-tune open models."},
            {"icon": "🔗", "name": "LangChain & Vector Databases", "desc": "Integrate vector stores like ChromaDB/Pinecone with modern AI frameworks."},
            {"icon": "🐍", "name": "Python & API Integration", "desc": "Integrate frontier model APIs (Gemini, Claude, OpenAI) into applications."},
            {"icon": "🧩", "name": "Algorithmic Problem Solving", "desc": "Design intelligent agents and heuristic search algorithms."},
            {"icon": "🛡️", "name": "AI Safety & Evaluation", "desc": "Evaluate hallucination, bias, latency, and guardrails in AI systems."}
        ],
        "steps": [
            {"title": "Explore Modern Generative AI", "desc": "Build autonomous agents and Retrieval-Augmented Generation (RAG) pipelines."},
            {"title": "Build Full-Stack AI Apps", "desc": "Create interactive AI tools using Python, LangChain, and modern web frameworks."},
            {"title": "Study Fine-Tuning Techniques", "desc": "Learn LoRA and parameter-efficient fine-tuning on domain-specific datasets."},
            {"title": "Follow AI Research Developments", "desc": "Read recent research on multimodal intelligence and agentic workflows."}
        ]
    },
    "Software Developer": {
        "skills": [
            {"icon": "💻", "name": "Data Structures & Algorithms", "desc": "Master trees, graphs, dynamic programming, and complexity analysis."},
            {"icon": "🌐", "name": "Full-Stack Web Development", "desc": "Build responsive frontends and resilient backend REST APIs."},
            {"icon": "🗃️", "name": "Database Architecture", "desc": "Design normalized relational schemas and optimize database transactions."},
            {"icon": "🔄", "name": "Git & CI/CD Pipelines", "desc": "Collaborate with Git, GitHub pull requests, and automated testing."},
            {"icon": "🏛️", "name": "System Design & Architecture", "desc": "Design scalable, fault-tolerant distributed web architectures."}
        ],
        "steps": [
            {"title": "Strengthen Coding Foundations", "desc": "Practice LeetCode / HackerRank problems regularly to sharpen problem-solving."},
            {"title": "Build a Full-Stack Application", "desc": "Develop and deploy an end-to-end web app with auth, database, and APIs."},
            {"title": "Learn Git & Team Collaboration", "desc": "Contribute to open source and follow clean code and testing standards."},
            {"title": "Prepare for Technical Interviews", "desc": "Review data structures, algorithms, and system design fundamentals."}
        ]
    },
    "Data Analyst": {
        "skills": [
            {"icon": "🗄️", "name": "SQL & Relational Databases", "desc": "Write complex joins, window functions, and aggregation queries."},
            {"icon": "📊", "name": "Power BI & Tableau", "desc": "Design interactive executive dashboards and business KPI trackers."},
            {"icon": "📑", "name": "Advanced Excel & Spreadsheets", "desc": "Utilize pivot tables, VLOOKUP/XLOOKUP, and business modeling formulas."},
            {"icon": "🐍", "name": "Python for Data Cleaning", "desc": "Clean messy real-world data and handle missing values with Pandas."},
            {"icon": "🗣️", "name": "Business Storytelling & Reporting", "desc": "Translate complex data findings into actionable business strategy."}
        ],
        "steps": [
            {"title": "Master Advanced SQL Queries", "desc": "Practice complex aggregations, subqueries, and window functions."},
            {"title": "Create Business Dashboards", "desc": "Build dynamic dashboards in Power BI or Tableau demonstrating ROI insights."},
            {"title": "Analyze Real-World Case Studies", "desc": "Work on sales, marketing, and operational datasets from public sources."},
            {"title": "Develop Presentation Skills", "desc": "Practice presenting data-driven recommendations to non-technical stakeholders."}
        ]
    },
    "UI UX Designer": {
        "skills": [
            {"icon": "🎨", "name": "Figma & UI Prototyping", "desc": "Create high-fidelity interactive wireframes, prototypes, and design systems."},
            {"icon": "👥", "name": "User Research & Personas", "desc": "Conduct usability interviews, empathy mapping, and user journey flows."},
            {"icon": "📐", "name": "Visual Design & Typography", "desc": "Master color theory, spacing, typography scales, and accessibility (WCAG)."},
            {"icon": "🧪", "name": "Usability Testing & Feedback", "desc": "Run A/B testing and heuristic evaluations to improve product experiences."},
            {"icon": "🧩", "name": "Information Architecture", "desc": "Structure complex navigation and workflows intuitively for users."}
        ],
        "steps": [
            {"title": "Master Figma & Design Tools", "desc": "Learn auto-layout, component variants, and interactive prototyping."},
            {"title": "Conduct an End-to-End UX Case Study", "desc": "Solve a genuine user problem from initial research to polished mockups."},
            {"title": "Build an Online Design Portfolio", "desc": "Showcase your design thinking and case studies on Behance, Dribbble, or a personal site."},
            {"title": "Learn Frontend Basics", "desc": "Understand HTML/CSS fundamentals to collaborate effectively with engineers."}
        ]
    },
    "Cybersecurity Analyst": {
        "skills": [
            {"icon": "🔒", "name": "Network Security & Protocols", "desc": "Understand TCP/IP, DNS, VPNs, firewalls, and traffic packet analysis with Wireshark."},
            {"icon": "🛡️", "name": "Threat Analysis & SIEM Tools", "desc": "Monitor security events using Splunk, Microsoft Sentinel, and ELK."},
            {"icon": "⚔️", "name": "Vulnerability Assessment", "desc": "Scan systems for vulnerabilities and understand common CVEs and OWASP Top 10."},
            {"icon": "🔐", "name": "Cryptography & Access Control", "desc": "Implement public key infrastructure, hashing, and role-based access control."},
            {"icon": "📋", "name": "Incident Response & Forensics", "desc": "Follow incident response lifecycles and analyze digital artifacts."}
        ],
        "steps": [
            {"title": "Learn Networking & OS Fundamentals", "desc": "Master Linux administration, networking protocols, and command-line tools."},
            {"title": "Practice in Hands-on Labs", "desc": "Solve security challenges on TryHackMe, Hack The Box, and OverTheWire."},
            {"title": "Pursue Industry Certifications", "desc": "Work towards foundational certs like CompTIA Security+, CEH, or eJPT."},
            {"title": "Stay Informed on Cyber Threats", "desc": "Follow security blogs, zero-day advisories, and threat intelligence feeds."}
        ]
    },
    "Cloud Engineer": {
        "skills": [
            {"icon": "☁️", "name": "AWS / Azure / GCP Fundamentals", "desc": "Deploy compute, storage, networking, and serverless resources across cloud providers."},
            {"icon": "📦", "name": "Docker & Containerization", "desc": "Containerize microservices and orchestrate workloads with Kubernetes."},
            {"icon": "📜", "name": "Infrastructure as Code (Terraform)", "desc": "Define and automate cloud infrastructure using Terraform and CloudFormation."},
            {"icon": "🔄", "name": "CI/CD & DevOps Automation", "desc": "Build automated deployment pipelines using GitHub Actions or Jenkins."},
            {"icon": "🛡️", "name": "Cloud Security & Cost Optimization", "desc": "Configure IAM policies, VPC peering, and monitor cloud resource spending."}
        ],
        "steps": [
            {"title": "Earn a Foundational Cloud Cert", "desc": "Prepare for AWS Solutions Architect Associate or Azure Administrator (AZ-104)."},
            {"title": "Master Linux & Shell Scripting", "desc": "Automate routine cloud tasks and server provisioning using Bash and Python."},
            {"title": "Deploy Containerized Apps", "desc": "Build Docker containers and deploy them to cloud Kubernetes or serverless containers."},
            {"title": "Automate with Infrastructure as Code", "desc": "Write Terraform scripts to spin up reproducible, secure cloud architectures."}
        ]
    }
}


# -------------------------------------------------
# AUTHENTICATION HELPER
# -------------------------------------------------

def login_required():
    return "user_id" in session


# -------------------------------------------------
# HOME
# -------------------------------------------------

@app.route("/")
def index():
    return render_template("index.html")


# -------------------------------------------------
# REGISTER
# -------------------------------------------------

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not email or not password:
            flash("All fields are required.", "error")
            return render_template("register.html")

        if len(password) < 8:
            flash("Password must contain at least 8 characters.", "error")
            return render_template("register.html")

        existing_user = database.get_user_by_email(email)
        if existing_user:
            flash("This email is already registered. Please login.", "warning")
            return redirect(url_for("login"))

        try:
            password_hash = generate_password_hash(password)
            database.create_user(name, email, password_hash)
            flash("Account created successfully! Please login.", "success")
            return redirect(url_for("login"))

        except Exception as e:
            app.logger.exception("Registration error")
            flash("Registration failed. Please try again.", "error")
            return render_template("register.html")

    return render_template("register.html")


# -------------------------------------------------
# LOGIN
# -------------------------------------------------

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not email or not password:
            flash("Please enter both email and password.", "error")
            return render_template("login.html")

        try:
            user = database.get_user_by_email(email)

            if not user or not user["password"]:
                flash("Invalid email or password.", "error")
                return render_template("login.html")

            stored_password = user["password"]
            is_hashed = stored_password.startswith(("scrypt:", "pbkdf2:"))

            if is_hashed:
                valid_password = check_password_hash(stored_password, password)
            else:
                # Upgrade legacy plain-text password to hash
                valid_password = stored_password == password
                if valid_password:
                    new_hash = generate_password_hash(password)
                    database.update_user_password(user["id"], new_hash)

            if not valid_password:
                flash("Invalid email or password.", "error")
                return render_template("login.html")

            session.clear()
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]

            # Redirect to profile if profile is not completed yet, otherwise dashboard
            profile_data = database.get_profile(user["id"])
            if not profile_data or not profile_data.get("degree"):
                return redirect(url_for("profile"))
            return redirect(url_for("dashboard"))

        except Exception as e:
            app.logger.exception("Login database error")
            flash("Login failed due to a system error. Please try again.", "error")
            return render_template("login.html")

    return render_template("login.html")


# -------------------------------------------------
# PROFILE
# -------------------------------------------------

@app.route("/profile", methods=["GET", "POST"])
def profile():
    if not login_required():
        flash("Please log in to access your student profile.", "info")
        return redirect(url_for("login"))

    user_id = session["user_id"]

    if request.method == "POST":
        try:
            age = int(request.form.get("age", "").strip())
            education = request.form.get("education", "").strip()
            degree = request.form.get("degree", "").strip()
            branch = request.form.get("branch", "").strip()
            cgpa = float(request.form.get("cgpa", "").strip())

            if not 1 <= age <= 120:
                flash("Please enter a valid age between 1 and 120.", "error")
                return redirect(url_for("profile"))

            if not 0.0 <= cgpa <= 10.0:
                flash("CGPA must be between 0.0 and 10.0.", "error")
                return redirect(url_for("profile"))

            if not education or not degree or not branch:
                flash("Please complete all academic profile fields.", "error")
                return redirect(url_for("profile"))

            database.save_profile(user_id, age, education, degree, branch, cgpa)
            flash("Academic profile updated successfully!", "success")
            return redirect(url_for("assessment"))

        except (ValueError, TypeError):
            flash("Please enter valid numerical values for Age and CGPA.", "error")
            return redirect(url_for("profile"))
        except Exception:
            app.logger.exception("Profile save error")
            flash("Could not save the profile. Please try again.", "error")
            return redirect(url_for("profile"))

    student_profile = database.get_profile(user_id)

    return render_template(
        "profile.html",
        name=session.get("user_name", "Student"),
        profile=student_profile,
    )


# -------------------------------------------------
# ASSESSMENT AND ML PREDICTION
# -------------------------------------------------

@app.route("/assessment", methods=["GET", "POST"])
def assessment():
    if not login_required():
        flash("Please log in to take the career assessment.", "info")
        return redirect(url_for("login"))

    if request.method == "POST":
        try:
            scores = [
                int(request.form[name])
                for name in FEATURE_NAMES
            ]
        except (ValueError, TypeError, KeyError):
            flash("Please rate all seven assessment questions.", "error")
            return render_template("assessment.html")

        if any(score < 1 or score > 5 for score in scores):
            flash("Every assessment rating must be between 1 and 5.", "error")
            return render_template("assessment.html")

        # Convert to DataFrame with feature names to match RandomForest training
        features_df = pd.DataFrame([scores], columns=FEATURE_NAMES)

        try:
            predicted_career = str(model.predict(features_df)[0])

            match_percentage = 85.0
            if hasattr(model, "predict_proba"):
                probabilities = model.predict_proba(features_df)[0]
                classes = list(model.classes_)
                predicted_index = classes.index(predicted_career)
                match_percentage = round(
                    float(probabilities[predicted_index]) * 100,
                    2,
                )

        except Exception:
            app.logger.exception("ML prediction error")
            flash("Could not generate a career prediction. Please retry.", "error")
            return render_template("assessment.html")

        user_id = session["user_id"]

        try:
            database.save_assessment(user_id, scores)
            database.save_recommendation(user_id, predicted_career, match_percentage)
        except Exception:
            app.logger.exception("Assessment storage error")

        # Retrieve dynamic skills & learning roadmap for predicted career
        career_meta = CAREER_INFO.get(predicted_career, {})
        skills = career_meta.get("skills", [])
        next_steps = career_meta.get("steps", [])

        return render_template(
            "recommendation.html",
            career=predicted_career,
            match=match_percentage,
            skills=skills,
            next_steps=next_steps,
        )

    return render_template("assessment.html")


# -------------------------------------------------
# STUDENT DASHBOARD
# -------------------------------------------------

@app.route("/dashboard")
def dashboard():
    if not login_required():
        flash("Please log in to view your dashboard.", "info")
        return redirect(url_for("login"))

    user_id = session["user_id"]

    try:
        recommendations = database.get_recommendations(user_id)
        assessment_count = database.get_assessment_count(user_id)
        profile_data = database.get_profile(user_id)

        return render_template(
            "dashboard.html",
            name=session.get("user_name", "Student"),
            recommendations=recommendations,
            assessment_count=assessment_count,
            profile=profile_data,
        )

    except Exception:
        app.logger.exception("Dashboard error")
        flash("Could not load dashboard data.", "error")
        return render_template(
            "dashboard.html",
            name=session.get("user_name", "Student"),
            recommendations=[],
            assessment_count=0,
            profile={},
        )


# -------------------------------------------------
# LOGOUT
# -------------------------------------------------

@app.route("/logout", methods=["GET", "POST"])
def logout():
    session.clear()
    flash("You have been successfully logged out.", "info")
    return redirect(url_for("index"))


# -------------------------------------------------
# RUN APPLICATION
# -------------------------------------------------

if __name__ == "__main__":
    app.run(debug=True, port=5000)
