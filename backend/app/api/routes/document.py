from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from app.services import ocr_service, ai_service, doc_parser
from app.config.database import documents_collection
from datetime import datetime, timezone

router = APIRouter(prefix="/documents", tags=["documents"])

IMAGE_TYPES = {"image/png", "image/jpeg", "image/webp", "application/pdf"}
DOC_TYPES = {
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": "excel",
    "application/vnd.ms-excel": "excel",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": "docx",
    "application/msword": "docx",
    "text/csv": "csv",
    "text/plain": "text",
}
ALLOWED_TYPES = IMAGE_TYPES | DOC_TYPES.keys()


class ProcessRequest(BaseModel):
    text: str
    action: str = "summarize"
    language: str = "Spanish"
    question: str = ""
    instruction: str = ""


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(400, f"Unsupported file type: {file.content_type}")

    content = await file.read()

    if file.content_type in IMAGE_TYPES:
        extracted = await ocr_service.extract_text(content, file.content_type)
    else:
        doc_type = DOC_TYPES[file.content_type]
        parsers = {
            "excel": doc_parser.extract_excel,
            "docx": doc_parser.extract_docx,
            "csv": doc_parser.extract_csv,
            "text": doc_parser.extract_text_file,
        }
        extracted = parsers[doc_type](content)

    record = {
        "filename": file.filename,
        "content_type": file.content_type,
        "extracted_text": extracted,
        "created_at": datetime.now(timezone.utc),
    }
    result = await documents_collection.insert_one(record)

    return {
        "id": str(result.inserted_id),
        "filename": file.filename,
        "extracted_text": extracted,
    }


@router.post("/process")
async def process_text(req: ProcessRequest):
    actions = {
        "summarize": lambda: ai_service.summarize(req.text),
        "simplify": lambda: ai_service.simplify(req.text),
        "translate": lambda: ai_service.translate(req.text, req.language),
        "extract_key_info": lambda: ai_service.extract_key_info(req.text),
        "action_items": lambda: ai_service.action_items(req.text),
        "sentiment": lambda: ai_service.sentiment(req.text),
        "draft_reply": lambda: ai_service.draft_reply(req.text),
        "explain_jargon": lambda: ai_service.explain_jargon(req.text),
        "detect_language": lambda: ai_service.detect_language(req.text),
        "qa": lambda: ai_service.qa(req.text, req.question),
        "custom": lambda: ai_service.custom(req.text, req.instruction),
    }
    handler = actions.get(req.action)
    if not handler:
        raise HTTPException(400, f"Unknown action: {req.action}")

    result = await handler()
    return {"action": req.action, "result": result}


@router.get("/actions")
async def list_actions():
    return [
        {"id": "summarize", "label": "Summarize", "icon": "📝", "description": "Concise summary with key points"},
        {"id": "simplify", "label": "Simplify", "icon": "💡", "description": "Plain English rewrite"},
        {"id": "translate", "label": "Translate", "icon": "🌍", "description": "Translate to any language", "hasLanguage": True},
        {"id": "extract_key_info", "label": "Key Info", "icon": "🔑", "description": "Extract dates, amounts, parties"},
        {"id": "action_items", "label": "To-Do List", "icon": "✅", "description": "Generate prioritized action items"},
        {"id": "sentiment", "label": "Tone Analysis", "icon": "🎭", "description": "Detect sentiment and urgency"},
        {"id": "draft_reply", "label": "Draft Reply", "icon": "✉️", "description": "Auto-draft a professional response"},
        {"id": "explain_jargon", "label": "Explain Jargon", "icon": "📖", "description": "Decode technical terms"},
        {"id": "detect_language", "label": "Detect Language", "icon": "🗣️", "description": "Identify the document language"},
        {"id": "qa", "label": "Ask a Question", "icon": "❓", "description": "Ask anything about the document", "hasQuestion": True},
        {"id": "custom", "label": "Custom Prompt", "icon": "⚙️", "description": "Run your own instruction", "hasInstruction": True},
    ]
