import bcrypt
from jose import jwt
from datetime import datetime, timedelta, timezone
from app.config import settings

def get_password_hash(password: str) -> str:
    # 1. Convertimos el texto normal a bytes
    pwd_bytes = password.encode('utf-8')
    # 2. Generamos una "sal" (salt) aleatoria para mayor seguridad
    salt = bcrypt.gensalt()
    # 3. Encriptamos
    hashed_password = bcrypt.hashpw(pwd_bytes, salt)
    # 4. Lo devolvemos como texto normal (string) para que PostgreSQL lo pueda guardar
    return hashed_password.decode('utf-8')

def verify_password(plain_password: str, hashed_password: str) -> bool:
    # Convertimos ambas a bytes para compararlas de forma segura
    password_bytes = plain_password.encode('utf-8')
    hashed_password_bytes = hashed_password.encode('utf-8')
    
    # bcrypt compara los bytes y devuelve True si coinciden
    return bcrypt.checkpw(password_bytes, hashed_password_bytes)

def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt