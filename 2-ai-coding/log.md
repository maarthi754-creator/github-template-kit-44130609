
import re
from datetime import datetime
from pathlib import Path

import streamlit as st

LOG_FILE = Path("log.md")

# Sample invoice emails
SAMPLE_EMAILS = {
    "Email 1": """Subject: Invoice #1001
Name: Arun Kumar
Your payment of ₹12,500 has been received.
Date: 12/03/2025""",

    "Email 2": """Subject: Payment Confirmation
Dear Priya Sharma,
We have received your payment of Rs. 4,999.50 on 5 January 2025.
Thank you!""",

    "Email 3": """Subject: Invoice #1003
Customer Name: John Smith
Total: $1,250.00
Invoice Date: 2025-02-18""",

    "Email 4": """Subject: Payment Reminder
Billed To: Meena Iyer
Amount Due: INR 8,750
Due Date: March 30, 2025""",

    "Email 5": """Subject: Receipt
Client: David Raj
Payment: USD 300
Date: 07-11-2025""",
}

# Extraction logic
MONTHS = "Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec"
CURRENCY = r"(?:₹|Rs\.?|INR|USD|\$)"


def extract_name(text):
    labeled = re.search(
        r"(?:customer|client|billed to|bill to|name)\s*[:\-]\s*([A-Za-z][A-Za-z .]+)",
        text,
        re.IGNORECASE,
    )

    if labeled:
        return labeled.group(1).strip()

    dear = re.search(
        r"Dear\s+([A-Za-z][A-Za-z .]+?)\s*[,\n]",
        text,
        re.IGNORECASE,
    )

    if dear:
        return dear.group(1).strip()

    return "Not found"


def extract_payment(text):
    pattern = rf"{CURRENCY}\s?\d[\d,]*(?:\.\d{{1,2}})?"
    match = re.search(pattern, text, re.IGNORECASE)

    return match.group(0).strip() if match else "Not found"


def extract_date(text):
    patterns = [
        r"\b\d{4}-\d{2}-\d{2}\b",
        r"\b\d{1,2}[/-]\d{1,2}[/-]\d{4}\b",
        rf"\b\d{{1,2}}\s+(?:{MONTHS})[a-z]*\s+\d{{4}}\b",
        rf"\b(?:{MONTHS})[a-z]*\s+\d{{1,2}},?\s+\d{{4}}\b",
    ]

    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            return match.group(0)

    return "Not found"


def extract_all(text):
    return {
        "Name": extract_name(text),
        "Payment": extract_payment(text),
        "Date": extract_date(text),
    }


# Save results in log.md
def write_log(email_text, result):

    if not LOG_FILE.exists() or LOG_FILE.read_text(
        encoding="utf-8"
    ).strip() == "":
        LOG_FILE.write_text("# Extraction Log\n\n", encoding="utf-8")

    entry = (
        f"## Run at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        f"**Input email:**\n\n```\n{email_text.strip()}\n```\n\n"
        f"**Extracted result:**\n\n"
        f"| Field | Value |\n|---|---|\n"
        f"| Name | {result['Name']} |\n"
        f"| Payment | {result['Payment']} |\n"
        f"| Date | {result['Date']} |\n\n---\n\n"
    )

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(entry)


# Streamlit application
st.set_page_config(
    page_title="Email Invoice Extractor",
    page_icon="📧"
)

st.title("📧 Email / Invoice Data Extractor")

st.write(
    "Paste one email at a time. "
    "The app extracts Name, Payment and Date "
    "and saves the result in log.md."
)

with st.sidebar:
    st.header("Sample Emails")
    st.caption("Copy sample emails one by one.")

    for title, body in SAMPLE_EMAILS.items():
        with st.expander(title):
            st.code(body, language=None)


email_text = st.text_area(
    "Paste email text here",
    height=220
)

if st.button("Extract"):

    if not email_text.strip():
        st.warning("Please paste an email first.")

    else:
        result = extract_all(email_text)

        st.success("Extraction complete!")

        c1, c2, c3 = st.columns(3)

        c1.metric("Name", result["Name"])
        c2.metric("Payment", result["Payment"])
        c3.metric("Date", result["Date"])

        st.json(result)

        write_log(email_text, result)

        st.info("Result saved to log.md")


with st.expander("View log.md"):

    if LOG_FILE.exists():
        st.markdown(LOG_FILE.read_text(encoding="utf-8"))

    else:
        st.write("No log yet.")
## Run at 2026-12-16 15:41:28

**Input email:**

```
Subject: Invoice #1001
Name: Arun Kumar
Your payment of ₹12,500 has been received.
Date: 12/03/2025
```

**Extracted result:**

| Field | Value |
|---|---|
| Name | Arun Kumar |
| Payment | ₹12,500 |
| Date | 12/03/2025 |

---

