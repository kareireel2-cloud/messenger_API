"""first

Revision ID: 4151cda1d537
Revises: 
Create Date: 2026-01-29 17:21:10.077747

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4151cda1d537'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

# идей нету какую показательную миграцию сделать, поэтому оставлю так...
def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
