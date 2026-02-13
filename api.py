from fastapi import FastAPI, File, UploadFile
import shutil
import os
import subprocess

app = FastAPI()

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
def home():
    return {"message": "Deepfake Detection API Running"}


@app.post("/detect-video")
async def detect_video(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # run your detection script
    command = f"python detect_from_video.py -i {file_path} -mi checkpoints/model.pth -o output"
    os.system(command)

    return {"status": "Processed", "file": file.filename}
