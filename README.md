# Opticrop — Smart Crop Recommendation System

A premium agricultural decision-support web application that assists farmers in selecting the best-suited crop. By analyzing soil nutrients and climate parameters, Opticrop delivers precise, high-yield predictions—all packaged within a clean, modern web interface.

---

## 1. Project Summary
Opticrop utilizes machine learning classification algorithms (Random Forest) trained on historical agricultural soil profiles to predict the optimal crop. The system accepts seven key soil and environmental parameters:
*   **Nitrogen (N)**, **Phosphorus (P)**, and **Potassium (K)** soil compositions.
*   **Temperature** and **Relative Humidity** levels.
*   **pH** acidity value of the soil.
*   **Rainfall** volume in millimeters.

---

## 2. Directory Layout & Repository Structure
Following structured project lifecycle guidelines, the repository is organized into distinct phases:

```
opticrop/
├── 1. Brainstorming & Ideation/              # Core project proposals
├── 2. Requirement Analysis/                  # Software requirements documentation
├── 3. Project Design Phase/                  # Diagrams and architectural guides
├── 4. Project Planning Phase/                # Project timelines and milestones
├── 5. Project Development Phase/             # CENTRAL CODEBASE
│   ├── app/                                  # Application packages
│   │   ├── __init__.py                       # Package entry, sets up Flask instance
│   │   ├── api/
│   │   │   └── routes.py                     # Views, form handlers, and controllers
│   │   └── core/
│   │       └── prediction.py                 # ML model loader and predictor wrapper
│   ├── dataset/
│   │   └── Crop_recommendation.csv           # Crop classification dataset
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css                     # Custom styling rules
│   │   └── images/                           # System image assets
│   ├── templates/
│   │   ├── about.html                        # Information page
│   │   ├── findyourcrop.html                 # Prediction workspace form
│   │   └── home.html                         # Home dashboard landing page
│   ├── main.py                               # Server startup entry point
│   ├── requirements.txt                      # Python dependencies
│   ├── train_model.py                        # Model trainer script
│   └── crop_model.pkl                        # Trained Random Forest classifier
├── 6.Project Testing/                        # Verification matrices & Bug reports
├── 7.Project Documentation/                  # Installation guides and user manuals
├── 8.Project Demonstration/                  # Video walkthrough and presentation materials
└── README.md                                 # Primary repository overview
```

---

## 3. Technology Stack & Dependencies
*   **Backend framework**: Python 3.9+ / Flask
*   **Data Processing**: Pandas / NumPy
*   **Machine Learning**: Scikit-Learn (Random Forest & Logistic Regression)
*   **Model Serialization**: Joblib

---

## 4. Installation & Setup

### Step 1: Open the Development Directory
All source code files reside in the `5. Project Development Phase` folder:
```bash
cd "5. Project Development Phase"
```

### Step 2: Initialize Virtual Environment
Initialize a clean Python virtual environment to manage dependencies:
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Package Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Boot the Server
Start the Flask application server:
```bash
python main.py
```
Open `http://127.0.0.1:5000` in your web browser.
