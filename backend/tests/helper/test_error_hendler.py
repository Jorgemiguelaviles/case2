import pytest
from fastapi import HTTPException
from helper.test_error_hendler import raise_error

def test_raise_error_estrutura_completa():
    """Deve disparar HTTPException com todos os campos preenchidos."""
    status = 404
    msg = "Não encontrado"
    det = "O recurso solicitado não existe no banco."

    with pytest.raises(HTTPException) as exc_info:
        raise_error(status, msg, det)

    # Valida o status code
    assert exc_info.value.status_code == status
    
    # Valida o corpo do erro (detail)
    detail = exc_info.value.detail
    assert detail["status"] == "error"
    assert detail["message"] == msg
    assert detail["detail"] == det
    assert detail["code"] == status

def test_raise_error_sem_detalhe():
    """Deve funcionar corretamente mesmo quando o detalhe é omitido (None)."""
    status = 401
    msg = "Não autorizado"

    with pytest.raises(HTTPException) as exc_info:
        raise_error(status, msg)

    assert exc_info.value.status_code == status
    assert exc_info.value.detail["detail"] is None
    assert exc_info.value.detail["message"] == msg

def test_raise_error_status_500():
    """Deve garantir que erros de servidor mantenham o padrão de resposta."""
    with pytest.raises(HTTPException) as exc_info:
        raise_error(500, "Erro Interno")

    assert exc_info.value.status_code == 500
    assert exc_info.value.detail["status"] == "error"