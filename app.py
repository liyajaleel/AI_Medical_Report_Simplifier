import streamlit as st
from entity_extractor import extract_entities
from simplifier import simplify_report
from risk_detector import detect_risk

st.title("🩺 AI Medical Report Simplifier")

st.write("Enter a medical report to convert it into patient-friendly language.")

report = st.text_area("Medical Report")

if st.button("Simplify Report"):

    if report.strip() == "":
        st.warning("Please enter a medical report.")
    else:

        entities = extract_entities(report)

        simplified = simplify_report(report)

        risk = detect_risk(report)

        st.subheader("🔬 Detected Medical Terms")
        st.write(entities)

        st.subheader("📄 Simplified Explanation")
        st.write(simplified)

        st.subheader("⚠ Risk Analysis")
        st.write(risk)