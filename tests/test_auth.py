import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db

# 1. CONFIGURACIÓN DE LA BASE DE DATOS DE PRUEBA (SQLite)
# Usamos un archivo local llamado test.db
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, 
    connect_args={"check_same_thread": False},
    poolclass=StaticPool # <-- NUEVO
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Creamos las tablas en esta nueva base de datos temporal
Base.metadata.create_all(bind=engine)

# 2. SOBRESCRIBIR LA DEPENDENCIA
# Le decimos a FastAPI: "Cuando alguien pida get_db, dale esta BD de prueba, no el PostgreSQL"
def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

# 3. CREAR EL CLIENTE SIMULADO
client = TestClient(app)

# ==========================================
# 🧪 INICIO DE LAS PRUEBAS UNITARIAS
# ==========================================

def test_registro_exitoso():
    # Simulamos que Next.js envía un POST
    response = client.post(
        "/auth/register",
        json={
            "email": "exitoso@prueba.com",
            "password": "clave_segura_123",
            "full_name": "Usuario Prueba",
            "birth_year": 1995,
            "is_b2b": False
        }
    )
    # Afirmamos que el código HTTP sea 201 (Creado)
    assert response.status_code == 201
    
    # Afirmamos que la respuesta contenga el email correcto
    data = response.json()
    assert data["email"] == "exitoso@prueba.com"
    
    # MUY IMPORTANTE: Afirmamos que la contraseña NO se haya filtrado en la respuesta
    assert "password" not in data
    assert "hashed_password" not in data

def test_registro_menor_de_edad_falla():
    response = client.post(
        "/auth/register",
        json={
            "email": "nino@prueba.com",
            "password": "123",
            "birth_year": 2015 # Tiene ~11 años
        }
    )
    # Afirmamos que la API rechace la petición con un error 400
    assert response.status_code == 400
    assert response.json()["detail"] == "Debes ser mayor de edad para registrarte en NexusCommerce"

def test_registro_email_duplicado_falla():
    # Ya registramos "exitoso@prueba.com" en la primera prueba, intentamos de nuevo
    response = client.post(
        "/auth/register",
        json={
            "email": "exitoso@prueba.com",
            "password": "otra_clave",
            "birth_year": 1990
        }
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "El email ya está registrado"

def test_login_exitoso():
    # El Login usa Form Data (OAuth2PasswordRequestForm), por eso usamos 'data' y no 'json'
    response = client.post(
        "/auth/login",
        data={
            "username": "exitoso@prueba.com", # username es el estándar de OAuth2 para el email
            "password": "clave_segura_123"
        }
    )
    assert response.status_code == 200
    
    # Afirmamos que nos devolvió un token JWT
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_login_credenciales_incorrectas():
    response = client.post(
        "/auth/login",
        data={
            "username": "exitoso@prueba.com",
            "password": "clave_equivocada"
        }
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Email o contraseña incorrectos"