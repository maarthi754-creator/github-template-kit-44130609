import streamlit as st
import re
from datetime import datetime

st.set_page_config(
    page_title="Invoice Email Extractor",
    page_icon="📧",
    layout="centered"
)

st.title("📧 Invoice Email Data Extraction")
st.write("Extract customer name, payment amount and invoice date.")

st.info("Paste one invoice email at a time.")

email = st.text_area(
    "Enter Invoice Email",
    height=200,
    placeholder="Paste your invoice email here..."
)

def extract_details(email):

    name = re.search(
        r"Name\s*:\s*(.+)",
        email,
        re.IGNORECASE
    )

    payment = re.search(
        r"(?:Payment|Amount)\s*:\s*₹?\s*([\d,]+(?:\.\d{2})?)",
        email,
        re.IGNORECASE
    )

    date = re.search(
        r"Date\s*:\s*(.+)",
        email,
        re.IGNORECASE
    )

    return {
        "Customer Name": name.group(1).strip() if name else "Not found",
        "Payment": payment.group(1).strip() if payment else "Not found",
        "Date": date.group(1).strip() if date else "Not found"
    }


if st.button("Extract Details"):

    if email.strip():

        result = extract_details(email)

        st.subheader("Extraction Results")

        st.write("**Customer Name:**", result["Customer Name"])
        st.write("**Payment:**", result["Payment"])
        st.write("**Date:**", result["Date"])

        with open("log.md", "a", encoding="utf-8") as file:
            file.write("\n## Invoice Extraction\n")
            file.write(f"- Customer Name: {result['Customer Name']}\n")
            file.write(f"- Payment: {result['Payment']}\n")
            file.write(f"- Date: {result['Date']}\n")
            file.write(f"- Extracted At: {datetime.now()}\n")

        st.success("Results successfully saved in log.md!")

    else:
        st.warning("Please paste an invoice email first.")