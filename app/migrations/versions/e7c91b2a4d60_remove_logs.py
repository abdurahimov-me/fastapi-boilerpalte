"""Remove the log table after retiring the log service.

Revision ID: e7c91b2a4d60
Revises: cf214ee0de73
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = "e7c91b2a4d60"
down_revision: Union[str, None] = "cf214ee0de73"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.drop_table("logs")


def downgrade() -> None:
    op.create_table(
        "logs",
        sa.Column("model", sa.SmallInteger(), nullable=False),
        sa.Column("action", sa.SmallInteger(), nullable=False),
        sa.Column("instance_id", sa.String(length=255), nullable=False),
        sa.Column("executor_id", sa.String(length=255), nullable=False),
        sa.Column("before", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column("after", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column("executor_data", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column("comment", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column(
            "id",
            sa.BigInteger(),
            sa.Identity(always=False, start=1, increment=1, minvalue=1, maxvalue=9223372036854775807, cycle=False, cache=1),
            autoincrement=True,
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    for column in ("action", "created_at", "executor_id", "id", "instance_id", "model"):
        op.create_index(op.f(f"ix_logs_{column}"), "logs", [column], unique=False)
