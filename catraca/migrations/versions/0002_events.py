import sqlalchemy as sa
from alembic import op

revision = "0002_events"
down_revision = "0001_identity"


def upgrade():
    op.create_table(
        "events",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("owner_id", sa.Uuid(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("starts_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("location", sa.String(), nullable=False),
        sa.Column("capacity", sa.Integer(), nullable=False),
        sa.Column("price_cents", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(), nullable=False),
        sa.CheckConstraint("length(trim(name)) > 0 and length(trim(location)) > 0"),
        sa.CheckConstraint("capacity > 0 and price_cents > 0"),
        sa.CheckConstraint("status in ('draft','published','cancelled')"),
    )
    op.create_index("ix_events_owner_id", "events", ["owner_id"])
    op.create_index("ix_events_status", "events", ["status"])


def downgrade():
    op.drop_table("events")
