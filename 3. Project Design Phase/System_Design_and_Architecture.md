# System Design and Architecture

This document describes the high-level architecture, directory layout, and design methodologies of the **Opticrop** crop prediction system.

---

## 1. System Architecture Diagram

```mermaid
graph TD
    Client[Web Browser Client] -->|HTTP POST Request| FlaskRoute[Flask Routing: /predict]
    FlaskRoute -->|Parses Form Data| PredictCore[Core Module: Prediction Wrapper]
    PredictCore -->|Inference| MLModel[ML Classifier: crop_model.pkl]
    MLModel -->|Prediction Label| PredictCore
    PredictCore -->|Context Data| Templates[Jinja2 HTML Templates]
    Templates -->|HTML Rendered Output| Client
    TrainScript[train_model.py] -->|Trains on CSV| MLModel
```

---

## 2. Directory Layout & Module Responsibilities

The project is structured according to the modular phase-based approach:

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

## 3. Machine Learning Model Design

Opticrop uses a classification pipeline:
*   **Classifier**: Random Forest Classifier vs. Logistic Regression comparison (saves the highest accuracy model).
*   **Feature Matrix**: 7-dimensional soil & weather characteristics vector.
*   **Target Vector**: Name of the ideal crop to cultivate.
*   **Weights Storage**: Serialized using Joblib (`crop_model.pkl`).
