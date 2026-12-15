import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

# Load local environment variables
load_dotenv(override=True)

# Get Groq API key
api_key = os.getenv("GROQ_API_KEY")

# If not found locally, get it from Streamlit Secrets
if not api_key:
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except Exception:
        api_key = None

# Check API key
if not api_key or not api_key.startswith("gsk_"):
    raise ValueError(
        "Groq API key is missing or incorrectly configured. "
        "Check your .env file or Streamlit Secrets."
    )

# Connect to Groq
client = Groq(api_key=api_key)


def summarize_feedback(feedback):

    if not feedback.strip():
        return "No feedback provided."

    prompt = f"""
You are a course feedback analysis assistant.

Analyze the following student feedback.

Provide:
1. Overall Summary
2. Positive Feedback
3. Negative Feedback
4. Suggestions for Improvement
5. Final Conclusion

Use simple English and clear bullet points.

Student Feedback:
{feedback}
"""

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.5
        )

        return response.choices[0].message.content

    except Exception as error:
        return f"Error generating summary: {error}"
