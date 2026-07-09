from sqlalchemy.orm import Session
from fastapi import HTTPException
from models import Document
from schemas import DocumentCreate

def get_documents_service(db: Session):
    return db.query(Document).all()

def create_document_service(db: Session, document: DocumentCreate):
    new_document = Document(title=document.title, subject=document.subject, document_type=document.document_type, file_url=document.file_url)
    db.add(new_document)
    db.commit()
    db.refresh(new_document)
    return new_document

def delete_document_service(db: Session, document_id: int):
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail="Tài liệu không tồn tại trong hệ thống")
    document_data = {"id": document.id, "title": document.title, "subject": document.subject, "document_type": document.document_type, "file_url": document.file_url}
    db.delete(document)
    db.commit()
    return document_data