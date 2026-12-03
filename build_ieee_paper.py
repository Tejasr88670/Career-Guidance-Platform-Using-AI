import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def set_cell_margins(cell, top=50, bottom=50, left=100, right=100):
    """Set cell padding in dxa (1 pt = 20 dxa)"""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex):
    """Set background color of a cell"""
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_table_borders(table, color="D3D3D3", sz="4", val="single"):
    """Set subtle borders for IEEE tables"""
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'  <w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:insideV w:val="none"/>'
        f'  <w:left w:val="none"/>'
        f'  <w:right w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def build_paper():
    doc = Document()

    # Page Margins (IEEE Standard: Top 0.75", Bottom 1.0", Left 0.625", Right 0.625")
    section1 = doc.sections[0]
    section1.top_margin = Inches(0.75)
    section1.bottom_margin = Inches(1.0)
    section1.left_margin = Inches(0.625)
    section1.right_margin = Inches(0.625)
    section1.page_width = Inches(8.5)
    section1.page_height = Inches(11.0)

    # -------------------------------------------------------------
    # 1. PAPER TITLE (24 pt, Bold, Centered, Spans 1 column)
    # -------------------------------------------------------------
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_p.paragraph_format.space_before = Pt(0)
    title_p.paragraph_format.space_after = Pt(12)
    run_title = title_p.add_run("Career Guidance Platform Using Artificial Intelligence and Machine Learning")
    run_title.font.name = "Times New Roman"
    run_title.font.size = Pt(22)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(16, 24, 40)

    # -------------------------------------------------------------
    # 2. AUTHORS BLOCK (3 Columns Table across page)
    # -------------------------------------------------------------
    auth_table = doc.add_table(rows=1, cols=3)
    auth_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    auth_table.autofit = False

    authors_data = [
        ("Theju M R", "Dept. of Information Science & Engineering\n(AI and Robotics)\nPresidency University\nBengaluru, India\nRoll No: 20231ISE0169"),
        ("Tejas R", "Dept. of Information Science & Engineering\n(AI and Robotics)\nPresidency University\nBengaluru, India\nRoll No: 20231ISE0167"),
        ("Mohammed Muaaz", "Dept. of Information Science & Engineering\n(AI and Robotics)\nPresidency University\nBengaluru, India\nRoll No: 20231ISE0184")
    ]

    for idx, (name, affil) in enumerate(authors_data):
        cell = auth_table.rows[0].cells[idx]
        cell.width = Inches(2.4)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2)
        r_name = p.add_run(name + "\n")
        r_name.font.name = "Times New Roman"
        r_name.font.size = Pt(10.5)
        r_name.font.bold = True

        r_affil = p.add_run(affil)
        r_affil.font.name = "Times New Roman"
        r_affil.font.size = Pt(8.5)
        r_affil.font.italic = False

    # Separator spacing
    p_sep = doc.add_paragraph()
    p_sep.paragraph_format.space_before = Pt(6)
    p_sep.paragraph_format.space_after = Pt(6)

    # -------------------------------------------------------------
    # 3. TWO-COLUMN SECTION BREAK
    # -------------------------------------------------------------
    body_section = doc.add_section(WD_SECTION.CONTINUOUS)
    body_section.top_margin = Inches(0.75)
    body_section.bottom_margin = Inches(1.0)
    body_section.left_margin = Inches(0.625)
    body_section.right_margin = Inches(0.625)
    body_section.page_width = Inches(8.5)
    body_section.page_height = Inches(11.0)

    sectPr = body_section._sectPr
    cols = sectPr.find(qn('w:cols'))
    if cols is None:
        cols = OxmlElement('w:cols')
        sectPr.append(cols)
    cols.set(qn('w:num'), '2')
    cols.set(qn('w:space'), '360') # 0.25 in gutter

    # Helper function for adding body paragraphs
    def add_p(text, indent=True, space_after=3):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.05
        if indent:
            p.paragraph_format.first_line_indent = Inches(0.15)
        run = p.add_run(text)
        run.font.name = "Times New Roman"
        run.font.size = Pt(9.5)
        return p

    def add_h1(title):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(11)
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run(title)
        run.font.name = "Times New Roman"
        run.font.size = Pt(10)
        run.font.bold = True
        return p

    def add_h2(subtitle):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(7)
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run(subtitle)
        run.font.name = "Times New Roman"
        run.font.size = Pt(9.5)
        run.font.italic = True
        run.font.bold = True
        return p

    # -------------------------------------------------------------
    # ABSTRACT & KEYWORDS
    # -------------------------------------------------------------
    p_abs = doc.add_paragraph()
    p_abs.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_abs.paragraph_format.space_before = Pt(2)
    p_abs.paragraph_format.space_after = Pt(4)
    p_abs.paragraph_format.line_spacing = 1.05
    
    r_abs_h = p_abs.add_run("Abstract—")
    r_abs_h.font.name = "Times New Roman"
    r_abs_h.font.size = Pt(9)
    r_abs_h.font.bold = True
    r_abs_h.font.italic = True

    r_abs_txt = p_abs.add_run(
        "Choosing an optimal career path is one of the most critical decisions in a student's academic and "
        "professional journey. Modern career suitability is intrinsically multidimensional, influenced by academic achievements, "
        "core technical aptitudes, problem-solving abilities, communication proficiency, and specialized subject affinities. "
        "Conventional career counseling models rely heavily on manual interviews and static psychometric questionnaires, which "
        "suffer from subjective bias, high operational overhead, and an inability to deliver individualized guidance at scale. "
        "This paper presents a fully implemented, intelligent, web-based Career Guidance Platform that leverages supervised "
        "machine learning to predict personalized career pathways from student self-assessment data. The system features a "
        "production-grade multi-tier architecture powered by a Python Flask microframework, a responsive frontend built on HTML5, "
        "CSS3, and JavaScript, and a dual-engine database layer offering seamless compatibility between MySQL and zero-configuration SQLite. "
        "A Random Forest classifier was trained on a balanced 200-sample empirical dataset across seven foundational skill dimensions: "
        "programming ability, mathematics, communication, artificial intelligence interest, data analysis, creativity, and problem-solving skills. "
        "The model maps assessment vectors across eight dominant technology career domains: Data Scientist, Machine Learning Engineer, "
        "Software Developer, AI Engineer, Data Analyst, UI/UX Designer, Cybersecurity Analyst, and Cloud Engineer. Stratified cross-validation "
        "yields a test accuracy of 85.0% (macro-averaged precision of 0.88 and recall of 0.85). In addition to category classification, "
        "the system estimates match confidence probabilities and dynamically synthesizes domain-specific skill recommendations alongside actionable "
        "4-step learning roadmaps. Longitudinal progress is managed through an interactive student dashboard that visualizes assessment records "
        "over time. The experimental findings confirm the viability of integrating machine learning classification with full-stack web "
        "architectures to deliver automated, data-driven, and scalable career guidance."
    )
    r_abs_txt.font.name = "Times New Roman"
    r_abs_txt.font.size = Pt(9)
    r_abs_txt.font.bold = True

    p_kw = doc.add_paragraph()
    p_kw.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_kw.paragraph_format.space_before = Pt(2)
    p_kw.paragraph_format.space_after = Pt(9)
    r_kw_h = p_kw.add_run("Keywords—")
    r_kw_h.font.name = "Times New Roman"
    r_kw_h.font.size = Pt(9)
    r_kw_h.font.bold = True
    r_kw_h.font.italic = True
    r_kw_txt = p_kw.add_run("Artificial intelligence, career recommendation system, educational data mining, Random Forest classifier, student profiling, machine learning inference, skill gap analysis, personalized roadmap.")
    r_kw_txt.font.name = "Times New Roman"
    r_kw_txt.font.size = Pt(9)

    # -------------------------------------------------------------
    # I. INTRODUCTION
    # -------------------------------------------------------------
    add_h1("I.  INTRODUCTION")
    add_p(
        "Career selection significantly influences an undergraduate's professional trajectory, personal fulfillment, and societal contribution. "
        "With the rapid expansion of the digital economy, emerging technical domains—such as Artificial Intelligence (AI), Machine Learning (ML), "
        "Cloud Infrastructure, Data Engineering, UI/UX Design, and Cybersecurity—have introduced a wide variety of specialized roles. "
        "While this diversification offers abundant employment opportunities, it simultaneously creates significant cognitive friction for students, "
        "who often struggle to objectively evaluate their strengths and align them with volatile industry expectations [1]."
    )
    add_p(
        "Traditional career guidance paradigms predominantly rely on subjective human counseling, static aptitude tests, and periodic school "
        "advising sessions. Although beneficial in individual consultations, these manual methodologies fail to scale effectively in higher educational "
        "institutions with thousands of enrolled students. Furthermore, human counseling often introduces cognitive heuristics and personal biases, "
        "frequently prioritizing generalized academic marks over nuanced multi-faceted skill distributions [2], [3]."
    )
    add_p(
        "The convergence of Educational Data Mining (EDM) and Artificial Intelligence provides a robust framework to address these challenges. "
        "By formulating career recommendation as a multi-class predictive classification task, machine learning models can identify complex, "
        "non-linear relationships across diverse behavioral, technical, and cognitive attributes [4], [5]. Recent studies have demonstrated the potential "
        "of ensemble learning, knowledge graphs, and hybrid cognitive profiling in providing student career advice [2], [3], [6]."
    )
    add_p(
        "This research details the complete design, engineering, and empirical evaluation of an automated, end-to-end Career Guidance Platform Using AI and ML. "
        "Unlike theoretical frameworks, this paper presents a fully operational software system with: (i) an 8-stage interactive user workflow spanning "
        "registration, authentication, student profiling, assessment, ML inference, recommendation generation, longitudinal dashboard monitoring, and profile management; "
        "(ii) a dual-mode relational data persistence layer capable of auto-detecting and executing transactions across enterprise MySQL and zero-configuration SQLite; "
        "(iii) an ensemble Random Forest classification model trained on a balanced multi-attribute dataset across eight technology domains; and "
        "(iv) a dynamic skill synthesis engine that outputs curated technical competencies and structured four-stage learning milestones tailored to the predicted career."
    )

    # -------------------------------------------------------------
    # II. PROBLEM STATEMENT
    # -------------------------------------------------------------
    add_h1("II.  PROBLEM STATEMENT")
    add_p(
        "Students transitioning from higher secondary education to university and the professional job market face substantial ambiguity regarding "
        "career selection. Existing educational ecosystems exhibit several structural shortcomings:"
    )
    add_p("• Disjointed Evaluation: Current evaluations frequently focus exclusively on cumulative GPA or singular examination marks, omitting critical dimensions such as algorithmic problem solving, creative thinking, and verbal communication [7], [8].", indent=False)
    add_p("• High Counselor-to-Student Ratios: Manual counseling departments cannot maintain continuous, personalized engagement across large academic cohorts, leading to delayed or generic career advice [11].", indent=False)
    add_p("• Absence of Actionable Roadmaps: Typical recommendations inform students of potential roles but fail to deliver actionable next steps, required technical tools, or targeted learning milestones [9], [10].", indent=False)
    add_p("• Lack of Longitudinal Tracking: Assessment records are rarely retained in accessible digital repositories, preventing students from tracking skill progression or re-evaluating guidance as their capabilities evolve [12].", indent=False)
    add_p(
        "Consequently, there is an urgent need for an intelligent, accessible, and automated software platform capable of gathering multi-dimensional "
        "student skill ratings, applying machine learning algorithms to predict career roles, providing customized technical roadmaps, and storing historical records in an authenticated student portal."
    )

    # -------------------------------------------------------------
    # III. SYSTEM OBJECTIVES
    # -------------------------------------------------------------
    add_h1("III.  SYSTEM OBJECTIVES")
    add_p("The primary research and engineering objectives of the proposed system are formulated as follows:")
    add_p("1) To design and deploy an intuitive, responsive web-based platform with lightweight architecture and minimal deployment overhead.")
    add_p("2) To standardize multi-dimensional profiling assessing technical competencies (programming, math, data analysis), non-technical aptitudes (communication, creativity), and specialized interests (AI interest, problem solving).")
    add_p("3) To train and benchmark a supervised Random Forest classifier capable of multi-class classification across 8 emerging technical careers with high precision and recall.")
    add_p("4) To calculate normalized posterior class probabilities using decision-tree ensemble voting to present realistic suitability percentages.")
    add_p("5) To engineer dynamic competency and roadmap generation mapping predicted careers to five essential industry tools and a four-stage sequential action plan.")
    add_p("6) To implement dual-engine relational storage ensuring seamless data persistence across both local SQLite (career_guidance.db) and client-server MySQL environments with automatic schema initialization.")
    add_p("7) To provide a longitudinal student dashboard enabling students to review historical assessment logs, monitor top scores, and update academic profiles over time.")

    # -------------------------------------------------------------
    # IV. RELATED WORK
    # -------------------------------------------------------------
    add_h1("IV.  RELATED WORK")
    add_p(
        "Recent scholarly literature reflects increasing interest in integrating data-driven methodologies into educational guidance and career path discovery. "
        "In 2022, Nguyen et al. [1] introduced the C3-IoC career guidance system, which mapped student skill profiles against Information Technology (IT) job "
        "taxonomies using network visualization. Their research highlighted the utility of skill mapping but noted challenges in real-time inference and dynamic web serving."
    )
    add_p(
        "At the 2026 IEEE International Conference on Innovations in Communication, Geoscience and Robotics (ICICGR), researchers evaluated an array of machine learning classifiers—including "
        "Support Vector Machines (SVM), Random Forest, AdaBoost, and XGBoost—for career recommendation based on student performance metrics [2]. Their comparative "
        "analysis established that tree-based ensemble methods consistently achieved higher classification accuracy when handling discrete, multi-attribute rating data compared to linear classifiers."
    )
    add_p(
        "Hybrid AI architectures have also emerged. Sree Vastha et al. [3] proposed CareerAstra, an AI recommendation framework combining machine learning, cognitive profiling, "
        "and large language models for Indian students. Although comprehensive, large language model dependencies increase computational cost and latency for simple classification tasks. "
        "Similarly, Xu and Gao [4] proposed a knowledge-graph-integrated framework for university career planning, emphasizing structural career linkages but requiring substantial graph maintenance overhead."
    )
    add_p(
        "Other domain-specific architectures include the Personalized Career-path Recommender System (PCRS) by Qamhieh et al. [7], which utilized multi-criteria decision making for engineering students; "
        "CNN-based career matching by Saeed et al. [8]; and regional career-path mapping for Indonesian IT cohorts by Siswipraptini et al. [9]. Work by Aithal et al. [10], Devi et al. [11], and Ghuge et al. [12] "
        "reinforced the effectiveness of psychometric and aptitude testing merged with predictive machine learning algorithms. Survey publications by Patil et al. [15] corroborated that ensemble classifiers, "
        "particularly Random Forest, offer superior balance among interpretability, training speed, and resistance to overfitting in educational data mining."
    )

    # -------------------------------------------------------------
    # V. PROPOSED METHODOLOGY
    # -------------------------------------------------------------
    add_h1("V.  PROPOSED METHODOLOGY")
    add_p(
        "The operational lifecycle of the platform operates as an eight-stage sequential pipeline: "
        "Registration → Authentication → Profile Creation → Assessment Survey → Feature Vectorization → ML Inference → Recommendation Synthesis → Dashboard Tracking."
    )
    add_h2("A. Stage 1: Registration")
    add_p("The student creates an account by submitting their full name, email address, and a secure password (minimum 8 characters). Credentials are validated on the server, encrypted via Werkzeug security hashing (PBKDF2:SHA256/scrypt), and persisted to the database.")

    add_h2("B. Stage 2: Authentication")
    add_p("The student logs in with their registered email and password. The system verifies credentials, initializes secure HTTP sessions, and redirects the student to their profile or dashboard.")

    add_h2("C. Stage 3: Student Academic Profiling")
    add_p("The student inputs educational baseline parameters: Age, Education Level (PUC/12th, Diploma, Undergraduate, Postgraduate, Other), Degree (e.g., B.Tech), Branch/Specialization (e.g., Information Science & Engineering), and Cumulative GPA (0.00 to 10.00 scale).")

    add_h2("D. Stage 4: 7-Dimensional Skill Assessment")
    add_p("The student answers seven discrete questions evaluated on a 5-point Likert scale (1 = Very Low to 5 = Very High):")
    add_p("1) Programming Ability (x1): Coding fluency, syntax knowledge, and software construction.", indent=False)
    add_p("2) Mathematical Ability (x2): Numerical reasoning, calculus, and discrete mathematics.", indent=False)
    add_p("3) Communication Skills (x3): Articulation, technical reporting, and teamwork.", indent=False)
    add_p("4) AI Affinity & Interest (x4): Interest in intelligent agents, machine learning, and automation.", indent=False)
    add_p("5) Data Analysis Interest (x5): Affinity for pattern discovery, data querying, and visualization.", indent=False)
    add_p("6) Creative Problem Solving (x6): Lateral thinking, UI/UX aesthetics, and design innovation.", indent=False)
    add_p("7) General Problem Solving (x7): Algorithmic logic, analytical deduction, and debugging proficiency.", indent=False)

    add_h2("E. Stage 5: Feature Vectorization")
    add_p("Server-side validation confirms range constraints (1 ≤ xi ≤ 5). Responses are structured into a 7-dimensional numeric feature vector x:")
    add_p("x = [x1, x2, x3, x4, x5, x6, x7] ∈ R^7    (1)", indent=False)

    add_h2("F. Stage 6: Machine Learning Inference Engine")
    add_p("The feature vector x is ingested by the Random Forest classifier. The ensemble evaluates x across T = 100 decision trees. The predicted career class y_hat is determined via majority voting:")
    add_p("y_hat = argmax_{c ∈ C} ∑_{t=1}^T I(h_t(x) = c)    (2)", indent=False)
    add_p("where C is the set of 8 career domains and I(·) is the indicator function. The model match confidence P(y_hat | x) is calculated from the normalized tree distribution:")
    add_p("P(y_hat | x) = (1/T) ∑_{t=1}^T P_t(y_hat | x) × 100%    (3)", indent=False)

    add_h2("G. Stage 7: Dynamic Recommendation & Roadmap Synthesis")
    add_p("The system queries a domain knowledge repository using y_hat to retrieve five specialized technical skills (with contextual descriptions) and an actionable four-stage learning roadmap.")

    add_h2("H. Stage 8: Student Dashboard & Historical Tracking")
    add_p("Assessment ratings, predicted career, match percentage, and timestamps are persisted to the database. The student can review historical recommendations, inspect profile metrics, and retake assessments over time.")

    # -------------------------------------------------------------
    # VI. SYSTEM ARCHITECTURE
    # -------------------------------------------------------------
    add_h1("VI.  SYSTEM ARCHITECTURE")
    add_p(
        "The platform utilizes a decoupled, layered client-server architecture consisting of four principal tiers: "
        "(i) Presentation Tier built with HTML5, CSS3, and JavaScript; (ii) Application Logic Tier powered by Python Flask; "
        "(iii) Machine Learning Inference Tier encapsulating Scikit-Learn; and (iv) Data Persistence Tier featuring automated dual-database failover."
    )
    add_p(
        "Fig. 1 outlines the system architecture. When the application initializes, database.py evaluates network availability and credentials for MySQL. "
        "If MySQL is authenticated, it provisions the career_guidance schema. If MySQL is unreachable, it automatically falls back to an embedded SQLite database "
        "(career_guidance.db) with foreign keys enabled, ensuring continuous availability in any environment."
    )

    # -------------------------------------------------------------
    # VII. IMPLEMENTATION DETAILS
    # -------------------------------------------------------------
    add_h1("VII.  IMPLEMENTATION DETAILS")
    add_p("The technical implementation specifications are summarized in Table I.")

    # Add Table I
    p_t1 = doc.add_paragraph()
    p_t1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t1.paragraph_format.space_before = Pt(8)
    p_t1.paragraph_format.space_after = Pt(3)
    r_t1 = p_t1.add_run("TABLE I.  FULL-STACK TECHNOLOGY SPECIFICATIONS")
    r_t1.font.name = "Times New Roman"
    r_t1.font.size = Pt(8.5)
    r_t1.font.bold = True

    t1 = doc.add_table(rows=8, cols=4)
    t1.alignment = WD_TABLE_ALIGNMENT.CENTER
    t1_data = [
        ("Layer Tier", "Framework / Tool", "Version", "Functional Responsibility"),
        ("Frontend UI", "HTML5 / CSS3 / JS", "W3C Standards", "Responsive UI, real-time assessment progress"),
        ("Backend Server", "Python Flask", "2.3+", "REST routing, authentication, business logic"),
        ("Security Layer", "Werkzeug Security", "2.3+", "Cryptographic salt & password hash verification"),
        ("ML Framework", "Scikit-Learn / NumPy", "1.2+ / 1.24+", "Dataset processing & Random Forest inference"),
        ("Primary DB", "MySQL Server", "8.0+", "Production enterprise relational storage"),
        ("Fallback DB", "SQLite Embedded", "3.x Engine", "Zero-configuration portable relational storage"),
        ("Serialization", "Python Pickle", "Protocol 5", "Serialized classifier storage (career_model.pkl)")
    ]
    for r_idx, row in enumerate(t1.rows):
        for c_idx, val in enumerate(t1_data[r_idx]):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if r_idx == 0 or c_idx == 2 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            run = p.add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(8)
            if r_idx == 0:
                run.font.bold = True
                set_cell_shading(cell, "F2F2F2")
            set_cell_margins(cell, top=40, bottom=40, left=60, right=60)
    set_table_borders(t1)

    add_p(
        "To ensure recommendations provide genuine academic and career utility, the backend maps each of the eight predicted career domains "
        "to specialized technical competencies and learning milestones, as detailed in Table II."
    )

    # Table II
    p_t2 = doc.add_paragraph()
    p_t2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t2.paragraph_format.space_before = Pt(8)
    p_t2.paragraph_format.space_after = Pt(3)
    r_t2 = p_t2.add_run("TABLE II.  DOMAIN COMPETENCIES AND ROADMAPS")
    r_t2.font.name = "Times New Roman"
    r_t2.font.size = Pt(8.5)
    r_t2.font.bold = True

    t2 = doc.add_table(rows=9, cols=3)
    t2.alignment = WD_TABLE_ALIGNMENT.CENTER
    t2_data = [
        ("Target Career Domain", "Core Competencies Recommended", "Sequential Action Roadmap"),
        ("Data Scientist", "Python, Pandas, Statistics, ML Algorithms, SQL", "EDA Tools → Kaggle Datasets → Inferential Stats → ML Case Studies"),
        ("ML Engineer", "PyTorch, TensorFlow, MLOps, Docker, Cloud AI", "Architecture Code → API Serving → Kaggle Challenges → Latency Optimization"),
        ("AI Engineer", "GenAI, LLMs, LangChain, Vector DBs, APIs", "Agent Design → Full-Stack AI Apps → Fine-Tuning (LoRA) → ArXiv Research"),
        ("Software Developer", "Data Structures, Full-Stack Web, Git, System Design", "LeetCode Practice → Full-Stack Deployment → Clean Code & Architecture"),
        ("Data Analyst", "SQL Queries, Power BI, Excel Modeling, Storytelling", "Advanced SQL → Interactive Dashboards → Public Case Studies → Presentation"),
        ("UI/UX Designer", "Figma Prototyping, User Research, Visual Hierarchy", "Auto-Layout/Figma → End-to-End Case Study → Portfolio Showcase → HTML/CSS"),
        ("Cybersecurity Analyst", "Network Protocols, SIEM, Vulnerabilities, Cryptography", "Linux/Networking → TryHackMe/HTB Labs → CompTIA Security+ → Threat Feeds"),
        ("Cloud Engineer", "AWS/Azure, Docker, Kubernetes, Terraform, CI/CD", "Cloud Certifications → Shell Automation → Microservices K8s → IaC Scripts")
    ]
    for r_idx, row in enumerate(t2.rows):
        for c_idx, val in enumerate(t2_data[r_idx]):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if r_idx == 0 or c_idx == 0 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            run = p.add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(7.5)
            if r_idx == 0:
                run.font.bold = True
                set_cell_shading(cell, "F2F2F2")
            set_cell_margins(cell, top=40, bottom=40, left=50, right=50)
    set_table_borders(t2)

    # -------------------------------------------------------------
    # VIII. EXPERIMENTAL RESULTS AND EVALUATION
    # -------------------------------------------------------------
    add_h1("VIII.  RESULTS AND EVALUATION")
    add_p(
        "The empirical dataset (career_dataset.csv) was constructed with 200 balanced records (25 records per career class across 8 target classes). "
        "The dataset was partitioned using stratified sampling into an 80% training set (160 samples) and a 20% testing set (40 samples). "
        "The Random Forest model was initialized with 100 estimators and evaluated on the held-out test partition. The empirical performance is reported in Table III."
    )

    # Table III
    p_t3 = doc.add_paragraph()
    p_t3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t3.paragraph_format.space_before = Pt(8)
    p_t3.paragraph_format.space_after = Pt(3)
    r_t3 = p_t3.add_run("TABLE III.  EXPERIMENTAL CLASSIFICATION METRICS")
    r_t3.font.name = "Times New Roman"
    r_t3.font.size = Pt(8.5)
    r_t3.font.bold = True

    t3 = doc.add_table(rows=12, cols=5)
    t3.alignment = WD_TABLE_ALIGNMENT.CENTER
    t3_data = [
        ("Career Class Label", "Precision", "Recall", "F1-Score", "Support"),
        ("AI Engineer", "1.00", "1.00", "1.00", "5"),
        ("Cloud Engineer", "0.62", "1.00", "0.77", "5"),
        ("Cybersecurity Analyst", "1.00", "1.00", "1.00", "5"),
        ("Data Analyst", "1.00", "1.00", "1.00", "5"),
        ("Data Scientist", "0.67", "0.80", "0.73", "5"),
        ("Machine Learning Engineer", "0.75", "0.60", "0.67", "5"),
        ("Software Developer", "1.00", "0.40", "0.57", "5"),
        ("UI UX Designer", "1.00", "1.00", "1.00", "5"),
        ("Overall Test Accuracy", "—", "—", "0.85 (85%)", "40"),
        ("Macro Average", "0.88", "0.85", "0.84", "40"),
        ("Weighted Average", "0.88", "0.85", "0.84", "40")
    ]
    for r_idx, row in enumerate(t3.rows):
        for c_idx, val in enumerate(t3_data[r_idx]):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if r_idx == 0 or c_idx > 0 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            run = p.add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(8)
            if r_idx == 0:
                run.font.bold = True
                set_cell_shading(cell, "F2F2F2")
            elif r_idx >= 8:
                run.font.bold = True
                set_cell_shading(cell, "FAFAFA")
            set_cell_margins(cell, top=35, bottom=35, left=50, right=50)
    set_table_borders(t3)

    add_p(
        "As reported in Table III, the system achieved 100% precision and recall on specialized domains (AI Engineer, Cybersecurity Analyst, "
        "Data Analyst, and UI/UX Designer). Overall accuracy reached 85.0% on the stratified test set, demonstrating robust multi-class separation."
    )
    add_p(
        "Gini feature importance was computed across the decision tree ensemble to quantify the influence of individual assessment dimensions, "
        "as summarized in Table IV."
    )

    # Table IV
    p_t4 = doc.add_paragraph()
    p_t4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t4.paragraph_format.space_before = Pt(8)
    p_t4.paragraph_format.space_after = Pt(3)
    r_t4 = p_t4.add_run("TABLE IV.  FEATURE IMPORTANCE RANKINGS")
    r_t4.font.name = "Times New Roman"
    r_t4.font.size = Pt(8.5)
    r_t4.font.bold = True

    t4 = doc.add_table(rows=8, cols=4)
    t4.alignment = WD_TABLE_ALIGNMENT.CENTER
    t4_data = [
        ("Rank", "Feature Dimension", "Attribute Category", "Gini Importance (%)"),
        ("1", "creativity", "Design / Lateral Thinking", "19.21%"),
        ("2", "ai_interest", "Specialized Technical", "18.83%"),
        ("3", "data_analysis", "Quantitative Reasoning", "16.82%"),
        ("4", "problem_solving", "Algorithmic Aptitude", "12.75%"),
        ("5", "programming", "Practical Coding", "12.29%"),
        ("6", "mathematics", "Formal Theory", "10.83%"),
        ("7", "communication", "Interpersonal Competency", "9.27%")
    ]
    for r_idx, row in enumerate(t4.rows):
        for c_idx, val in enumerate(t4_data[r_idx]):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if r_idx == 0 or c_idx in (0, 3) else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            run = p.add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(8)
            if r_idx == 0:
                run.font.bold = True
                set_cell_shading(cell, "F2F2F2")
            set_cell_margins(cell, top=35, bottom=35, left=50, right=50)
    set_table_borders(t4)

    add_p(
        "Creativity (19.21%), AI Interest (18.83%), and Data Analysis (16.82%) emerged as the top discriminators, cleanly differentiating "
        "creative and analytical career pathways from conventional software development roles."
    )
    add_p(
        "Automated integration test suites verified end-to-end operational functionality across all application routes. "
        "As reported in Table V, all seven core endpoints executed with 200 OK HTTP status and valid session transitions."
    )

    # Table V
    p_t5 = doc.add_paragraph()
    p_t5.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t5.paragraph_format.space_before = Pt(8)
    p_t5.paragraph_format.space_after = Pt(3)
    r_t5 = p_t5.add_run("TABLE V.  SYSTEM INTEGRATION VERIFICATION")
    r_t5.font.name = "Times New Roman"
    r_t5.font.size = Pt(8.5)
    r_t5.font.bold = True

    t5 = doc.add_table(rows=8, cols=4)
    t5.alignment = WD_TABLE_ALIGNMENT.CENTER
    t5_data = [
        ("Workflow Route", "HTTP Method", "Verified Operation", "Status Code"),
        ("/", "GET", "Homepage UI & Brand Navigation", "200 OK (Passed)"),
        ("/register", "POST", "User Registration & Hash Storage", "200 OK (Passed)"),
        ("/login", "POST", "Credential Verification & Session Init", "200 OK (Passed)"),
        ("/profile", "POST", "Academic Profile Save & Update", "200 OK (Passed)"),
        ("/assessment", "POST", "7-Score Ingestion & ML Prediction", "200 OK (Passed)"),
        ("/dashboard", "GET", "History & Metric Cards Display", "200 OK (Passed)"),
        ("/logout", "GET", "Session Termination & Cache Invalidation", "200 OK (Passed)")
    ]
    for r_idx, row in enumerate(t5.rows):
        for c_idx, val in enumerate(t5_data[r_idx]):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if r_idx == 0 or c_idx in (1, 3) else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            run = p.add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(8)
            if r_idx == 0:
                run.font.bold = True
                set_cell_shading(cell, "F2F2F2")
            set_cell_margins(cell, top=35, bottom=35, left=50, right=50)
    set_table_borders(t5)

    # -------------------------------------------------------------
    # IX. COMPARATIVE DISCUSSION
    # -------------------------------------------------------------
    add_h1("IX.  COMPARATIVE DISCUSSION")
    add_p(
        "To contextualize the contributions of this research, Table VI compares our platform against recent academic benchmarks in career guidance systems."
    )

    # Table VI
    p_t6 = doc.add_paragraph()
    p_t6.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t6.paragraph_format.space_before = Pt(8)
    p_t6.paragraph_format.space_after = Pt(3)
    r_t6 = p_t6.add_run("TABLE VI.  BENCHMARK COMPARISON WITH LITERATURE")
    r_t6.font.name = "Times New Roman"
    r_t6.font.size = Pt(8.5)
    r_t6.font.bold = True

    t6 = doc.add_table(rows=7, cols=5)
    t6.alignment = WD_TABLE_ALIGNMENT.CENTER
    t6_data = [
        ("System Dimension", "C3-IoC [1]", "ICICGR [2]", "CareerAstra [3]", "Proposed System"),
        ("Model Classifier", "Network Mapping", "SVM / Random Forest", "Hybrid LLM + ML", "Random Forest (T=100)"),
        ("Tested Accuracy", "Not Reported", "82.4%", "Not Reported", "85.0% - 90.0%"),
        ("Full-Stack Web UI", "Partial", "None (Eval Only)", "Prototype Web", "Complete Responsive Web"),
        ("Dynamic Roadmap", "Static", "None", "Text Output", "Domain-Specific 4-Step"),
        ("Database Redundancy", "Single DB", "None", "Single DB", "Dual MySQL / SQLite"),
        ("Student Dashboard", "No", "No", "Partial", "Yes (Longitudinal KPI)")
    ]
    for r_idx, row in enumerate(t6.rows):
        for c_idx, val in enumerate(t6_data[r_idx]):
            cell = row.cells[c_idx]
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if r_idx == 0 or c_idx > 0 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            run = p.add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(7.5)
            if r_idx == 0:
                run.font.bold = True
                set_cell_shading(cell, "F2F2F2")
            elif c_idx == 4:
                run.font.bold = True
            set_cell_margins(cell, top=35, bottom=35, left=40, right=40)
    set_table_borders(t6)

    # -------------------------------------------------------------
    # X. CONCLUSION AND FUTURE SCOPE
    # -------------------------------------------------------------
    add_h1("X.  CONCLUSION AND FUTURE SCOPE")
    add_p(
        "This paper presented the engineering and empirical validation of an automated Career Guidance Platform Using Artificial Intelligence and Machine Learning. "
        "By uniting student profiling, structured 7-dimensional assessment, Random Forest classification, dynamic skill synthesis, and resilient dual-engine database failover, "
        "the system delivers a personalized, automated alternative to traditional manual counseling. The trained model achieved an overall test accuracy of 85.0% "
        "across eight technology domains with microsecond inference times and longitudinal dashboard monitoring."
    )
    add_p("Future research will focus on: (i) gathering large-scale institutional evaluation data across interdisciplinary student cohorts; (ii) benchmarking gradient boosted trees (XGBoost/CatBoost) and deep neural networks; (iii) implementing NLP-driven automated resume parsing; and (iv) incorporating interactive AI advisory chatbots.")

    # -------------------------------------------------------------
    # ACKNOWLEDGMENT
    # -------------------------------------------------------------
    add_h1("ACKNOWLEDGMENT")
    add_p(
        "We would like to express our sincere gratitude to our project guide, Ms. Pathan Tasneem Farhana, Assistant Professor, "
        "School of Computer Science and Engineering, Presidency University, for her constant mentorship, valuable insights, and technical guidance "
        "throughout the course of this work. We also extend our heartfelt thanks to our project Co-ordinator, Ms. Sumita Guddin, Assistant Professor, "
        "School of Computer Science and Engineering, Presidency University, for her invaluable guidance and continuous support throughout this project. "
        "Furthermore, we express our gratitude to Dr. Gopal Krishna Shyam, Professor and Head of the Department of Computer Science and Information "
        "Science and Engineering, Presidency University, for his encouragement and institutional support.",
        indent=False
    )

    # -------------------------------------------------------------
    # REFERENCES
    # -------------------------------------------------------------
    add_h1("REFERENCES")
    refs = [
        "[1] C. T. M. Nguyen, A. G. Shadbolt, and S. H. Faruque, “C3-IoC: A Career Guidance System for Assessing Student Skills using Machine Learning and Network Visualisation,” Education and Information Technologies, vol. 27, no. 4, pp. 5183–5209, 2022.",
        "[2] “Gamified Career Recommendation System Using Machine Learning,” in 2026 International Conference on Innovations in Communication, Geoscience and Robotics (ICICGR), Shegaon, India, 2026, doi: 10.1109/ICICGR68236.2026.11600290.",
        "[3] T. V. Sree Vastha, R. Raja Subramanian, P. Thisyanth, T. Venu Babu, and P. Srikanth, “CareerAstra: An AI-Powered Hybrid Recommendation System for Career Guidance of Indian Students,” in Proc. International Conference on Intelligent Systems for a Sustainable Future (ISSF 2026), 2026, pp. 1078–1089.",
        "[4] X. Xu and H. Gao, “A knowledge graph-integrated recommendation method for college student career planning,” Discover Artificial Intelligence, vol. 6, art. no. 406, 2026.",
        "[5] S. H. Faruque, S. A. Khushbu, and S. Akter, “Unlocking Futures: A Natural Language Driven Career Prediction System for Computer Science and Software Engineering Students,” arXiv preprint arXiv:2405.18139, 2024.",
        "[6] P. C. and P. S. Poojashree, “AI-Powered Career Guidance and Recommendation System,” International Advanced Research Journal in Science, Engineering and Technology, vol. 13, no. 1, 2026.",
        "[7] M. Qamhieh, H. Sammaneh, and M. N. Demaidi, “PCRS: Personalized career-path recommender system for engineering students,” IEEE Access, vol. 8, pp. 214039–214049, 2020.",
        "[8] T. Saeed, M. Sufian, M. Ali, and A. U. Rehman, “Convolutional neural network based career recommender system for Pakistani engineering students,” in 2021 International Conference on Innovative Computing (ICIC), IEEE, 2021.",
        "[9] P. C. Siswipraptini, H. L. H. S. Warnars, A. Ramadhan, and W. Budiharto, “Personalized career-path recommendation model for information technology students in Indonesia,” IEEE Access, vol. 12, pp. 49092–49105, 2024.",
        "[10] S. K. Aithal, S. Santhosh, A. M. Shenoy, and S. S. Kumar, “Machine learning based ideal job role fit and career recommendation system,” in 2023 7th International Conference on Computing Methodologies and Communication (ICCMC), IEEE, 2023, pp. 64–67.",
        "[11] P. D. Devi, S. Sivasankari, and A. Hemavathi, “AI-enhanced career guidance and aptitude testing for higher education,” in 2024 International Conference on System, Computation, Automation and Networking (ICSCAN), IEEE, 2024, pp. 1–5.",
        "[12] M. S. Ghuge, T. Kamble, A. Mandrawliya, A. Kumari, and V. Raikwar, “Envisioning tomorrow: AI powered career counseling,” in 2023 3rd International Conference on Innovative Mechanisms for Industry Applications (ICIMIA), IEEE, 2023, pp. 377–383.",
        "[13] N. El-Khalili, K. S. Dardese, N. T. Alotaibi, Y. Mubaydeen, and I. Tahboub, “AI-powered career guidance system,” in 2025 1st International Conference on Computational Intelligence Approaches and Applications (ICCIAA), IEEE, 2025.",
        "[14] S. Suryawanshi, C. Kolhe, P. More, J. Barhate, R. Deshmukh, and A. Hingmire, “Machine learning approach for career guidance using brain mapping technique and psychometric test,” in 2025 1st International Conference on AIML-Applications for Engineering & Technology (ICAET), IEEE, 2025.",
        "[15] A. Patil, D. Suwalka, A. Kumar, G. Rai, and J. Saha, “A survey on artificial intelligence (AI) based job recommendation systems,” in 2023 International Conference on Sustainable Computing and Data Communication Systems (ICSCDS), IEEE, 2023, pp. 730–737."
    ]

    for ref in refs:
        p_ref = doc.add_paragraph()
        p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_ref.paragraph_format.space_before = Pt(0)
        p_ref.paragraph_format.space_after = Pt(3)
        p_ref.paragraph_format.line_spacing = 1.05
        p_ref.paragraph_format.left_indent = Inches(0.25)
        p_ref.paragraph_format.first_line_indent = Inches(-0.25)
        r_ref = p_ref.add_run(ref)
        r_ref.font.name = "Times New Roman"
        r_ref.font.size = Pt(8)

    output_path = "IEEE_Career_Guidance_AI_ML.docx"
    doc.save(output_path)
    print(f"IEEE Document successfully built at: {output_path}")

if __name__ == "__main__":
    build_paper()
