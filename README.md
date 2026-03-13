# AI Medical Report Simplifier

## Project Overview

Medical reports often contain complex clinical terminology that can be difficult for patients to understand.
This project builds an **AI-powered healthcare assistant** that converts technical medical reports into **simple, patient-friendly explanations**.

The system detects medical entities from a report and explains them in simple language while highlighting any potentially serious conditions.

---

## Objective

The objective of this project is to develop a tool that:

* Accepts medical report text as input
* Detects medical entities such as diseases and symptoms
* Converts complex medical terminology into simple explanations
* Identifies potentially serious health conditions
* Displays results through an easy-to-use interface

---

## Technologies Used

* **Python**
* **SciSpaCy** – for biomedical entity recognition
* **spaCy** – natural language processing
* **Streamlit** – user interface for the application

---

## System Architecture

Medical Report Input
↓
Medical Entity Extraction (SciSpaCy)
↓
Medical Term Simplification
↓
Risk Detection
↓
Patient-Friendly Explanation Output

---

## Project Structure

```
AI_Medical_Report_Simplifier
│
├── app.py
├── entity_extractor.py
├── simplifier.py
├── risk_detector.py
│
├── requirements.txt
├── sample_reports.txt
├── README.md
└── architecture_diagram.png
```

---

## How to Run the Project

### 1. Install Required Libraries

```
pip install -r requirements.txt
```

### 2. Run the Application

```
python -m streamlit run app.py
```

### 3. Open the Application

After running the command, open the browser at:

```
http://localhost:8501
```

---

## Example Input

```
Patient presents with dyspnea and tachycardia. ECG shows abnormal ST elevation.
```

---

## Example Output

**Detected Medical Terms**

* dyspnea
* tachycardia
* ECG
* ST elevation

**Simplified Explanation**

* dyspnea → difficulty breathing
* tachycardia → fast heart rate
* ECG → heart monitoring test

**Risk Analysis**

No immediate critical condition detected.

---

## Sample Test Reports

The file `sample_reports.txt` contains example reports used for testing:

* Dyspnea and tachycardia case
* Hypertension and cholesterol case
* Myocardial infarction case

---

## Deliverables

This project includes:

* Working Streamlit application
* Medical entity extraction
* Simplified explanations of medical terms
* Risk detection for critical conditions
* Documentation and architecture diagram

---

## Conclusion

The AI Medical Report Simplifier helps bridge the gap between medical professionals and patients by converting complex medical language into understandable explanations. This tool demonstrates how AI and NLP can be applied in healthcare to improve accessibility and patient understanding.
