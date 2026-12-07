from datetime import date, timedelta

from app import app
from models import db, Exercise, Workout, WorkoutExercise


def seed_database():
    with app.app_context():
        # Clear existing records in dependency order
        WorkoutExercise.query.delete()
        Workout.query.delete()
        Exercise.query.delete()
        db.session.commit()

        # Create exercises
        exercises = [
            Exercise(
                name="Push Ups",
                category="Strength",
                equipment_needed=False
            ),
            Exercise(
                name="Squats",
                category="Strength",
                equipment_needed=False
            ),
            Exercise(
                name="Running",
                category="Cardio",
                equipment_needed=False
            ),
            Exercise(
                name="Bench Press",
                category="Strength",
                equipment_needed=True
            ),
            Exercise(
                name="Cycling",
                category="Cardio",
                equipment_needed=True
            )
        ]

        db.session.add_all(exercises)
        db.session.commit()

        # Create workouts
        workouts = [
            Workout(
                date=date.today(),
                duration_minutes=45,
                notes="Upper body workout"
            ),
            Workout(
                date=date.today() - timedelta(days=1),
                duration_minutes=60,
                notes="Cardio and lower body"
            )
        ]

        db.session.add_all(workouts)
        db.session.commit()

        # Associate exercises with workouts
        workout_exercises = [
            WorkoutExercise(
                workout=workouts[0],
                exercise=exercises[0],
                reps=15,
                sets=3
            ),
            WorkoutExercise(
                workout=workouts[0],
                exercise=exercises[3],
                reps=10,
                sets=3
            ),
            WorkoutExercise(
                workout=workouts[1],
                exercise=exercises[1],
                reps=20,
                sets=3
            ),
            WorkoutExercise(
                workout=workouts[1],
                exercise=exercises[2],
                duration_seconds=1800
            ),
            WorkoutExercise(
                workout=workouts[1],
                exercise=exercises[4],
                duration_seconds=1200
            )
        ]

        db.session.add_all(workout_exercises)
        db.session.commit()

        print("Database seeded successfully!")
        print(f"Exercises: {Exercise.query.count()}")
        print(f"Workouts: {Workout.query.count()}")
        print(f"Workout exercises: {WorkoutExercise.query.count()}")


if __name__ == "__main__":
    seed_database()
