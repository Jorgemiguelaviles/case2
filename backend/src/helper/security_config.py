from slowapi import Limiter
from slowapi.util import get_remote_address

# Centralizamos o limitador aqui
limiter = Limiter(key_func=get_remote_address)