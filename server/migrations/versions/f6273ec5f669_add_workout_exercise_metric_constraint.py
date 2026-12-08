"""Add workout exercise metric constraint

Revision ID: f6273ec5f669
Revises: 32eb537bd4bd
Create Date: 2026-12-08 23:59:49.564206

"""
from alembic import op


# revision identifiers, used by Alembic.
revision = 'f6273ec5f669'
down_revision = '32eb537bd4bd'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('workout_exercises') as batch_op:
        batch_op.create_check_constraint(
            'check_workout_exercise_metric',
            'reps IS NOT NULL OR sets IS NOT NULL OR duration_seconds IS NOT NULL'
        )


def downgrade():
    with op.batch_alter_table('workout_exercises') as batch_op:
        batch_op.drop_constraint(
            'check_workout_exercise_metric',
            type_='check'
        )
