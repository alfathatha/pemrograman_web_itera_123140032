"""create matakuliah table

Revision ID: 20261112_create_matakuliah_table
Revises: 20261112_create_mahasiswa_table
Create Date: 2026-11-12
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = '20261112_create_matakuliah_table'
down_revision: Union[str, Sequence[str], None] = '20261112_create_mahasiswa_table'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'matakuliah',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('kode_mk', sa.Text(), nullable=False),
        sa.Column('nama_mk', sa.Text(), nullable=False),
        sa.Column('sks', sa.Integer(), nullable=False),
        sa.Column('semester', sa.Integer(), nullable=False),
        sa.UniqueConstraint('kode_mk', name='uq_matakuliah_kode_mk'),
    )


def downgrade() -> None:
    op.drop_table('matakuliah')
