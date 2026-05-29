from fastapi import FastAPI, UploadFile, File
from services.pdf_parser import extract_text_from_docx
import os

app = FastAPI()

@app.get("/")
def home():
    return {"message": "RAG application is running!"}

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    os.makedirs("uploads", exist_ok=True)
    file_path= os.path.join("uploads", file.filename)
    
    with open(file_path, "wb") as buffer:
        content = await file.read()
        buffer.write(content)

    extracted_text = extract_text_from_docx(file_path)
    
    return {"filename": file.filename, 
            "message": "File uploaded successfully!",
            "characters": len(extracted_text),
            "preview": extracted_text[:200] 
            }

