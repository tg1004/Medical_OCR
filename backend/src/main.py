import uvicorn
import os
import uuid
from fastapi import FastAPI,Form,UploadFile,File
from  backend.src.extractor import extract
from backend.src.util import preprocess_image
UPLOAD_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "uploads")

os.makedirs(UPLOAD_DIR, exist_ok=True)  # create folder if it doesn't exist
app=FastAPI()

@app.post("/extract_from_doc")
def extract_from_doc(file_format: str = Form(...), file: UploadFile = File(...)):
    content = file.file.read()
    file_path = os.path.join(UPLOAD_DIR, str(uuid.uuid4())+".pdf")
    with open(file_path, "wb") as f:
        f.write(content)
    try:
        data = extract(file_path, file_format)
    except Exception as e:
        data={
            "error": str(e),
        }
    if os.path.exists(file_path):
        os.remove(file_path)
    return data


if __name__== "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000,reload=True)