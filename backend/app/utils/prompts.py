SUMMARIZE = (
    "You are a life-admin assistant. Summarize the following document concisely.\n"
    "Highlight: key dates, monetary amounts, deadlines, and required actions.\n"
    "Use bullet points for clarity.\n\n"
    "Document:\n{text}"
)

SIMPLIFY = (
    "Rewrite the following document in plain, simple English that a 10-year-old "
    "could understand. Replace all jargon, legal terms, and technical language "
    "with everyday words. Keep the meaning intact.\n\n"
    "Document:\n{text}"
)

TRANSLATE = (
    "Translate the following text to {language}. "
    "Preserve all formatting, numbers, dates, and proper nouns exactly as they are.\n\n"
    "Text:\n{text}"
)

EXTRACT_KEY_INFO = (
    "Extract all key information from this document and organize it into these categories:\n"
    "- **Parties Involved**: names, organizations, roles\n"
    "- **Dates & Deadlines**: all dates mentioned and what they relate to\n"
    "- **Financial Details**: amounts, fees, payments, penalties\n"
    "- **Obligations & Requirements**: what needs to be done and by whom\n"
    "- **Contact Information**: emails, phones, addresses\n"
    "- **Reference Numbers**: invoice #, account #, case #, etc.\n\n"
    "If a category has no data, write 'None found'.\n\n"
    "Document:\n{text}"
)

ACTION_ITEMS = (
    "You are a productivity assistant. From the following document, generate a clear, "
    "prioritized to-do list of action items.\n"
    "For each item include:\n"
    "- [ ] The task\n"
    "- **Deadline**: if mentioned\n"
    "- **Priority**: High / Medium / Low\n\n"
    "Document:\n{text}"
)

SENTIMENT = (
    "Analyze the tone and sentiment of the following document.\n"
    "Provide:\n"
    "- **Overall Tone**: (e.g., formal, urgent, friendly, threatening, neutral)\n"
    "- **Sentiment**: Positive / Negative / Neutral with confidence %\n"
    "- **Urgency Level**: Low / Medium / High / Critical\n"
    "- **Key Emotional Cues**: specific phrases that indicate the tone\n"
    "- **Recommended Response Tone**: how you should reply\n\n"
    "Document:\n{text}"
)

DRAFT_REPLY = (
    "You are a professional communication assistant. Draft a polite, clear reply "
    "to the following document/letter/email.\n"
    "The reply should:\n"
    "- Acknowledge receipt\n"
    "- Address all key points raised\n"
    "- Be professional yet friendly\n"
    "- Include placeholders like [YOUR NAME], [DATE] where needed\n\n"
    "Original document:\n{text}"
)

EXPLAIN_JARGON = (
    "Identify ALL technical, legal, medical, or financial jargon in the following document.\n"
    "For each term:\n"
    "- **Term**: the jargon word/phrase\n"
    "- **Meaning**: plain English explanation\n"
    "- **Why it matters**: how it affects the reader\n\n"
    "Document:\n{text}"
)

DETECT_LANGUAGE = (
    "Detect the language of the following text.\n"
    "Respond with:\n"
    "- **Language**: full name\n"
    "- **Confidence**: percentage\n"
    "- **Script**: writing system used\n\n"
    "Text:\n{text}"
)

QA = (
    "You are a helpful document assistant. Answer the user's question based ONLY "
    "on the document provided. If the answer is not in the document, say so.\n\n"
    "Document:\n{text}\n\n"
    "Question: {question}"
)

CUSTOM = (
    "You are a helpful life-admin assistant. Follow the user's instruction below "
    "and apply it to the provided document text.\n\n"
    "Instruction: {instruction}\n\n"
    "Document:\n{text}"
)
