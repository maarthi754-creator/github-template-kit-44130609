
from summarizer import summarize_feedback

feedback = "The teaching is good, but practical sessions should be improved."

print("Connecting to Groq AI...")

result = summarize_feedback(feedback)

print("\nAI Feedback Summary:")
print(result)
