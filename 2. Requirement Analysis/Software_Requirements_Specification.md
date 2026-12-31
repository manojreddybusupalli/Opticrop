# Software Requirements Specification (SRS)

## 1. Introduction
This SRS document outlines the functional and non-functional requirements for the **Opticrop** smart crop recommendation system.

## 2. Overall Description
The application utilizes soil parameters and meteorological inputs to recommend the best-suited crop for cultivation, reducing guesswork and boosting productivity.

## 3. System Requirements
### 3.1 Software Dependencies
*   **Operating System**: Cross-platform (Windows, macOS, Linux)
*   **Language**: Python 3.9+
*   **Web Framework**: Flask 2.x/3.x
*   **Machine Learning**: Scikit-Learn, Pandas, NumPy, Joblib

### 3.2 Data Specifications
The input features required by the system are:
1.  **Nitrogen (N)**: Soil nitrogen level (integer).
2.  **Phosphorus (P)**: Soil phosphorus level (integer).
3.  **Potassium (K)**: Soil potassium level (integer).
4.  **Temperature**: Environmental temperature in Celsius (float).
5.  **Humidity**: Relative humidity percentage (float).
6.  **pH**: Soil pH value (float).
7.  **Rainfall**: Rainfall in mm (float).

---

## 4. Functional Requirements
*   **User Interface**: Home page, About page, and Crop prediction input form.
*   **Model Prediction**: Process soil parameters, run model inference on the pre-trained classifier, and display the predicted crop.
*   **Model Training Module**: An offline training script (`train_model.py`) to process the historical crop recommendation dataset and save model weights.

## 5. Non-Functional Requirements
*   **Performance**: Recommendation inference response in under 100ms.
*   **Accuracy**: ML model accuracy of at least 95%.
*   **Usability**: Simple form fields with clear error handling for invalid input data.
