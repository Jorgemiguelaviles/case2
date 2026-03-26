# utils/error_handler.py

from fastapi import HTTPException

def raise_error(status_code: int, message: str, detail: str = None):
    raise HTTPException(
        status_code=status_code,
        detail={
            "status": "error",
            "message": message,
            "detail": detail,
            "code": status_code
        }
    )