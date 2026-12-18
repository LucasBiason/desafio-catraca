import sqlalchemy as sa
from alembic import op

revision = "0003_sales"
down_revision = "0002_events"


def upgrade():
    op.create_table(
        "tickets",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column("event_id", sa.Uuid(), sa.ForeignKey("events.id"), nullable=False),
        sa.Column("participant_id", sa.Uuid(), sa.ForeignKey("users.id")),
        sa.Column("buyer_email", sa.String()),
        sa.Column("channel", sa.String(), nullable=False),
        sa.Column("code", sa.String(), nullable=False),
        sa.Column("price_cents", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("transitioned_at", sa.DateTime(timezone=True)),
        sa.Column("checked_in_at", sa.DateTime(timezone=True)),
        sa.UniqueConstraint("code", name="uq_ticket_code"),
        sa.CheckConstraint("price_cents > 0"),
        sa.CheckConstraint(
            "status in ('pending','confirmed','declined','cancelled','refunded')"
        ),
        sa.CheckConstraint(
            "(channel='personal' and participant_id is not null "
            "and buyer_email is null) "
            "or (channel='partner' and participant_id is null "
            "and buyer_email is not null)"
        ),
    )
    op.create_index("ix_ticket_occupancy", "tickets", ["event_id", "status"])
    op.create_index("ix_tickets_participant_id", "tickets", ["participant_id"])
    op.create_table(
        "payment_jobs",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column(
            "ticket_id",
            sa.Uuid(),
            sa.ForeignKey("tickets.id"),
            nullable=False,
            unique=True,
        ),
        sa.Column("profile", sa.String(), nullable=False),
        sa.Column("due_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("state", sa.String(), nullable=False),
        sa.Column("outcome", sa.String()),
        sa.CheckConstraint(
            "profile in ('fast_accept','fast_decline','slow_accept','slow_decline')"
        ),
        sa.CheckConstraint("state in ('waiting','applied','cancelled')"),
    )
    op.create_index("ix_payment_due", "payment_jobs", ["state", "due_at", "id"])


def downgrade():
    op.drop_table("payment_jobs")
    op.drop_table("tickets")
