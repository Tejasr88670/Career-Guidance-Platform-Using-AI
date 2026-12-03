# Career Guidance Platform Using AI

An intelligent, web-based career exploration and recommendation platform powered by Machine Learning. The application evaluates student academic profiles, skills, and personal interests across seven core dimensions to predict the best-fitting career direction, match probability score, tailored skill sets, and a structured 4-step learning roadmap.

---

## Key Features

1. **AI / ML Career Prediction**: Uses a trained **Random Forest Classifier** trained on 7 feature dimensions to accurately predict career roles (Data Scientist, ML Engineer, AI Engineer, Software Developer, Data Analyst, UI/UX Designer, Cybersecurity Analyst, Cloud Engineer).
2. **Confidence Match Scoring**: Calculates model prediction probability using `predict_proba()`.
3. **Dynamic Skills & Action Roadmaps**: Generates domain-tailored technical competencies and structured 4-step action plans for each predicted career.
4. **Student Academic Profile**: Captures age, education level, degree, branch/specialization, and CGPA (0.0 to 10.0 scale).
5. **Interactive Assessment**: 7-question questionnaire with a real-time progress bar and scale ratings from 1 (Very Low) to 5 (Very High).
6. **Student Dashboard**: Tracks assessment history, latest recommendation, match confidence metrics, and academic profile snapshot.
7. **Dual-Engine Database Layer**: Automatically connects to **MySQL** if configured; seamlessly falls back to **SQLite** (`career_guidance.db`) with zero configuration required.

---

## System Architecture & Workflow

```mermaid
flowchart LR
    A["1. Home Page (index.html)"] --> B["2. Register (register.html)"]
    B --> C["3. Login (login.html)"]
    C --> D["4. Academic Profile (profile.html)"]
    D --> E["5. Career Assessment (assessment.html)"]
    E --> F["6. ML Model (career_model.pkl)"]
    F --> G["7. Recommendation Report (recommendation.html)"]
    G --> H["8. Student Dashboard (dashboard.html)"]
```

---

## Directory Structure

```
career_guidance_ai/
│
├── app.py                     # Main Flask web application
├── database.py                # Dual MySQL / SQLite database layer
├── train_model.py             # ML model training and evaluation script
├── test_model.py              # Standalone model test script
├── career_model.pkl           # Trained Random Forest model
├── career_dataset.csv         # 200-sample balanced dataset
├── requirements.txt           # Python dependencies
├── README.md                  # Project documentation
│
├── templates/
│   ├── index.html             # Homepage with platform overview
│   ├── register.html          # Student account registration
│   ├── login.html             # Student authentication
│   ├── profile.html           # Academic details entry
│   ├── assessment.html        # 7-question career assessment
│   ├── recommendation.html    # AI recommendation & action roadmap
│   └── dashboard.html         # Student portal & prediction history
│
└── static/
    └── style.css              # Unified responsive design stylesheet
```

---

## Machine Learning Model Details

- **Algorithm**: Random Forest Classifier (`n_estimators=100, random_state=42`)
- **Features (7 Dimensions)**:
  1. `programming` (Rating 1 - 5)
  2. `mathematics` (Rating 1 - 5)
  3. `communication` (Rating 1 - 5)
  4. `ai_interest` (Rating 1 - 5)
  5. `data_analysis` (Rating 1 - 5)
  6. `creativity` (Rating 1 - 5)
  7. `problem_solving` (Rating 1 - 5)
- **Target Roles (8 Classes)**:
  - Data Scientist
  - Machine Learning Engineer
  - AI Engineer
  - Software Developer
  - Data Analyst
  - UI UX Designer
  - Cybersecurity Analyst
  - Cloud Engineer
- **Model Evaluation**:
  - Test Accuracy: **85.0% - 90.0%**
  - Stratified 80/20 train/test evaluation with macro and weighted precision/recall metrics.

---

## Quick Start / How to Run

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. (Optional) Re-train the Machine Learning Model
```bash
python train_model.py
```

### 3. Run the Flask Web Application
```bash
python app.py
```
Open your browser and navigate to:
```
http://127.0.0.1:5000
```

---

## Database Configuration

The application uses an automatic hybrid database manager:

- **Zero-Config Default (SQLite)**: If MySQL is not running or credentials are not provided, the application automatically uses SQLite (`career_guidance.db`). Tables are created automatically on first run.
- **MySQL Mode**: To use MySQL, set the standard environment variables:
  ```bash
  # PowerShell
  $env:MYSQL_HOST = "localhost"
  $env:MYSQL_USER = "root"
  $env:MYSQL_PASSWORD = "your_mysql_password"
  $env:MYSQL_DATABASE = "career_guidance"
  ```
  The app will automatically detect MySQL, verify the connection, create the `career_guidance` schema and all 4 tables (`users`, `profiles`, `assessments`, `recommendations`), and persist data there.
