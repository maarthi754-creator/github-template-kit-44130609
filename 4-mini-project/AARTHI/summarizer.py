import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv(override=True)


def summarize_feedback(feedback):

    if not feedback.strip():
        return "No feedback provided."

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        try:
            api_key = st.secrets["GROQ_API_KEY"]
        except Exception:
            api_key = None

    if not api_key:
        return "Groq API key is missing. Please configure it in Streamlit Secrets."

    try:
        client = Groq(api_key=api_key)

        prompt = f"""
        Analyze the following student course feedback.

        Provide:
        1. Overall Summary
        2. Positive Feedback
        3. Negative Feedback
        4. Suggestions for Improvement
        5. Final Conclusion

        Use simple English.

        Student Feedback:
        {feedback}
        """

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.5
        )

        return response.choices[0].message.content

    except Exception as error:
        return f"Error generating summary: {error}"
