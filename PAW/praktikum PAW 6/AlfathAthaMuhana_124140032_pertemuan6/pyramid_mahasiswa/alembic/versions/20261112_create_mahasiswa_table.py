"""create mahasiswa table

Revision ID: 20261112_create_mahasiswa_table
Revises:
Create Date: 2026-11-12
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = '20261112_create_mahasiswa_table'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'mahasiswa',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('nim', sa.Text(), nullable=False),
        sa.Column('nama', sa.Text(), nullable=False),
        sa.Column('jurusan', sa.Text(), nullable=False),
        sa.UniqueConstraint('nim', name='uq_mahasiswa_nim'),
    )


def downgrade() -> None:
    op.drop_table('mahasiswa')
