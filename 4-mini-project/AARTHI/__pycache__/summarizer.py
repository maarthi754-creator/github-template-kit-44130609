import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def summarize_feedback(feedback):

    prompt = f"""
    Analyze the following student course feedback.

    Give:
    1. Overall summary
    2. Positive feedback
    3. Negative feedback
    4. Suggestions for improvement
    5. Overall conclusion

    Feedback:
    {feedback}
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.5
    )

    return response.choices[0].message.content
