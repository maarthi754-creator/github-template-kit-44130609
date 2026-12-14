
import streamlit as st
from summarizer import summarize_feedback

st.set_page_config(
    page_title="Course Feedback Summarizer",
    page_icon="📚",
    layout="centered"
)

st.title("📚 Course Feedback Summarizer")
st.write("AI-powered student feedback analysis")

st.divider()

st.subheader("📝 Enter Student Feedback")

feedback = st.text_area(
    "Paste your feedback below:",
    height=200,
    placeholder="Enter student feedback here..."
)

if st.button("✨ Summarize Feedback", use_container_width=True):

    if feedback.strip():

        with st.spinner("AI is analyzing feedback..."):

            try:
                result = summarize_feedback(feedback)

                st.success("Analysis completed successfully!")

                st.subheader("📊 Feedback Summary")
                st.markdown(result)

                st.download_button(
                    label="📥 Download Summary",
                    data=result,
                    file_name="feedback_summary.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.warning("Please enter feedback first.")

st.divider()
st.caption("Powered by Groq AI | Course Feedback Analysis")
