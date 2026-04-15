# 🛒 NexusCommerce API

**NexusCommerce** es una API REST de e-commerce construida con **FastAPI**, **SQLAlchemy** y **PostgreSQL**. Implementa autenticación JWT, control de acceso por roles (admin/user), gestión de productos con imágenes, sistema de órdenes y procesamiento de pagos con **Stripe**.

---

## ✨ Características principales

- 🔐 **Autenticación y autorización** con JWT (JSON Web Tokens)
- 👥 **Roles de usuario**: `admin` y `user` con protección de rutas
- 📦 **CRUD de productos** con soporte para imágenes (upload de archivos)
- 🏷️ **Categorías y marcas** para organizar el catálogo
- 🛍️ **Sistema de órdenes** con ítems y estados (`pending`, `paid`, `shipped`, `cancelled`)
- 💳 **Integración con Stripe** para procesamiento de pagos
- 🗃️ **Migraciones de base de datos** con Alembic
- 🧪 **Tests automatizados** con Pytest
- 🐳 **Docker Compose** para levantar PostgreSQL fácilmente

---

## 🛠️ Tech Stack

| Tecnología | Uso |
|---|---|
| [FastAPI](https://fastapi.tiangolo.com/) | Framework web (API REST) |
| [SQLAlchemy](https://www.sqlalchemy.org/) | ORM para base de datos |
| [Alembic](https://alembic.sqlalchemy.org/) | Migraciones de base de datos |
| [PostgreSQL](https://www.postgresql.org/) | Base de datos relacional |
| [Pydantic V2](https://docs.pydantic.dev/) | Validación de datos y schemas |
| [Stripe](https://stripe.com/) | Procesamiento de pagos |
| [Pytest](https://docs.pytest.org/) | Testing |
| [Docker](https://www.docker.com/) | Contenedor para PostgreSQL |
| [Bcrypt](https://pypi.org/project/bcrypt/) | Hash de contraseñas |
| [Python-Jose](https://pypi.org/project/python-jose/) | Generación y validación de JWT |

---

## 📁 Estructura del proyecto

```
nexuscommerce/
├── app/                          # 📂 Código principal de la aplicación
│   ├── __init__.py
│   ├── main.py                   # Punto de entrada de FastAPI (routers, middlewares)
│   ├── config.py                 # Configuración con Pydantic Settings (lee .env)
│   ├── database.py               # Conexión a PostgreSQL con SQLAlchemy
│   ├── security.py               # Hash de contraseñas y generación de JWT
│   ├── dependencies.py           # Dependencias compartidas (get_current_user, get_current_admin_user)
│   │
│   ├── models/                   # 📂 Modelos de SQLAlchemy (tablas de la BD)
│   │   ├── user.py               #    → Tabla users (email, role, is_b2b, etc.)
│   │   ├── product.py            #    → Tabla products (name, sku, price, stock, image_url)
│   │   ├── category.py           #    → Tabla categories
│   │   ├── brand.py              #    → Tabla brands
│   │   ├── order.py              #    → Tabla orders (user_id, total, status)
│   │   └── order_item.py         #    → Tabla order_items (product_id, quantity, price)
│   │
│   ├── schemas/                  # 📂 Schemas de Pydantic (validación de request/response)
│   │   ├── user.py               #    → UserCreate, UserOut, Token
│   │   ├── product.py            #    → ProductCreate, ProductOut, ProductUpdate
│   │   ├── category.py           #    → CategoryCreate, CategoryOut
│   │   ├── brand.py              #    → BrandCreate, BrandOut
│   │   └── order.py              #    → OrderCreate, OrderOut, OrderStatusUpdate
│   │
│   ├── repositories/             # 📂 Capa de acceso a datos (queries a la BD)
│   │   ├── auth_repo.py          #    → Buscar usuario por email
│   │   ├── product_repo.py       #    → CRUD de productos + búsqueda + filtros
│   │   ├── category_repo.py      #    → CRUD de categorías
│   │   ├── brand_repo.py         #    → CRUD de marcas
│   │   └── order_repo.py         #    → CRUD de órdenes
│   │
│   ├── services/                 # 📂 Lógica de negocio
│   │   ├── auth_service.py       #    → Registro, login, validación de credenciales
│   │   ├── product_service.py    #    → Crear/actualizar/eliminar productos + upload de imágenes
│   │   ├── category_service.py   #    → Lógica de categorías
│   │   ├── brand_service.py      #    → Lógica de marcas
│   │   ├── order_service.py      #    → Crear órdenes, calcular totales, actualizar stock
│   │   └── payment_service.py    #    → Integración con Stripe Checkout
│   │
│   └── routers/                  # 📂 Endpoints de la API (rutas HTTP)
│       ├── auth.py               #    → POST /auth/register, POST /auth/login
│       ├── users.py              #    → GET /users/me, GET /users/admin-panel
│       ├── products.py           #    → GET/POST/PUT/DELETE /products
│       ├── categories.py         #    → GET/POST /categories
│       ├── brands.py             #    → GET/POST /brands
│       ├── orders.py             #    → POST /orders, GET /orders/me, PATCH /orders/{id}/status
│       └── payments.py           #    → POST /payments/checkout/{order_id}
│
├── alembic/                      # 📂 Migraciones de base de datos (Alembic)
│   ├── env.py                    # Configuración de Alembic (importa modelos y settings)
│   ├── script.py.mako            # Template para nuevas migraciones
│   └── versions/                 # 📂 Archivos de migración (historial de cambios en la BD)
│       ├── c7c7a1d229d7_crear_tabla_usuarios_con_rol.py
│       ├── bd07045f568d_crear_tabla_de_productos.py
│       ├── 31033658e722_add_name_and_phone_to_user.py
│       ├── 41de6494ca20_add_categories_and_brands_to_products.py
│       ├── 85436162c0c8_add_image_url_to_products.py
│       ├── 492aab5006a7_add_orders_and_order_items_tables.py
│       └── ba59f4a33ad3_add_birth_year_to_user.py
│
├── tests/                        # 📂 Tests automatizados con Pytest
│   ├── test_auth.py              #    → Tests de registro y login
│   ├── test_products.py          #    → Tests de CRUD de productos
│   ├── test_orders.py            #    → Tests de órdenes
│   └── test_payments.py          #    → Tests de pagos con Stripe
│
├── static/                       # 📂 Archivos estáticos (imágenes de productos)
│   └── images/
│
├── .env                          # 🔒 Variables de entorno (NO se sube a Git)
├── .gitignore                    # Archivos ignorados por Git
├── alembic.ini                   # Configuración de Alembic
├── docker-compose.yml            # Docker Compose para PostgreSQL
├── pytest.ini                    # Configuración de Pytest
├── requirements.txt              # Dependencias de Python
└── README.md                     # Este archivo
```

### 🏗️ Arquitectura por capas

El proyecto sigue una arquitectura en capas para separar responsabilidades:

```
Request → Router → Service → Repository → Database
                      ↓
                   Schema (validación)
```

| Capa | Responsabilidad |
|---|---|
| **Routers** | Reciben las peticiones HTTP y las dirigen al servicio correspondiente |
| **Services** | Contienen la lógica de negocio (validaciones, cálculos, reglas) |
| **Repositories** | Acceden a la base de datos (queries con SQLAlchemy) |
| **Models** | Definen las tablas de la base de datos (SQLAlchemy ORM) |
| **Schemas** | Validan los datos de entrada/salida (Pydantic) |

---

## 🚀 Instalación y configuración

### Prerrequisitos

- Python 3.9+
- Docker y Docker Compose (para PostgreSQL)

### 1. Clonar el repositorio

```bash
git clone https://github.com/sebasfonsecacode/nexuscommerce.git
cd nexuscommerce
```

### 2. Crear y activar el entorno virtual

```bash
python3 -m venv venv
source venv/bin/activate    # macOS / Linux
# venv\Scripts\activate     # Windows
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

Crea un archivo `.env` en la raíz del proyecto con las siguientes variables:

```env
DATABASE_URL=postgresql://root:root@localhost:5432/nexus_db
SECRET_KEY=tu_super_clave_secreta_aqui
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=120
STRIPE_SECRET_KEY=sk_test_tu_clave_de_stripe
```

### 5. Levantar la base de datos con Docker

```bash
docker-compose up -d
```

Esto levanta un contenedor de PostgreSQL 15 con:
- **Usuario**: `root`
- **Contraseña**: `root`
- **Base de datos**: `nexus_db`
- **Puerto**: `5432`

### 6. Aplicar las migraciones

```bash
alembic upgrade head
```

### 7. Iniciar el servidor

```bash
uvicorn app.main:app --reload
```

La API estará disponible en: **http://127.0.0.1:8000**

📄 Documentación interactiva (Swagger): **http://127.0.0.1:8000/docs**

---

## 📡 Endpoints de la API

### 🔐 Autenticación (`/auth`)

| Método | Ruta | Descripción | Acceso |
|---|---|---|---|
| `POST` | `/auth/register` | Registrar nuevo usuario | 🌐 Público |
| `POST` | `/auth/login` | Iniciar sesión (retorna JWT) | 🌐 Público |

### 👤 Usuarios (`/users`)

| Método | Ruta | Descripción | Acceso |
|---|---|---|---|
| `GET` | `/users/me` | Ver mi perfil | 🔒 Autenticado |
| `GET` | `/users/admin-panel` | Panel de administrador | 🔴 Admin |

### 📦 Productos (`/products`)

| Método | Ruta | Descripción | Acceso |
|---|---|---|---|
| `GET` | `/products/` | Listar productos (con búsqueda y filtros) | 🌐 Público |
| `POST` | `/products/` | Crear producto (con imagen) | 🔴 Admin |
| `PUT` | `/products/{id}` | Actualizar producto | 🔴 Admin |
| `DELETE` | `/products/{id}` | Eliminar producto | 🔴 Admin |

### 🏷️ Categorías (`/categories`)

| Método | Ruta | Descripción | Acceso |
|---|---|---|---|
| `GET` | `/categories/` | Listar categorías | 🌐 Público |
| `POST` | `/categories/` | Crear categoría | 🔴 Admin |

### 🏭 Marcas (`/brands`)

| Método | Ruta | Descripción | Acceso |
|---|---|---|---|
| `GET` | `/brands/` | Listar marcas | 🌐 Público |
| `POST` | `/brands/` | Crear marca | 🔴 Admin |

### 🛍️ Órdenes (`/orders`)

| Método | Ruta | Descripción | Acceso |
|---|---|---|---|
| `POST` | `/orders/` | Crear nueva orden | 🔒 Autenticado |
| `GET` | `/orders/me` | Ver mis órdenes | 🔒 Autenticado |
| `PATCH` | `/orders/{id}/status` | Cambiar estado de la orden | 🔴 Admin |

### 💳 Pagos (`/payments`)

| Método | Ruta | Descripción | Acceso |
|---|---|---|---|
| `POST` | `/payments/checkout/{order_id}` | Crear sesión de pago en Stripe | 🔒 Autenticado |

**Leyenda**: 🌐 Público · 🔒 Requiere token JWT · 🔴 Requiere rol `admin`

### Ejemplo de uso del token

```http
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

---

## 🗃️ Alembic — Migraciones de base de datos

### ¿Qué es Alembic?

**Alembic** es una herramienta de migración de bases de datos para SQLAlchemy. En lugar de modificar la base de datos manualmente con SQL, Alembic permite **versionar los cambios** de tu esquema de base de datos a través de scripts de migración en Python.

Piensa en Alembic como **"Git para tu base de datos"**: cada cambio queda registrado y puedes avanzar, retroceder o ver el historial.

### ¿Cómo funciona en este proyecto?

1. **`alembic.ini`**: Archivo de configuración principal. Apunta al directorio de scripts.
2. **`alembic/env.py`**: Configura la conexión a la BD importando `settings.DATABASE_URL` desde el `.env`. También importa todos los modelos para que Alembic pueda detectar cambios automáticamente.
3. **`alembic/versions/`**: Contiene los scripts de migración generados. Cada archivo representa un cambio en la base de datos.

### Comandos más usados

```bash
# Ver la migración actual de tu base de datos
alembic current

# Crear una nueva migración automáticamente (detecta cambios en tus modelos)
alembic revision --autogenerate -m "descripción del cambio"

# Aplicar TODAS las migraciones pendientes
alembic upgrade head

# Aplicar solo la siguiente migración
alembic upgrade +1

# Revertir la última migración
alembic downgrade -1

# Revertir TODAS las migraciones (volver al inicio)
alembic downgrade base

# Ver el historial de migraciones
alembic history
```

### Flujo típico de trabajo

1. Modificas un modelo en `app/models/` (ej: agregas un campo nuevo)
2. Generas la migración: `alembic revision --autogenerate -m "add campo nuevo"`
3. Revisas el archivo generado en `alembic/versions/`
4. Aplicas la migración: `alembic upgrade head`

---

## 🧪 Tests

Ejecutar todos los tests:

```bash
pytest
```

Ejecutar con detalle:

```bash
pytest -v
```

Ejecutar solo un archivo de test:

```bash
pytest tests/test_auth.py
pytest tests/test_products.py
pytest tests/test_orders.py
pytest tests/test_payments.py
```

---

## 🐳 Docker

El proyecto incluye un `docker-compose.yml` para levantar PostgreSQL:

```bash
# Levantar PostgreSQL en segundo plano
docker-compose up -d

# Ver logs del contenedor
docker-compose logs -f

# Detener el contenedor
docker-compose down

# Detener y eliminar los datos persistidos
docker-compose down -v
```

---

## 📝 Variables de entorno

| Variable | Descripción | Ejemplo |
|---|---|---|
| `DATABASE_URL` | URL de conexión a PostgreSQL | `postgresql://root:root@localhost:5432/nexus_db` |
| `SECRET_KEY` | Clave secreta para firmar los tokens JWT | `mi_clave_super_secreta` |
| `ALGORITHM` | Algoritmo de encriptación para JWT | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Tiempo de expiración del token (minutos) | `120` |
| `STRIPE_SECRET_KEY` | Clave secreta de Stripe (modo test) | `sk_test_...` |

---

## 📄 Licencia

Este proyecto es de uso educativo y personal.