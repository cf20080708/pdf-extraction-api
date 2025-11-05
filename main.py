from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional
import PyPDF2
import io
from datetime import datetime

app = FastAPI(title="PDF Text Extraction API")

class PDFResponse(BaseModel):
    filename: str
    num_pages: int
    text_content: str
    metadata: dict
    extracted_at: str

@app.post("/extract-pdf/", response_model=PDFResponse)
async def extract_pdf_text(file: UploadFile = File(...)):
    """
    Extract text content and metadata from an uploaded PDF file.
    
    Args:
        file: PDF file uploaded via multipart/form-data
        
    Returns:
        JSON with PDF metadata and extracted text content
    """
    # Validate file type
    if not file.filename.endswith('.pdf'):
        raise HTTPException(
            status_code=400, 
            detail="Only PDF files are supported"
        )
    
    try:
        # Read the uploaded file
        contents = await file.read()
        pdf_file = io.BytesIO(contents)
        
        # Create PDF reader object
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        
        # Extract metadata
        metadata = {}
        if pdf_reader.metadata:
            metadata = {
                "author": pdf_reader.metadata.get('/Author', 'N/A'),
                "creator": pdf_reader.metadata.get('/Creator', 'N/A'),
                "producer": pdf_reader.metadata.get('/Producer', 'N/A'),
                "subject": pdf_reader.metadata.get('/Subject', 'N/A'),
                "title": pdf_reader.metadata.get('/Title', 'N/A'),
                "creation_date": pdf_reader.metadata.get('/CreationDate', 'N/A'),
            }
        
        # Extract text from all pages
        text_content = []
        num_pages = len(pdf_reader.pages)
        
        for page_num in range(num_pages):
            page = pdf_reader.pages[page_num]
            text = page.extract_text()
            text_content.append(f"--- Page {page_num + 1} ---\n{text}")
        
        # Combine all text
        full_text = "\n\n".join(text_content)
        
        # Prepare response
        response = PDFResponse(
            filename=file.filename,
            num_pages=num_pages,
            text_content=full_text,
            metadata=metadata,
            extracted_at=datetime.now().isoformat()
        )
        
        return response
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing PDF: {str(e)}"
        )
    finally:
        await file.close()

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"status": "active", "service": "PDF Text Extraction API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)