from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from typing import List
from database import get_db, engine, Base
from schemas import DocumentCreate, DocumentResponse, DeleteDocumentResponse
from Services import get_documents_service, create_document_service, delete_document_service
 
Base.metadata.create_all(bind=engine)
app = FastAPI()
 
@app.get("/documents", response_model=List[DocumentResponse])
def get_documents(db: Session = Depends(get_db)):
    return get_documents_service(db)
 
@app.post("/documents", response_model=DocumentResponse)
def create_document(document: DocumentCreate, db: Session = Depends(get_db)):
    return create_document_service(db, document)
 
@app.delete("/documents/{document_id}", response_model=DeleteDocumentResponse)
def delete_document(document_id: int, db: Session = Depends(get_db)):
    document_data = delete_document_service(db, document_id)
    return {"message": "Xóa tài liệu thành công", "data": document_data}