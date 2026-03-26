from fastapi import HTTPException, UploadFile
import imghdr


def validar_avatar(file: UploadFile | None):
    ALLOWED_TYPES = {"image/png", "image/jpeg", "image/jpg"}
    MAX_SIZE = 2 * 1024 * 1024  # 2MB

    if not file:
        return None

    # 🔹 Validação de tipo (header)
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=400,
            detail="Apenas imagens PNG ou JPEG são permitidas."
        )

    # 🔹 Leitura do conteúdo
    content = file.file.read()

    # 🔹 Validação de tamanho
    if len(content) > MAX_SIZE:
        raise HTTPException(
            status_code=400,
            detail="Imagem deve ter no máximo 2MB."
        )

    # 🔹 Validação REAL do arquivo (segurança extra)
    tipo_real = imghdr.what(None, h=content)
    if tipo_real not in {"png", "jpeg"}:
        raise HTTPException(
            status_code=400,
            detail="Arquivo inválido ou corrompido."
        )

    # 🔹 Reset do ponteiro (ESSENCIAL)
    file.file.seek(0)

    return file