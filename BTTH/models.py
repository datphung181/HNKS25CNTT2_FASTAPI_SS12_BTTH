from sqlalchemy import Column, Integer, String
from database import Base

class Document(Base):
    __tablename__ = "documents"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200))
    subject = Column(String(100))
    document_type = Column(String(50))
    file_url = Column(String(255))