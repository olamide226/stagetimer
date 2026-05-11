"""create_segments_table

Revision ID: 0ad00d768e04
Revises: cff1278468b2
Create Date: 2026-05-05 18:38:14.847238

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0ad00d768e04'
down_revision: Union[str, None] = 'cff1278468b2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'segments',
        sa.Column('id', sa.Integer(), autoincrement=True, nullable=False),
        sa.Column('room_id', sa.Integer(), nullable=False),
        sa.Column('title', sa.String(length=200), nullable=False),
        sa.Column('duration_seconds', sa.Integer(), nullable=True),
        sa.Column('lyrics', sa.Text(), nullable=True),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('position', sa.Integer(), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.ForeignKeyConstraint(['room_id'], ['rooms.id'], ondelete='CASCADE'),
    )
    op.create_index(op.f('ix_segments_id'), 'segments', ['id'], unique=False)
    op.create_index(op.f('ix_segments_room_id'), 'segments', ['room_id'], unique=False)
    op.create_index(op.f('ix_segments_room_id_position'), 'segments', ['room_id', 'position'], unique=False)


def downgrade() -> None:
    op.drop_index(op.f('ix_segments_room_id_position'), table_name='segments')
    op.drop_index(op.f('ix_segments_room_id'), table_name='segments')
    op.drop_index(op.f('ix_segments_id'), table_name='segments')
    op.drop_table('segments')
