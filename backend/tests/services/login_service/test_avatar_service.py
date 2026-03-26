import os
import uuid
from fastapi import UploadFile

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_DIR = os.path.join(BASE_DIR, "../../", "assets", "imagem-perfil")
UPLOAD_DIR = os.path.normpath(UPLOAD_DIR)

PUBLIC_PATH = "/assets/imagem-perfil"
MAX_SIZE = 2 * 1024 * 1024


def salvar_avatar(file: UploadFile):
    content = file.file.read()
  

    if len(content) == 0:
        print("❌ arquivo vazio")
        return None

    os.makedirs(UPLOAD_DIR, exist_ok=True)

    ext = os.path.splitext(file.filename)[1] or ".png"
    filename = f"{uuid.uuid4().hex}{ext}"

    file_path = os.path.join(UPLOAD_DIR, filename)


    with open(file_path, "wb") as f:
        f.write(content)

    file.file.seek(0)

    return f"{PUBLIC_PATH}/{filename}"