from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os
import uuid
import subprocess

app = FastAPI()

# Enable CORS for FastAPI docs to work
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UNITY_TEMPLATE = "../"
BUILDS_DIR = "../builds"

os.makedirs(BUILDS_DIR, exist_ok=True)


@app.post("/generate-ar")
async def generate_ar(file: UploadFile = File(...)):

    build_id = str(uuid.uuid4())
    build_project = os.path.join(BUILDS_DIR, build_id)

    # copy Unity project
    shutil.copytree(UNITY_TEMPLATE, build_project, dirs_exist_ok=True)

    # replace model
    model_path = os.path.join(
        build_project,
        "Assets",
        "StreamingAssets",
        "user_model.glb"
    )

    os.makedirs(os.path.dirname(model_path), exist_ok=True)

    with open(model_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # run Unity build
    unity_path = r"C:\Program Files\Unity\Hub\Editor\6000.3.11f1\Editor\Unity.exe"

    command = [
    unity_path,
    "-batchmode",
    "-quit",
    "-projectPath", build_project,
    "-executeMethod", "BuildAPK.BuildAndroid"
    ]

    subprocess.run(command)

    return {"status": "Build started"}