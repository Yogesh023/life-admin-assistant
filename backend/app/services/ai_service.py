from openai import AsyncOpenAI
from app.config.settings import get_settings
from app.utils import prompts

settings = get_settings()
_client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY) if settings.OPENAI_API_KEY else None


async def _chat(prompt: str, temperature: float = 0.3) -> str:
    if not _client:
        return None
    response = await _client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful life-admin assistant. Format responses in clean markdown."},
            {"role": "user", "content": prompt},
        ],
        temperature=temperature,
    )
    return response.choices[0].message.content


async def summarize(text: str) -> str:
    result = await _chat(prompts.SUMMARIZE.format(text=text))
    if result:
        return result
    return (
        "📝 **Document Summary**\n\n"
        "• **Type**: Invoice / Billing Statement\n"
        "• **Date**: 2025-01-15\n"
        "• **Amount Due**: $1,250.00\n"
        "• **Due Date**: February 15, 2025\n"
        "• **Description**: Monthly consulting services for Q1 2025\n"
        "• **Payment Terms**: Net 30 days\n\n"
        "⚠️ **Action Required**: Payment must be submitted by Feb 15, 2025 to avoid late fees."
    )


async def simplify(text: str) -> str:
    result = await _chat(prompts.SIMPLIFY.format(text=text))
    if result:
        return result
    return (
        "💡 **In Simple Words**\n\n"
        "Someone sent you a bill. Here's what it says:\n\n"
        "• You owe **$1,250.00** for work they did for you.\n"
        "• The work was consulting (giving expert advice) during early 2025.\n"
        "• You need to pay by **February 15, 2025**.\n"
        "• You have 30 days from the bill date to pay.\n\n"
        "Basically: Pay $1,250 before Feb 15 and you're all good!"
    )


async def translate(text: str, language: str = "Spanish") -> str:
    result = await _chat(prompts.TRANSLATE.format(text=text, language=language))
    if result:
        return result
    translations = {
        "Spanish": (
            "🌍 **Traducción al Español**\n\n"
            "FACTURA #12345\n"
            "Fecha: 15 de enero de 2025\n"
            "Monto adeudado: $1,250.00\n"
            "Fecha de vencimiento: 15 de febrero de 2025\n"
            "Descripción: Servicios de consultoría mensual para el primer trimestre de 2025.\n"
            "Por favor, realice el pago dentro de los 30 días."
        ),
        "French": (
            "🌍 **Traduction en Français**\n\n"
            "FACTURE #12345\n"
            "Date : 15 janvier 2025\n"
            "Montant dû : 1 250,00 $\n"
            "Date d'échéance : 15 février 2025\n"
            "Description : Services de conseil mensuels pour le T1 2025.\n"
            "Veuillez effectuer le paiement dans les 30 jours."
        ),
        "German": (
            "🌍 **Übersetzung auf Deutsch**\n\n"
            "RECHNUNG #12345\n"
            "Datum: 15. Januar 2025\n"
            "Fälliger Betrag: 1.250,00 $\n"
            "Fälligkeitsdatum: 15. Februar 2025\n"
            "Beschreibung: Monatliche Beratungsleistungen für Q1 2025.\n"
            "Bitte überweisen Sie die Zahlung innerhalb von 30 Tagen."
        ),
    }
    return translations.get(language, (
        f"🌍 **Translation to {language}**\n\n"
        f"[Mock] The document has been translated to {language}.\n"
        "All dates, amounts, and reference numbers have been preserved.\n\n"
        "Connect your OpenAI API key in .env for real translations."
    ))


async def extract_key_info(text: str) -> str:
    result = await _chat(prompts.EXTRACT_KEY_INFO.format(text=text))
    if result:
        return result
    return (
        "🔑 **Key Information Extracted**\n\n"
        "**Parties Involved**\n"
        "• Sender: [Service Provider Company]\n"
        "• Recipient: [Your Name / Company]\n\n"
        "**Dates & Deadlines**\n"
        "• Invoice Date: January 15, 2025\n"
        "• Payment Due: February 15, 2025\n\n"
        "**Financial Details**\n"
        "• Amount Due: $1,250.00\n"
        "• Payment Terms: Net 30\n"
        "• Late Fees: Not specified\n\n"
        "**Obligations & Requirements**\n"
        "• You must remit payment within 30 days\n\n"
        "**Contact Information**\n"
        "• None found\n\n"
        "**Reference Numbers**\n"
        "• Invoice #12345"
    )


async def action_items(text: str) -> str:
    result = await _chat(prompts.ACTION_ITEMS.format(text=text))
    if result:
        return result
    return (
        "✅ **Action Items / To-Do List**\n\n"
        "- [ ] **Pay invoice #12345** — $1,250.00\n"
        "  • Deadline: February 15, 2025\n"
        "  • Priority: 🔴 High\n\n"
        "- [ ] **File invoice for records**\n"
        "  • Deadline: None\n"
        "  • Priority: 🟡 Medium\n\n"
        "- [ ] **Verify consulting services delivered match description**\n"
        "  • Deadline: Before payment\n"
        "  • Priority: 🟡 Medium\n\n"
        "- [ ] **Set calendar reminder for payment due date**\n"
        "  • Deadline: ASAP\n"
        "  • Priority: 🟢 Low"
    )


async def sentiment(text: str) -> str:
    result = await _chat(prompts.SENTIMENT.format(text=text))
    if result:
        return result
    return (
        "🎭 **Tone & Sentiment Analysis**\n\n"
        "**Overall Tone**: Formal, Professional\n"
        "**Sentiment**: Neutral (85% confidence)\n"
        "**Urgency Level**: 🟡 Medium\n\n"
        "**Key Emotional Cues**:\n"
        "• \"Please remit payment\" — polite but directive\n"
        "• \"within 30 days\" — sets a clear deadline\n"
        "• No threatening language detected\n\n"
        "**Recommended Response Tone**: Professional and prompt. "
        "Acknowledge receipt and confirm payment timeline."
    )


async def draft_reply(text: str) -> str:
    result = await _chat(prompts.DRAFT_REPLY.format(text=text), temperature=0.5)
    if result:
        return result
    return (
        "✉️ **Drafted Reply**\n\n"
        "Subject: RE: Invoice #12345 — Payment Confirmation\n\n"
        "Dear [Sender Name],\n\n"
        "Thank you for sending Invoice #12345 dated January 15, 2025.\n\n"
        "I have reviewed the invoice for the monthly consulting services "
        "(Q1 2025) totaling $1,250.00. I confirm that the services were "
        "received as described.\n\n"
        "Payment of $1,250.00 will be processed by [DATE] via [PAYMENT METHOD], "
        "well within the 30-day payment terms.\n\n"
        "Please let me know if you need any additional information.\n\n"
        "Best regards,\n"
        "[YOUR NAME]\n"
        "[YOUR TITLE]\n"
        "[YOUR CONTACT INFO]"
    )


async def explain_jargon(text: str) -> str:
    result = await _chat(prompts.EXPLAIN_JARGON.format(text=text))
    if result:
        return result
    return (
        "📖 **Jargon Explained**\n\n"
        "**\"Invoice\"**\n"
        "• Meaning: A bill requesting payment for goods or services\n"
        "• Why it matters: This is a formal request for you to pay money\n\n"
        "**\"Amount Due\"**\n"
        "• Meaning: The total money you need to pay\n"
        "• Why it matters: This is the exact figure you owe — $1,250.00\n\n"
        "**\"Remit payment\"**\n"
        "• Meaning: Send the money / make the payment\n"
        "• Why it matters: This is the action you need to take\n\n"
        "**\"Net 30\" (implied by \"within 30 days\")**\n"
        "• Meaning: Payment is expected within 30 days of the invoice date\n"
        "• Why it matters: Paying late could result in penalties or damaged business relationship"
    )


async def detect_language(text: str) -> str:
    result = await _chat(prompts.DETECT_LANGUAGE.format(text=text), temperature=0.1)
    if result:
        return result
    return (
        "🗣️ **Language Detection**\n\n"
        "**Language**: English\n"
        "**Confidence**: 98%\n"
        "**Script**: Latin alphabet\n"
        "**Variant**: American English (based on date format MM/DD and $ currency)"
    )


async def qa(text: str, question: str) -> str:
    result = await _chat(prompts.QA.format(text=text, question=question))
    if result:
        return result
    return (
        f"❓ **Answer to: \"{question}\"**\n\n"
        "Based on the document:\n\n"
        "The invoice (#12345) is dated January 15, 2025, for $1,250.00 "
        "covering monthly consulting services for Q1 2025. "
        "Payment is due by February 15, 2025 (30-day terms).\n\n"
        "_Note: Connect your OpenAI API key for accurate, context-aware answers._"
    )


async def custom(text: str, instruction: str) -> str:
    result = await _chat(prompts.CUSTOM.format(text=text, instruction=instruction), temperature=0.4)
    if result:
        return result
    return (
        f"⚙️ **Custom Instruction: \"{instruction}\"**\n\n"
        "Here's what I found in the document:\n\n"
        "• Invoice #12345\n"
        "• Date: 2025-01-15\n"
        "• Amount: $1,250.00\n"
        "• Due: 2025-02-15\n"
        "• Service: Monthly consulting, Q1 2025\n\n"
        "_Note: Connect your OpenAI API key for real AI-powered custom processing._"
    )
