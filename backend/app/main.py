from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import os

app = FastAPI()

# Serve React build folder
frontend_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../frontend/build")
app.mount("/", StaticFiles(directory=frontend_path, html=True), name="frontend")

# Example API route
@app.post("/compress")
async def compress_pdf():
    return {"message": "PDF compression API working"}