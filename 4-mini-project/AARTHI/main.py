import streamlit as st
import pandas as pd
from summarizer import summarize_feedback

st.set_page_config(
    page_title="Course Feedback Summarizer",
    page_icon="📚",
    layout="centered"
)

st.title("📚 Course Feedback Summarizer")

st.write(
    "Upload student feedback or paste comments "
    "to generate an AI-powered summary."
)

option = st.radio(
    "Choose your input method:",
    ["Paste Feedback", "Upload CSV"]
)

feedback = ""

if option == "Paste Feedback":

    feedback = st.text_area(
        "Enter student feedback:",
        height=200
    )

else:

    uploaded_file = st.file_uploader(
        "Upload your feedback CSV file",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:
            df = pd.read_csv(uploaded_file)

            st.write("Uploaded Feedback Data:")
            st.dataframe(df)

            columns = df.select_dtypes(
                include=["object"]
            ).columns.tolist()

            if columns:

                column = st.selectbox(
                    "Select the feedback column:",
                    columns
                )

                feedback = "\n".join(
                    df[column].dropna().astype(str)
                )

            else:
                st.warning(
                    "No text column found in the CSV."
                )

        except Exception as error:
            st.error(f"Error reading CSV: {error}")


if st.button("Generate AI Summary"):

    if feedback.strip():

        with st.spinner("Analyzing feedback..."):

            result = summarize_feedback(feedback)

        st.subheader("AI Feedback Summary")
        st.write(result)

        st.download_button(
            "Download Summary",
            result,
            file_name="feedback_summary.txt"
        )

    else:

        st.warning("Please provide feedback first.")
