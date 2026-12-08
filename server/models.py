from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates
from sqlalchemy import CheckConstraint, UniqueConstraint, event

db = SQLAlchemy()


# Exercise Model
class Exercise(db.Model):
    __tablename__ = 'exercises'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    category = db.Column(db.String, nullable=False)
    equipment_needed = db.Column(db.Boolean, nullable=False)

    # TABLE CONSTRAINTS
    __table_args__ = (
        CheckConstraint(
            "length(trim(name)) > 0",
            name="check_exercise_name"
        ),
        CheckConstraint(
            "length(trim(category)) > 0",
            name="check_exercise_category"
        ),
    )

    # MODEL VALIDATIONS
    @validates('name', 'category')
    def validate_text_fields(self, key, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{key} cannot be empty")

        return value.strip()

    # One exercise can appear in many workout exercises
    workout_exercises = db.relationship(
        'WorkoutExercise',
        back_populates='exercise',
        cascade='all, delete-orphan'
    )

    # Many-to-many relationship with Workout
    workouts = db.relationship(
        'Workout',
        secondary='workout_exercises',
        viewonly=True
    )


# Workout Model
class Workout(db.Model):
    __tablename__ = 'workouts'

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    duration_minutes = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.Text)

    # TABLE CONSTRAINT
    __table_args__ = (
        CheckConstraint(
            'duration_minutes > 0',
            name='check_workout_duration'
        ),
    )

    # MODEL VALIDATION
    @validates('duration_minutes')
    def validate_duration(self, key, value):
        if (
            not isinstance(value, int)
            or isinstance(value, bool)
            or value <= 0
        ):
            raise ValueError(
                "Workout duration must be a positive integer"
            )

        return value

    # One workout can contain many workout exercises
    workout_exercises = db.relationship(
        'WorkoutExercise',
        back_populates='workout',
        cascade='all, delete-orphan'
    )

    # Many-to-many relationship with Exercise
    exercises = db.relationship(
        'Exercise',
        secondary='workout_exercises',
        viewonly=True
    )


# WorkoutExercise Join Model
class WorkoutExercise(db.Model):
    __tablename__ = 'workout_exercises'

    id = db.Column(db.Integer, primary_key=True)

    workout_id = db.Column(
        db.Integer,
        db.ForeignKey('workouts.id'),
        nullable=False
    )

    exercise_id = db.Column(
        db.Integer,
        db.ForeignKey('exercises.id'),
        nullable=False
    )

    reps = db.Column(db.Integer)
    sets = db.Column(db.Integer)
    duration_seconds = db.Column(db.Integer)

    # TABLE CONSTRAINTS
    __table_args__ = (
        UniqueConstraint(
            'workout_id',
            'exercise_id',
            name='unique_workout_exercise'
        ),
        CheckConstraint(
            'reps IS NULL OR reps > 0',
            name='check_positive_reps'
        ),
        CheckConstraint(
            'sets IS NULL OR sets > 0',
            name='check_positive_sets'
        ),
        CheckConstraint(
            'duration_seconds IS NULL OR duration_seconds > 0',
            name='check_positive_duration_seconds'
        ),
        CheckConstraint(
            'reps IS NOT NULL OR sets IS NOT NULL OR duration_seconds IS NOT NULL',
            name='check_workout_exercise_metric'
        ),
    )

    # MODEL VALIDATIONS
    @validates('reps', 'sets', 'duration_seconds')
    def validate_positive_values(self, key, value):
        if value is not None:
            if (
                not isinstance(value, int)
                or isinstance(value, bool)
                or value <= 0
            ):
                raise ValueError(
                    f"{key} must be a positive integer"
                )

        return value

    # Each workout exercise belongs to one workout
    workout = db.relationship(
        'Workout',
        back_populates='workout_exercises'
    )

    # Each workout exercise belongs to one exercise
    exercise = db.relationship(
        'Exercise',
        back_populates='workout_exercises'
    )


# MODEL VALIDATION: At least one workout metric is required
def validate_workout_exercise_metrics(mapper, connection, target):
    if all(value is None for value in (
        target.reps,
        target.sets,
        target.duration_seconds
    )):
        raise ValueError(
            "Provide at least one of reps, sets, or duration_seconds."
        )


# Run validation before inserting or updating a workout exercise
event.listen(
    WorkoutExercise,
    'before_insert',
    validate_workout_exercise_metrics
)

event.listen(
    WorkoutExercise,
    'before_update',
    validate_workout_exercise_metrics
)
