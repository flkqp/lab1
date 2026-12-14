"""Link posts to their authors.

Revision ID: fd402ef6c213
Revises: 863fcf7d230f
"""

import sqlalchemy as sa
from alembic import op

from settings import app_settings


revision = 'fd402ef6c213'
down_revision = '863fcf7d230f'
branch_labels = None
depends_on = None

POSTS = app_settings.POSTS_SQL_SCHEMA
USERS = app_settings.USERS_SQL_SCHEMA


def upgrade() -> None:
    op.add_column('post', sa.Column('user_id', sa.Integer(), nullable=True, comment='Автор'), schema=POSTS)
    op.create_foreign_key(
        'fk_post_user_id', 'post', 'user', ['user_id'], ['id'],
        source_schema=POSTS, referent_schema=USERS, ondelete='SET NULL',
    )
    op.create_index('ix_post_author_created_id', 'post', ['user_id', 'created_at', 'id'], schema=POSTS)


def downgrade() -> None:
    op.drop_index('ix_post_author_created_id', table_name='post', schema=POSTS)
    op.drop_constraint('fk_post_user_id', 'post', type_='foreignkey', schema=POSTS)
    op.drop_column('post', 'user_id', schema=POSTS)
