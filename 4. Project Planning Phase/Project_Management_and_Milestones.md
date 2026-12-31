# Project Management and Milestones

This document charts the timeline, scheduling milestones, and work breakdown for the **Opticrop** crop prediction project.

---

## 1. Project Timeline & Milestones

The project was executed through several structured iterations:

| Milestone ID | Phase | Key Objective | Deliverables | Status |
|---|---|---|---|---|
| **M1** | Ideation & Planning | Define project scopes, select ML dataset, and draft SRS documents | Proposal & Requirements | Complete |
| **M2** | Architecture Design | Plan the code structure, flowcharts, and system layout | Mermaid UMLs & Wireframes | Complete |
| **M3** | Model Development | Train the classifiers (K-Means, Logistic Regression, Random Forest) | `train_model.py`, model binary | Complete |
| **M4** | Interface Design | Build clean HTML views and custom responsive styles | CSS sheets, Web Views | Complete |
| **M5** | Code Modularization | Reorganize files into modular package layout | Phase 5 folder setup | Complete |
| **M6** | System Integration | Merge the prediction engine with the Flask view controllers | `main.py`, router links | Complete |
| **M7** | Verification & Docs | Execute manual verification scenarios and draft manuals | Bug reports & final guides | Complete |

---

## 2. Work Breakdown Structure (WBS)

*   **1. Project Preparation**
    *   Research crop recommendations models.
    *   Acquire the Kaggle Crop Recommendation dataset.
*   **2. Machine Learning Pipeline**
    *   Preprocess missing data.
    *   Train classifiers and compare accuracy metrics.
    *   Serialize model to `crop_model.pkl`.
*   **3. Web Application Development**
    *   Develop web templates.
    *   Write views to fetch input parameters and invoke scikit-learn models.
*   **4. Structuring and Delivery**
    *   Perform code division into `app/`, `api/`, and `core/` modules.
    *   Assemble phase documentation files.
