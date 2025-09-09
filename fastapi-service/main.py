from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI()

'''
POST /documents/upload     # Upload and process documents
GET /documents/           # List processed documents
POST /query              # RAG queries
GET /health             # System status

'''
class DocumentUploadRequest(BaseModel):
    file_path: str
    file_type: str  # e.g., 'pdf', 'image', 'html', 'word'
class QueryRequest(BaseModel):
    question: str


@app.post("/documents/upload")
def upload_document(request: DocumentUploadRequest):
    # Logic to upload and process the document
    document = request.file_path


    return {"message": f"Document at {request.file_path} processed successfully."}

@app.get("/documents/")
def list_documents():
    # Logic to list processed documents
    documents = ["doc1.pdf", "doc2.jpg"]

    return {"documents": documents}

@app.post("/query")
def query_document(request: QueryRequest):
    # Logic to handle RAG queries
    question = request.question

    return {"answer": answer}

@app.get("/health")
def health_check():
    return {"status": "ok"}

