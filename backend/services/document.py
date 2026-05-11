from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from services.vector_store import get_vector_store

def extract_text_from_pdf(file_path: str) -> str:
    text = ""
    reader = PdfReader(file_path)
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"
    return text

def process_pdf(file_path: str, filename: str) -> int:
    text = extract_text_from_pdf(file_path)
    
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    
    chunks = text_splitter.split_text(text)
    
    documents = [
        Document(page_content=chunk, metadata={"source": filename, "chunk_id": i})
        for i, chunk in enumerate(chunks)
    ]
    
    vector_store = get_vector_store()
    vector_store.add_documents(documents)
    
    return len(documents)
