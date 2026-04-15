import pytest
from unittest.mock import patch
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db
from app.security import get_password_hash
from app.models.user import User

# ==========================================
# 1. CONFIGURACIÓN DE LA BD EN MEMORIA
# ==========================================
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, 
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

client = TestClient(app)

# Fixture para evitar contaminación entre archivos de test
@pytest.fixture(autouse=True)
def aislar_base_de_datos():
    app.dependency_overrides[get_db] = override_get_db

def get_auth_token(email: str, role: str):
    db = TestingSessionLocal()
    user = db.query(User).filter(User.email == email).first()
    if not user:
        user = User(email=email, hashed_password=get_password_hash("clave_test"), role=role, birth_year=1990, is_active=True)
        db.add(user)
        db.commit()
    db.close()
    
    response = client.post("/auth/login", data={"username": email, "password": "clave_test"})
    return response.json()["access_token"]

# ==========================================
# 2. 🧪 PRUEBAS UNITARIAS DE PAGOS (CON MOCKS)
# ==========================================

# Usamos @patch para interceptar la llamada a Stripe
@patch("stripe.checkout.Session.create")
def test_usuario_puede_generar_link_de_pago(mock_stripe_create):
    # 1. Configuramos el "Mock" para que finja ser Stripe y devuelva una URL falsa
    mock_stripe_create.return_value.url = "https://checkout.stripe.com/falsa-url-de-prueba"

    # 2. Preparamos los datos (Admin crea producto, Usuario crea orden)
    token_admin = get_auth_token("admin@test.com", "admin")
    token_user = get_auth_token("cliente@test.com", "user")

    prod_res = client.post(
        "/products/", 
        data={"name": "Monitor 4K", "sku": "MON-4K", "price": 400.0, "stock": 5}, 
        headers={"Authorization": f"Bearer {token_admin}"}
    )
    product_id = prod_res.json()["id"]

    order_res = client.post(
        "/orders/",
        json={"items": [{"product_id": product_id, "quantity": 1}]},
        headers={"Authorization": f"Bearer {token_user}"}
    )
    order_id = order_res.json()["id"]

    # 3. ¡Ejecutamos el endpoint de pagos!
    response = client.post(
        f"/payments/checkout/{order_id}",
        headers={"Authorization": f"Bearer {token_user}"}
    )

    # 4. Validaciones
    assert response.status_code == 200
    assert response.json()["checkout_url"] == "https://checkout.stripe.com/falsa-url-de-prueba"
    
    # Aseguramos que nuestro código sí intentó llamar a Stripe
    mock_stripe_create.assert_called_once()

def test_error_al_pagar_orden_inexistente():
    token_user = get_auth_token("cliente@test.com", "user")
    
    # Intentamos pagar la orden 999 que no existe
    response = client.post(
        "/payments/checkout/9999",
        headers={"Authorization": f"Bearer {token_user}"}
    )

    assert response.status_code == 404
    assert "no encontrada" in response.json()["detail"].lower()

def test_error_al_pagar_orden_que_no_esta_pendiente():
    token_admin = get_auth_token("admin@test.com", "admin")
    token_user = get_auth_token("cliente@test.com", "user")

    # 1. Creamos producto y orden
    prod_res = client.post(
        "/products/", 
        data={"name": "Cable HDMI", "sku": "CAB-01", "price": 10.0, "stock": 50}, 
        headers={"Authorization": f"Bearer {token_admin}"}
    )
    order_res = client.post(
        "/orders/",
        json={"items": [{"product_id": prod_res.json()["id"], "quantity": 1}]},
        headers={"Authorization": f"Bearer {token_user}"}
    )
    order_id = order_res.json()["id"]

    # 2. El Admin cambia la orden a "cancelada"
    client.patch(
        f"/orders/{order_id}/status",
        json={"status": "cancelled"},
        headers={"Authorization": f"Bearer {token_admin}"}
    )

    # 3. El usuario intenta pagar una orden cancelada
    response = client.post(
        f"/payments/checkout/{order_id}",
        headers={"Authorization": f"Bearer {token_user}"}
    )

    # 4. Validamos que el sistema lo proteja
    assert response.status_code == 400
    assert "solo se pueden pagar órdenes en estado 'pending'" in response.json()["detail"].lower()