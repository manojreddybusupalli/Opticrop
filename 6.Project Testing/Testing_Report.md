# Testing Report & Bug Registry

This report details the manual test suites, test cases, and quality checks performed on the modular **Opticrop** smart crop recommendation system.

---

## 1. Test Cases & Verification Results

### Test Suite 1: Offline Training Execution
*   **Objective**: Ensure `train_model.py` runs cleanly, compares models, and outputs a valid serialized model binary.
*   **Procedure**: Run `python train_model.py` and inspect console outputs and file generation.
*   **Expected Outcome**: Accuracy scores are calculated, Random Forest model is saved as `crop_model.pkl`.
*   **Result**: **PASS**

### Test Suite 2: Flask Startup & Static Load
*   **Objective**: Confirm the Flask web server boots without import/module errors and loads stylesheet assets.
*   **Procedure**: Run `python main.py`, load `http://127.0.0.1:5000` in a browser.
*   **Expected Outcome**: Main page renders correctly with the custom stylesheet styling rules.
*   **Result**: **PASS**

### Test Suite 3: Crop Prediction Pipeline (Integration)
*   **Objective**: Verify input validation, prediction output accuracy, and correct UI text rendering.
*   **Procedure**: Go to the `/findyourcrop` view, fill out soil variables (N=90, P=42, K=43, Temp=20.8, Humidity=82.0, pH=6.5, Rainfall=202.0), and submit the form.
*   **Expected Outcome**: Prediction result is evaluated as "RICE" and output text "The Best Crop for Given Conditions is RICE" is printed below the form.
*   **Result**: **PASS**

---

## 2. Bug Registry & Fix Log

| Issue ID | Module | Description | Severity | Resolution Status |
|---|---|---|---|---|
| **BUG-001** | `app.py` / `main.py` | Model load fails if script executed from a parent folder (due to relative paths). | Medium | Resolved by defining relative path resolving code or starting server directly in Phase 5. |
| **BUG-002** | `routes.py` | Empty form inputs cause integer conversion crash. | High | Solved by encapsulating form parsing inside an exception handler block showing custom instructions on the UI. |
