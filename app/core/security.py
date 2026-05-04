from passlib.context import CryptContext
from datetime import datetime, timedelta

from fastapi import HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

import jwt
import bcrypt

SECRET_KEY = ""
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = HTTPBearer()

def gerar_hash_senha(senha: str) -> str:
    senha_bytes = senha.encode('utf-8')

    salt = bcrypt.gensalt()
    hash_senha = bcrypt.hashpw(senha_bytes, salt)

    return hash_senha.decode('utf-8')

def verificar_senha(senha_pura: str, senha_hash: str) -> bool:

    senha_bytes = senha_pura.encode('utf-8')
    hash_bytes = senha_hash.encode('utf-8')

    return bcrypt.checkpw(senha_bytes, hash_bytes)