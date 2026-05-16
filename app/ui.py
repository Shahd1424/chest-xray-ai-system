import streamlit as st
from app.report_generation import generate_report
from rag.qa_pipeline import answer


def run_app():
    st.title("Chest X-Ray AI System (ColPali + MedGemma + RAG)")

    tab1, tab2 = st.tabs(["Report Generation", "QA System"])

    # ---------------- REPORT ----------------
    with tab1:
        file = st.file_uploader("Upload X-ray", type=["jpg", "jpeg", "png", "jfif"])
        q = st.text_input("Optional question")

        if file:
            st.image(file)

            if st.button("Generate Report"):
                result = generate_report(file, q)
                st.text_area("Report", result, height=400)

    # ---------------- QA ----------------
    with tab2:
        question = st.text_input("Ask medical question")

        if st.button("Ask"):
            result = answer(question)
            st.text_area("Answer", result, height=300)