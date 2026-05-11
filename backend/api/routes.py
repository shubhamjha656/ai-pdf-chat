from fastapi import APIRouter, UploadFile, File, HTTPException
import shutil
import os

from models.schemas import ChatRequest, ChatResponse, UploadResponse
from services.document import process_pdf
from agent.workflow import run_chat_agent

router = APIRouter()

UPLOAD_DIR = "uploaded_pdfs"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload", response_model=UploadResponse)
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")
    
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    try:
        # Process the PDF: extract text, chunk, embed, and store in vector DB
        num_chunks = process_pdf(file_path, file.filename)
        return UploadResponse(
            filename=file.filename,
            message="PDF successfully processed and embedded.",
            chunks=num_chunks
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/chat", response_model=ChatResponse)
async def chat_with_pdf(request: ChatRequest):
    try:
        # Run the agentic workflow
        result = run_chat_agent(request.message, request.history)
        
        # Result should contain the answer and sources
        return ChatResponse(
            answer=result.get("answer", "I could not generate an answer."),
            sources=result.get("sources", [])
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
