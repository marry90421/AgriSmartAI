from fastapi import FastAPI, UploadFile, File
from fastapi import Form
from fastapi.responses import FileResponse

app = FastAPI(title="AgriSmartAI")

@app.get("/")
def home():
    return {"message": "AgriSmartAI is working!"}

@app.post("/ask")
def ask(question: str = Form(...)):
    q = question.lower()
    if "zrd" in q or "peela" in q or "peelay" in q or "yellow" in q or "nishan" in q or "daagh" in q or "spot" in q:
        return {"bimari": "Peela Pan / Zard Nishan (Nutrients ki kami)", "dawai": "Urea + Zinc spray karen", "pani": "Matti sookhne par halka pani den"}
    elif "sookh" in q or "sukh" in q:
        return {"bimari": "Pani ki kami", "dawai": "Koi dawai nahi", "pani": "Foran pani den"}
    else:
        return {"bimari": "Fasal theek lag rahi hai", "dawai": "Koi dawai zaroori nahi", "pani": "Matti sookhne par pani den"}
@app.post("/upload-photo")
def upload_photo(file: UploadFile = File(...)):
    return {"message": "Photo mil gayi!", "filename": file.filename, "bimari": "Patton par daagh - Fungus", "dawai": "Fungicide spray karen", "pani": "Aaj pani na den"}
@app.get("/app")
def frontend():
    return FileResponse("index.html")