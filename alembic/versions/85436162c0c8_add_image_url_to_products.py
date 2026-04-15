"""add image_url to products

Revision ID: 85436162c0c8
Revises: bd07045f568d
Create Date: 2026-04-10 09:22:34.480009

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = '85436162c0c8'
down_revision: Union[str, Sequence[str], None] = 'bd07045f568d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    op.add_column('products', sa.Column('image_url', sa.String(), nullable=True))

def downgrade() -> None:
    op.drop_column('products', 'image_url')
