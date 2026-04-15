import sys
import os
from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool

from alembic import context

# 1. Le decimos a Python dónde encontrar tu carpeta 'app'
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

# 2. Importamos tus configuraciones y tus modelos
from app.config import settings
from app.database import Base
from app.models.user import User  # IMPORTANTE: Aquí importaremos todos los modelos futuros
from app.models.product import Product 
from app.models.category import Category # <-- NUEVO
from app.models.brand import Brand
from app.models.order import Order       
from app.models.order_item import OrderItem

# Configuración estándar de Alembic
config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# 3. Le inyectamos la URL de tu base de datos sacada de tu archivo .env
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)

# 4. Le decimos a Alembic que vigile nuestros modelos
target_metadata = Base.metadata

def run_migrations_offline() -> None:
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online() -> None:
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )
        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()