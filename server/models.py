from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


# Exercise Model
class Exercise(db.Model):
    __tablename__ = 'exercises'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    category = db.Column(db.String, nullable=False)
    equipment_needed = db.Column(db.Boolean, nullable=False)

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
