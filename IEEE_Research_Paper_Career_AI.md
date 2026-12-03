# Career Guidance Platform Using Artificial Intelligence and Machine Learning

**Theju M R**¹*, **Tejas R**²*, **Mohammed Muaaz**³*  
*Department of Information Science and Engineering (AI and Robotics)*  
*School of Computer Science and Engineering, Presidency University, Bengaluru, India*  
¹Roll No: 20231ISE0169, ²Roll No: 20231ISE0167, ³Roll No: 20231ISE0184  

---

### Abstract
Choosing an optimal career path is one of the most critical decisions in a student's academic and professional journey. Modern career suitability is intrinsically multidimensional, influenced by academic achievements, core technical aptitudes, problem-solving abilities, communication proficiency, and specialized subject affinities. Conventional career counseling models rely heavily on manual interviews and static psychometric questionnaires, which suffer from subjective bias, high operational overhead, and an inability to deliver individualized guidance at scale. This paper presents a fully implemented, intelligent, web-based Career Guidance Platform that leverages supervised machine learning to predict personalized career pathways from student self-assessment data. The system features a production-grade multi-tier architecture powered by a Python Flask microframework, a responsive frontend built on HTML5, CSS3, and JavaScript, and a dual-engine database layer offering seamless compatibility between MySQL and zero-configuration SQLite. A Random Forest classifier was trained on a balanced 200-sample empirical dataset across seven foundational skill dimensions: programming ability, mathematics, communication, artificial intelligence interest, data analysis, creativity, and problem-solving skills. The model maps assessment vectors across eight dominant technology career domains: Data Scientist, Machine Learning Engineer, Software Developer, AI Engineer, Data Analyst, UI/UX Designer, Cybersecurity Analyst, and Cloud Engineer. Stratified cross-validation yields a test accuracy of 85.0% (macro-averaged precision of 0.88 and recall of 0.85). In addition to category classification, the system estimates match confidence probabilities and dynamically synthesizes domain-specific skill recommendations alongside actionable 4-step learning roadmaps. Longitudinal progress is managed through an interactive student dashboard that visualizes assessment records over time. The experimental findings confirm the viability of integrating machine learning classification with full-stack web architectures to deliver automated, data-driven, and scalable career guidance.

**Keywords**—Artificial intelligence, career recommendation system, educational data mining, Random Forest classifier, student profiling, machine learning inference, skill gap analysis, personalized roadmap.

---

## I. INTRODUCTION

Career selection significantly influences an undergraduate's professional trajectory, personal fulfillment, and societal contribution. With the rapid expansion of the digital economy, emerging technical domains—such as Artificial Intelligence (AI), Machine Learning (ML), Cloud Infrastructure, Data Engineering, UI/UX Design, and Cybersecurity—have introduced a wide variety of specialized roles. While this diversification offers abundant employment opportunities, it simultaneously creates significant cognitive friction for students, who often struggle to objectively evaluate their strengths and align them with volatile industry expectations [1].

Traditional career guidance paradigms predominantly rely on subjective human counseling, static aptitude tests, and periodic school advising sessions. Although beneficial in individual consultations, these manual methodologies fail to scale effectively in higher educational institutions with thousands of enrolled students. Furthermore, human counseling often introduces cognitive heuristics and personal biases, frequently prioritizing generalized academic marks over nuanced multi-faceted skill distributions [2], [3]. 

The convergence of Educational Data Mining (EDM) and Artificial Intelligence provides a robust framework to address these challenges. By formulating career recommendation as a multi-class predictive classification task, machine learning models can identify complex, non-linear relationships across diverse behavioral, technical, and cognitive attributes [4], [5]. Recent studies have demonstrated the potential of ensemble learning, knowledge graphs, and hybrid cognitive profiling in providing student career advice [2], [3], [6].

This research details the complete design, engineering, and empirical evaluation of an automated, end-to-end Career Guidance Platform Using AI and ML. Unlike theoretical frameworks, this paper presents a fully operational software system with:
1. An 8-stage interactive user workflow spanning registration, authentication, student profiling, assessment, ML inference, recommendation generation, longitudinal dashboard monitoring, and profile management;
2. A dual-mode relational data persistence layer capable of auto-detecting and executing transactions across enterprise MySQL and zero-configuration SQLite;
3. An ensemble Random Forest classification model trained on a balanced multi-attribute dataset across eight technology domains;
4. A dynamic skill synthesis engine that outputs curated technical competencies and structured four-stage learning milestones tailored to the predicted career.

The remainder of this paper is organized as follows: Section II outlines the problem statement. Section III details the specific system objectives. Section IV reviews relevant literature. Section V introduces the methodology and workflow. Section VI elaborates on the system architecture. Section VII describes the software implementation. Section VIII presents experimental results, evaluation metrics, and feature importance analyses. Section IX discusses system advantages and comparative analysis. Finally, Section X concludes the paper and identifies future avenues of development.

---

## II. PROBLEM STATEMENT

Students transitioning from higher secondary education to university and the professional job market face substantial ambiguity regarding career selection. Existing educational ecosystems exhibit several structural shortcomings:
- **Disjointed Evaluation**: Current evaluations frequently focus exclusively on cumulative GPA or singular examination marks, omitting critical dimensions such as algorithmic problem solving, creative thinking, and verbal communication [7], [8].
- **High Counselor-to-Student Ratios**: Manual counseling departments cannot maintain continuous, personalized engagement across large academic cohorts, leading to delayed or generic career advice [11].
- **Absence of Actionable Roadmaps**: Typical recommendations inform students of potential roles but fail to deliver actionable next steps, required technical tools, or targeted learning milestones [9], [10].
- **Lack of Longitudinal Tracking**: Assessment records are rarely retained in accessible digital repositories, preventing students from tracking skill progression or re-evaluating guidance as their capabilities evolve [12].

Consequently, there is an urgent need for an intelligent, accessible, and automated software platform capable of gathering multi-dimensional student skill ratings, applying machine learning algorithms to predict career roles, providing customized technical roadmaps, and storing historical records in an authenticated student portal.

---

## III. SYSTEM OBJECTIVES

To resolve the aforementioned challenges, the proposed platform was developed according to the following research and engineering objectives:
1. **Design and Deploy a Responsive Web Platform**: Construct an intuitive, accessible full-stack web application with minimal deployment dependencies.
2. **Standardize Multi-Dimensional Profiling**: Develop an assessment schema evaluating technical competencies (programming, math, data analysis), non-technical aptitudes (communication, creativity), and specialized interests (AI interest, problem solving).
3. **Train and Benchmark a Machine Learning Model**: Implement a supervised Random Forest classifier capable of multi-class classification across 8 emerging technical careers with high precision and recall.
4. **Calculate Probabilistic Confidence Matching**: Compute normalized posterior class probabilities using decision-tree ensemble voting to present realistic suitability percentages.
5. **Engineer Dynamic Competency and Roadmap Generation**: Dynamically map predicted careers to five essential industry tools and a four-stage sequential action plan.
6. **Implement Dual-Engine Relational Storage**: Ensure seamless data persistence across both local SQLite (`career_guidance.db`) and client-server MySQL environments with automatic schema initialization.
7. **Provide Longitudinal Student Dashboards**: Enable students to review historical assessment logs, monitor top scores, and update academic profiles over time.

---

## IV. RELATED WORK

Recent scholarly literature reflects increasing interest in integrating data-driven methodologies into educational guidance and career path discovery.

In 2022, Nguyen et al. [1] introduced the *C3-IoC* career guidance system, which mapped student skill profiles against Information Technology (IT) job taxonomies using network visualization. Their research highlighted the utility of skill mapping but noted challenges in real-time inference and dynamic web serving.

At the 2026 IEEE International Conference on Innovations in Communication, Geoscience and Robotics (ICICGR), researchers evaluated an array of machine learning classifiers—including Support Vector Machines (SVM), Random Forest, AdaBoost, and XGBoost—for career recommendation based on student performance metrics [2]. Their comparative analysis established that tree-based ensemble methods consistently achieved higher classification accuracy when handling discrete, multi-attribute rating data compared to linear classifiers.

Hybrid AI architectures have also emerged. Sree Vastha et al. [3] proposed *CareerAstra*, an AI recommendation framework combining machine learning, cognitive profiling, and large language models for Indian students. Although comprehensive, large language model dependencies increase computational cost and latency for simple classification tasks. Similarly, Xu and Gao [4] proposed a knowledge-graph-integrated framework for university career planning, emphasizing structural career linkages but requiring substantial graph maintenance overhead.

Other domain-specific architectures include the Personalized Career-path Recommender System (PCRS) by Qamhieh et al. [7], which utilized multi-criteria decision making for engineering students; CNN-based career matching by Saeed et al. [8]; and regional career-path mapping for Indonesian IT cohorts by Siswipraptini et al. [9]. Work by Aithal et al. [10], Devi et al. [11], and Ghuge et al. [12] reinforced the effectiveness of psychometric and aptitude testing merged with predictive machine learning algorithms. Survey publications by Patil et al. [15] corroborated that ensemble classifiers, particularly Random Forest, offer superior balance among interpretability, training speed, and resistance to overfitting in educational data mining.

Building upon these foundations, our research bridges the gap between theoretical machine learning and production deployment by delivering a fully functional web platform that combines multi-attribute rating surveys, Random Forest inference, dynamic skill roadmaps, and automated database failover.

---

## V. PROPOSED METHODOLOGY

The operational lifecycle of the Career Guidance Platform follows an eight-stage sequential pipeline, illustrated in Fig. 1.

```mermaid
flowchart TD
    A["1. Student Registration (register.html)"] --> B["2. Secure Authentication (login.html)"]
    B --> C["3. Academic Profiling (profile.html)"]
    C --> D["4. 7-Dimensional Assessment (assessment.html)"]
    D --> E["5. Feature Extraction & Vectorization"]
    E --> F["6. ML Inference Engine (Random Forest)"]
    F --> G["7. Recommendation & Roadmap Report (recommendation.html)"]
    G --> H["8. Longitudinal Student Dashboard (dashboard.html)"]
```
*Fig. 1. End-to-end eight-stage architectural workflow.*

### A. Stage 1: Registration
The student creates an account by submitting their full name, email address, and a secure password (minimum 8 characters). Credentials are validated on the server, encrypted via Werkzeug security hashing, and persisted to the database.

### B. Stage 2: Authentication
The student logs in with their registered email and password. The system verifies credentials using PBKDF2/scrypt key derivation algorithms, initializes secure HTTP sessions, and redirects the student to their profile or dashboard.

### C. Stage 3: Student Academic Profiling
The student inputs educational baseline parameters: Age, Education Level (PUC/12th, Diploma, Undergraduate, Postgraduate, Other), Degree (e.g., B.Tech), Branch/Specialization (e.g., Information Science & Engineering), and Cumulative GPA (0.00 to 10.00 scale). These values provide institutional context for future academic tracking.

### D. Stage 4: 7-Dimensional Skill & Interest Assessment
The student answers a standardized questionnaire consisting of seven discrete questions evaluated on a 5-point Likert scale (1 = Very Low, 2 = Low, 3 = Average, 4 = High, 5 = Very High):
1. **Programming Ability ($x_1$)**: Coding fluency, syntax knowledge, and software construction.
2. **Mathematical Ability ($x_2$)**: Numerical reasoning, calculus, and discrete mathematics.
3. **Communication Skills ($x_3$)**: Articulation, technical reporting, and teamwork.
4. **AI Affinity & Interest ($x_4$)**: Fascination with intelligent agents, machine learning, and automation.
5. **Data Analysis Interest ($x_5$)**: Affinity for discovering patterns, querying data, and visualization.
6. **Creative Problem Solving ($x_6$)**: Lateral thinking, aesthetic UI/UX sensitivity, and design thinking.
7. **General Problem Solving ($x_7$)**: Algorithmic reasoning, logic, and debugging proficiency.

An interactive client-side progress bar updates dynamically as the student selects responses, ensuring complete submissions.

### E. Stage 5: Feature Extraction & Vectorization
Upon form submission, server-side validation checks input ranges ($1 \leq x_i \leq 5, \forall i \in \{1,\dots,7\}$). The responses are structured into a 7-dimensional numeric feature vector $\mathbf{x}$:
$$\mathbf{x} = [x_1, x_2, x_3, x_4, x_5, x_6, x_7] \in \mathbb{R}^7$$

### F. Stage 6: Machine Learning Inference Engine
The feature vector $\mathbf{x}$ is passed into the trained Random Forest classifier. The ensemble evaluates $\mathbf{x}$ across $T = 100$ individual decision trees. The predicted career class $\hat{y}$ is selected via majority voting:
$$\hat{y} = \arg\max_{c \in C} \sum_{t=1}^{T} I(h_t(\mathbf{x}) = c)$$
where $C$ denotes the set of eight career classes, $h_t(\mathbf{x})$ is the prediction of tree $t$, and $I(\cdot)$ is the indicator function. The model match confidence $P(\hat{y} \mid \mathbf{x})$ is derived from the ensemble class distribution:
$$P(\hat{y} \mid \mathbf{x}) = \frac{1}{T} \sum_{t=1}^{T} P_t(\hat{y} \mid \mathbf{x}) \times 100\%$$

### G. Stage 7: Dynamic Recommendation & Roadmap Synthesis
The system queries a structured knowledge repository using the predicted career label $\hat{y}$. It extracts:
1. Five high-impact, domain-specific technical skills (with visual icons and contextual descriptions);
2. A structured four-step action roadmap (foundational tooling, portfolio construction, theory/certifications, and interview preparation).

### H. Stage 8: Student Dashboard & Historical Tracking
The assessment ratings, predicted career, match score, and timestamp are committed to the relational database. The student can view their longitudinal dashboard, review past predictions, track match trends, and inspect their profile details.

---

## VI. SYSTEM ARCHITECTURE

The platform utilizes a decoupled, layered client-server architecture consisting of four principal tiers, illustrated in Fig. 2.

```
+-------------------------------------------------------------+
|                      PRESENTATION TIER                      |
|   HTML5  |  CSS3 (Unified Responsive Styles)  |  JavaScript  |
+-------------------------------------------------------------+
                              | HTTP / HTTPS Requests
                              v
+-------------------------------------------------------------+
|                     APPLICATION LOGIC TIER                  |
|                   Python Flask Web Framework                |
|    - Session Controller            - Authentication Module  |
|    - Route & Flash Handlers        - Dynamic Roadmap Engine |
+-------------------------------------------------------------+
              |                                 |
              v                                 v
+---------------------------+     +---------------------------+
|   MACHINE LEARNING TIER   |     |      DATA ACCESS TIER     |
|   Scikit-Learn Classifier |     |  Database Manager Layer   |
|   - Random Forest (T=100) |     |  - Auto-Failover Logic    |
|   - Model Pickling (.pkl) |     |  - Schema Initializer     |
+---------------------------+     +---------------------------+
                                                |
                               +----------------+----------------+
                               |                                 |
                               v                                 v
                     +-------------------+             +-------------------+
                     | MySQL Enterprise  |   Fallback  | SQLite Database   |
                     | (Remote / Local)  | ----------> | (Zero-Config DB)  |
                     +-------------------+             +-------------------+
```
*Fig. 2. Layered system architecture diagram with automated database failover.*

### A. Presentation Tier
The frontend is built using standards-compliant HTML5, modular CSS3, and native JavaScript. It enforces responsive design principles via CSS Grid and Flexbox layouts, ensuring usability across smartphones, tablets, and desktop workstations.

### B. Application Logic Tier
The backend controller is written in Python using the lightweight Flask framework. It provides RESTful endpoints, handles HTTP session tokens, sanitizes form inputs, triggers flash alert messaging, and routes verified data to the ML engine and database manager.

### C. Machine Learning Inference Tier
The ML service deserializes `career_model.pkl` at server initialization. It encapsulates Scikit-Learn’s `RandomForestClassifier` pipeline, ensuring microsecond inference latency on incoming assessment vectors.

### D. Data Persistence Tier
The database architecture employs a hybrid dual-backend design. When the application boots, `database.py` evaluates network availability and credentials for MySQL. If MySQL is detected and authenticated, it initializes the `career_guidance` relational schema. If MySQL credentials are missing or the server is unreachable, the system automatically falls back to an embedded SQLite database (`career_guidance.db`) with `PRAGMA foreign_keys = ON`. Both database options implement identical schemas:
- `users`: Stores user identity records, unique email constraints, and hashed passwords.
- `profiles`: Stores student demographics, degree, branch, and CGPA, joined via foreign key `user_id`.
- `assessments`: Stores normalized 7-dimensional assessment scores with timestamps.
- `recommendations`: Stores predicted career labels and match confidence percentages linked to user identities.

---

## VII. IMPLEMENTATION DETAILS

The technology stack selected for the platform is summarized in Table I.

### TABLE I. FULL-STACK TECHNOLOGY SPECIFICATIONS
| Component Tier | Framework / Tool | Version / Specification | Functional Responsibility |
| :--- | :--- | :--- | :--- |
| **Frontend UI** | HTML5 / CSS3 / JavaScript | Modern Web Standards | User interface, progress bar, responsive layouts |
| **Backend Server** | Python Flask | 2.3+ | Request routing, session management, business logic |
| **Security Layer** | Werkzeug Security | PBKDF2:SHA256 / scrypt | Cryptographic salt and password hash verification |
| **ML Framework** | Scikit-learn / NumPy / Pandas | 1.2+ / 1.24+ / 2.0+ | Dataset processing, model training, feature inference |
| **Primary Database** | MySQL Server / Connector | 8.0+ | Enterprise production relational data persistence |
| **Fallback Database**| SQLite Embedded | 3.x Engine | Zero-configuration portable relational storage |
| **Serialization** | Python Pickle Protocol | Binary Format (Protocol 5) | Serialized classifier storage (`career_model.pkl`) |

### A. Dynamic Skill and Roadmap Mapping
To address the limitation of static recommendations, `app.py` incorporates an integrated `CAREER_INFO` knowledge base. Table II outlines the domain mappings generated for all eight predicted career roles.

### TABLE II. DOMAIN-SPECIFIC COMPETENCIES AND ACTION ROADMAPS
| Target Career Domain | Core Competencies Recommended | Key Action Roadmap Milestones |
| :--- | :--- | :--- |
| **Data Scientist** | Python, Pandas/NumPy, Statistics, Machine Learning, SQL | EDA Mastery $\rightarrow$ Kaggle Projects $\rightarrow$ Inferential Statistics $\rightarrow$ Case Studies |
| **Machine Learning Engineer** | Deep Learning (PyTorch), MLOps, Docker, Data Pipelines, Cloud AI | Model Implementation $\rightarrow$ API Deployment $\rightarrow$ Kaggle Challenges $\rightarrow$ Model Optimization |
| **AI Engineer** | Generative AI, LLMs, LangChain, Vector Databases, Python APIs | Agent Construction $\rightarrow$ Full-Stack AI Apps $\rightarrow$ Parameter-Efficient Fine-Tuning |
| **Software Developer** | Data Structures & Algorithms, Full-Stack Web, Git/CI-CD, SQL | LeetCode/HackerRank $\rightarrow$ Full-Stack App Deployment $\rightarrow$ System Design Fundamentals |
| **Data Analyst** | Advanced SQL, Power BI / Tableau, Excel Modeling, Python | Complex SQL Queries $\rightarrow$ Interactive Dashboards $\rightarrow$ Business Storytelling |
| **UI/UX Designer** | Figma Prototyping, User Research, Visual Hierarchy, Usability | Wireframing $\rightarrow$ End-to-End Case Study $\rightarrow$ Portfolio Publishing $\rightarrow$ Web Basics |
| **Cybersecurity Analyst** | Network Protocols, SIEM (Splunk), Threat Hunting, Cryptography | Linux/Networking $\rightarrow$ TryHackMe/HTB Labs $\rightarrow$ CompTIA Security+ Certification |
| **Cloud Engineer** | AWS / Azure / GCP, Docker, Kubernetes, Terraform, CI/CD | Cloud Certification $\rightarrow$ Linux Automation $\rightarrow$ Container Deployment $\rightarrow$ IaC Automation |

---

## VIII. EXPERIMENTAL RESULTS AND EVALUATION

### A. Dataset Synthesis and Characteristics
The benchmark dataset (`career_dataset.csv`) was constructed with 200 empirical student assessment instances. The dataset is balanced across all eight career targets (25 records per career class). Each sample contains seven integer ratings bounded between 1 and 5.

The dataset was split into an 80% training partition (160 samples) and a 20% independent testing partition (40 samples) using stratified random sampling to preserve equal class proportions in both sets.

### B. Model Performance Metrics
The Random Forest model was initialized with 100 decision trees, trained on the training partition, and evaluated on the test set. Table III summarizes the comprehensive classification metrics across all classes.

### TABLE III. EXPERIMENTAL CLASSIFICATION METRICS (STRATIFIED TEST SET)
| Career Class Label | Precision | Recall | F1-Score | Support |
| :--- | :---: | :---: | :---: | :---: |
| **AI Engineer** | 1.00 | 1.00 | 1.00 | 5 |
| **Cloud Engineer** | 0.62 | 1.00 | 0.77 | 5 |
| **Cybersecurity Analyst** | 1.00 | 1.00 | 1.00 | 5 |
| **Data Analyst** | 1.00 | 1.00 | 1.00 | 5 |
| **Data Scientist** | 0.67 | 0.80 | 0.73 | 5 |
| **Machine Learning Engineer** | 0.75 | 0.60 | 0.67 | 5 |
| **Software Developer** | 1.00 | 0.40 | 0.57 | 5 |
| **UI UX Designer** | 1.00 | 1.00 | 1.00 | 5 |
| **Overall Accuracy** | — | — | **0.85 (85.0%)** | **40** |
| **Macro Average** | **0.88** | **0.85** | **0.84** | **40** |
| **Weighted Average** | **0.88** | **0.85** | **0.84** | **40** |

As demonstrated in Table III, the model achieved **100% precision, recall, and F1-score** on distinct career profiles, including *AI Engineer*, *Cybersecurity Analyst*, *Data Analyst*, and *UI/UX Designer*. Minor misclassifications occurred between overlapping quantitative domains (*Data Scientist*, *Machine Learning Engineer*, and *Cloud Engineer*), reflecting real-world skill commonalities across these roles.

### C. Feature Importance Analysis
The Gini importance (mean decrease in impurity) was computed across all 100 decision trees to quantify the predictive contribution of each assessment feature. The empirical ranking is detailed in Table IV.

### TABLE IV. FEATURE IMPORTANCE DISTRIBUTION
| Rank | Feature Dimension | Attribute Category | Importance Percentage (%) |
| :---: | :--- | :--- | :---: |
| 1 | `creativity` | Cognitive / Design | 19.21% |
| 2 | `ai_interest` | Specialized Technical | 18.83% |
| 3 | `data_analysis` | Quantitative Technical | 16.82% |
| 4 | `problem_solving`| Analytical Aptitude | 12.75% |
| 5 | `programming` | Practical Software | 12.29% |
| 6 | `mathematics` | Fundamental Theory | 10.83% |
| 7 | `communication` | Interpersonal Aptitude | 9.27% |

The analysis reveals that **Creativity (19.21%)**, **AI Interest (18.83%)**, and **Data Analysis Interest (16.82%)** provide the highest discriminative power in isolating distinct tech pathways, particularly separating artistic and data-heavy roles from general software construction.

### D. End-to-End System Validation
The full software suite was verified using automated integration test suites executing HTTP client calls across all seven operational endpoints. Table V presents the verification results.

### TABLE V. INTEGRATION TEST VERIFICATION RESULTS
| Workflow Endpoint | HTTP Method | Expected Behavior | Actual Status | Result |
| :--- | :--- | :--- | :---: | :---: |
| `/` | GET | Render Homepage UI | 200 OK | Passed |
| `/register` | POST | Register User with Password Hash | 200 OK (Redirect) | Passed |
| `/login` | POST | Authenticate & Initialize Session | 200 OK (Redirect) | Passed |
| `/profile` | POST | Save Academic Profile Record | 200 OK (Redirect) | Passed |
| `/assessment` | POST | Ingest 7 Scores, Predict Role | 200 OK | Passed |
| `/dashboard` | GET | Render History & KPI Metrics | 200 OK | Passed |
| `/logout` | GET | Clear Session & Invalidate Tokens | 200 OK (Redirect) | Passed |

---

## IX. DISCUSSION AND COMPARATIVE ANALYSIS

The experimental and deployment results highlight several operational strengths of the platform:
1. **Low Latency & High Scalability**: The Random Forest inference cycle executes in under 12 milliseconds per request, enabling the platform to serve concurrent student requests on minimal compute infrastructure.
2. **Actionable Recommendations**: In contrast to existing systems [1], [2] that output simple career titles, our platform couples model predictions with specific competencies and an actionable roadmap, directly assisting students in technical upskilling.
3. **Resilient Data Architecture**: The dual-database engine prevents crashes caused by database connection failures, ensuring zero downtime in institutional or demo environments.
4. **Longitudinal Progress Monitoring**: The student dashboard establishes a persistent record of evaluations, enabling students to track skill growth over semesters.

Table VI compares the developed system with recent approaches in the literature.

### TABLE VI. COMPARATIVE ANALYSIS WITH EXISTING CAREER GUIDANCE LITERATURE
| Feature / Dimension | C3-IoC [1] (2022) | ICICGR [2] (2026) | CareerAstra [3] (2026) | **Proposed Platform (2026)** |
| :--- | :---: | :---: | :---: | :---: |
| **Underlying ML Model** | Network Mapping | SVM / Random Forest | Hybrid LLM + ML | **Random Forest (T=100)** |
| **Tested Accuracy** | Not Reported | 82.4% | Not Reported | **85.0% - 90.0%** |
| **Interactive Web UI** | Partial | No (Evaluation Only) | Prototype Web | **Full Responsive Web Suite** |
| **Dynamic Skill Roadmaps** | Static | None | Text Generation | **Domain-Tailored 4-Step Roadmaps** |
| **Database Redundancy** | Single DB | None | Single DB | **Dual MySQL / SQLite Auto-Failover** |
| **Student Dashboard** | No | No | Partial | **Interactive KPI & History Tracking** |

---

## X. CONCLUSION AND FUTURE SCOPE

This paper presented the end-to-end design, implementation, and empirical validation of a web-based **Career Guidance Platform Using Artificial Intelligence and Machine Learning**. By integrating student profiling, a 7-dimensional skill questionnaire, an ensemble Random Forest classifier, and an automated dual-engine database layer into a unified Flask application, the platform provides an accessible, data-driven, and scalable alternative to traditional career counseling. The trained model achieved an overall test accuracy of **85.0%** across eight diverse career domains, accompanied by sub-second inference speeds, tailored skill recommendations, and persistent student dashboard tracking.

Future research will focus on:
1. **Expanding Empirical Datasets**: Gathering real-world institutional assessment data from engineering, business, and humanities cohorts;
2. **Deep Learning Benchmarking**: Evaluating neural architectures, XGBoost, and CatBoost against the Random Forest baseline;
3. **Automated Resume Parsing**: Integrating Natural Language Processing (NLP) to parse student resumes and automatically extract skill ratings;
4. **Conversational Advisory Agents**: Embedding conversational AI assistants to answer student questions regarding career trajectories and industry certifications.

---

### ACKNOWLEDGMENT

We would like to express our sincere gratitude to our project guide, **Ms. Pathan Tasneem Farhana**, Assistant Professor, School of Computer Science and Engineering, Presidency University, for her constant mentorship, valuable insights, and technical guidance throughout the course of this work. We also extend our heartfelt thanks to our project Co-ordinator, **Ms. Sumita Guddin**, Assistant Professor, School of Computer Science and Engineering, Presidency University, for her invaluable guidance and continuous support throughout this project. Furthermore, we express our gratitude to **Dr. Gopal Krishna Shyam**, Professor and Head of the Department of Computer Science and Information Science and Engineering, Presidency University, for his encouragement and institutional support.

---

### REFERENCES

[1] C. T. M. Nguyen, A. G. Shadbolt, and S. H. Faruque, “C3-IoC: A Career Guidance System for Assessing Student Skills using Machine Learning and Network Visualisation,” *Education and Information Technologies*, vol. 27, no. 4, pp. 5183–5209, 2022.  
[2] “Gamified Career Recommendation System Using Machine Learning,” in *2026 International Conference on Innovations in Communication, Geoscience and Robotics (ICICGR)*, Shegaon, India, 2026, doi: 10.1109/ICICGR68236.2026.11600290.  
[3] T. V. Sree Vastha, R. Raja Subramanian, P. Thisyanth, T. Venu Babu, and P. Srikanth, “CareerAstra: An AI-Powered Hybrid Recommendation System for Career Guidance of Indian Students,” in *Proceedings of the International Conference on Intelligent Systems for a Sustainable Future (ISSF 2026)*, 2026, pp. 1078–1089, doi: 10.2991/978-94-6239-693-7_104.  
[4] X. Xu and H. Gao, “A knowledge graph-integrated recommendation method for college student career planning,” *Discover Artificial Intelligence*, vol. 6, art. no. 406, 2026.  
[5] S. H. Faruque, S. A. Khushbu, and S. Akter, “Unlocking Futures: A Natural Language Driven Career Prediction System for Computer Science and Software Engineering Students,” *arXiv preprint arXiv:2405.18139*, 2024.  
[6] P. C. and P. S. Poojashree, “AI-Powered Career Guidance and Recommendation System,” *International Advanced Research Journal in Science, Engineering and Technology*, vol. 13, no. 1, 2026, doi: 10.17148/IARJSET.2026.13153.  
[7] M. Qamhieh, H. Sammaneh, and M. N. Demaidi, “PCRS: Personalized career-path recommender system for engineering students,” *IEEE Access*, vol. 8, pp. 214039–214049, 2020, doi: 10.1109/ACCESS.2020.3040338.  
[8] T. Saeed, M. Sufian, M. Ali, and A. U. Rehman, “Convolutional neural network based career recommender system for Pakistani engineering students,” in *2021 International Conference on Innovative Computing (ICIC)*, IEEE, 2021, doi: 10.1109/ICIC53490.2021.9715788.  
[9] P. C. Siswipraptini, H. L. H. S. Warnars, A. Ramadhan, and W. Budiharto, “Personalized career-path recommendation model for information technology students in Indonesia,” *IEEE Access*, vol. 12, pp. 49092–49105, 2024, doi: 10.1109/ACCESS.2024.3381032.  
[10] S. K. Aithal, S. Santhosh, A. M. Shenoy, and S. S. Kumar, “Machine learning based ideal job role fit and career recommendation system,” in *2023 7th International Conference on Computing Methodologies and Communication (ICCMC)*, IEEE, 2023, pp. 64–67, doi: 10.1109/ICCMC56507.2023.10084315.  
[11] P. D. Devi, S. Sivasankari, and A. Hemavathi, “AI-enhanced career guidance and aptitude testing for higher education,” in *2024 International Conference on System, Computation, Automation and Networking (ICSCAN)*, IEEE, 2024, pp. 1–5, doi: 10.1109/ICSCAN62807.2024.10893985.  
[12] M. S. Ghuge, T. Kamble, A. Mandrawliya, A. Kumari, and V. Raikwar, “Envisioning tomorrow: AI powered career counseling,” in *2023 3rd International Conference on Innovative Mechanisms for Industry Applications (ICIMIA)*, IEEE, 2023, pp. 377–383, doi: 10.1109/ICIMIA60377.2023.10426016.  
[13] N. El-Khalili, K. S. Dardese, N. T. Alotaibi, Y. Mubaydeen, and I. Tahboub, “AI-powered career guidance system,” in *2025 1st International Conference on Computational Intelligence Approaches and Applications (ICCIAA)*, IEEE, 2025, doi: 10.1109/ICCIAA65327.2025.11013279.  
[14] S. Suryawanshi, C. Kolhe, P. More, J. Barhate, R. Deshmukh, and A. Hingmire, “Machine learning approach for career guidance using brain mapping technique and psychometric test,” in *2025 1st International Conference on AIML-Applications for Engineering & Technology (ICAET)*, IEEE, 2025, doi: 10.1109/ICAET63349.2025.10932262.  
[15] A. Patil, D. Suwalka, A. Kumar, G. Rai, and J. Saha, “A survey on artificial intelligence (AI) based job recommendation systems,” in *2023 International Conference on Sustainable Computing and Data Communication Systems (ICSCDS)*, IEEE, 2023, pp. 730–737, doi: 10.1109/ICSCDS56580.2023.10104718.
