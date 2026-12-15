import streamlit as st
import pandas as pd
from summarizer import summarize_feedback

st.set_page_config(
    page_title="Course Feedback Summarizer",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Course Feedback Summarizer")
st.write("Upload student feedback and generate an AI-powered summary.")

uploaded_file = st.file_uploader(
    "Upload your course_feedback.csv",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("Feedback Data")
    st.dataframe(df)

    if "faculty_rating" in df.columns:
        st.subheader("Faculty Rating")
        st.metric("Average Rating", round(df["faculty_rating"].mean(), 2))

    if "content_rating" in df.columns:
        st.subheader("Content Rating")
        st.metric("Average Rating", round(df["content_rating"].mean(), 2))

    if "comment" in df.columns:
        if st.button("Generate AI Summary"):
            with st.spinner("Analyzing feedback..."):
                try:
                    feedback = "\n".join(
                        df["comment"].dropna().astype(str).tolist()
                    )

                    result = summarize_feedback(feedback)

                    st.subheader("AI Feedback Summary")
                    st.write(result)

                except Exception as e:
                    st.error(f"Error: {e}")
else:
    st.info("Please upload your course_feedback.csv file.")
