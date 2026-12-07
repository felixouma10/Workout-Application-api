# Workout Application API

A RESTful API built with Flask and SQLAlchemy for managing exercises, workouts, and the exercises performed during each workout.

## Features

- Create, retrieve, and delete exercises.
- Create, retrieve, and delete workouts.
- Associate exercises with individual workouts.
- Track exercise repetitions, sets, and duration.
- Serialize API responses using Marshmallow.
- Validate incoming request data.
- Enforce database constraints and model validations.
- Manage database migrations using Flask-Migrate.
- Populate the database with sample data.

## Technologies

- Python 3.8.13
- Flask 2.2.2
- Flask-SQLAlchemy 3.0.3
- Flask-Migrate 3.1.0
- Marshmallow 3.20.1
- SQLite
- Pipenv

## Project Structure

```text
Workout-Application-api/
│
├── server/
│   ├── app.py
│   ├── models.py
│   ├── schemas.py
│   ├── seed.py
│   ├── instance/
│   │   └── app.db
│   └── migrations/
│       ├── versions/
│       ├── env.py
│       └── ...
│
├── Pipfile
├── Pipfile.lock
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/felixouma10/Workout-Application-api.git
cd Workout-Application-api
```

### 2. Install dependencies

```bash
pipenv install
```

### 3. Activate the virtual environment

```bash
pipenv shell
```

### 4. Navigate to the server directory

```bash
cd server
```

### 5. Configure Flask

```bash
export FLASK_APP=app.py
```

### 6. Create and update the database

The project uses Flask-Migrate to manage database schema changes.

If the migrations have already been committed, apply them using:

```bash
flask db upgrade
```

For future model changes, generate and apply migrations using:

```bash
flask db migrate -m "Describe database changes"
flask db upgrade
```

### 7. Seed the database

Run:

```bash
python3 seed.py
```

The seed script creates sample exercises, workouts, and workout-exercise associations.

**Note:** Running the seed script clears existing workout, exercise, and association records before inserting the sample data. Do not run it if you want to preserve existing records.

### 8. Start the application

```bash
python3 app.py
```

The API will be available at:

```text
http://127.0.0.1:5555
```

## Database Models

### Exercise

Stores information about available exercises.

| Field | Description |
|---|---|
| id | Primary key |
| name | Exercise name |
| category | Exercise category |
| equipment_needed | Whether equipment is required |

### Workout

Stores individual workout sessions.

| Field | Description |
|---|---|
| id | Primary key |
| date | Workout date |
| duration_minutes | Workout duration in minutes |
| notes | Additional workout information |

### WorkoutExercise

An association model connecting workouts and exercises.

| Field | Description |
|---|---|
| id | Primary key |
| workout_id | Foreign key referencing Workout |
| exercise_id | Foreign key referencing Exercise |
| reps | Number of repetitions |
| sets | Number of sets |
| duration_seconds | Exercise duration in seconds |

### Relationships

- A workout can contain multiple exercises.
- An exercise can appear in multiple workouts.
- WorkoutExercise connects workouts and exercises.
- The association model stores exercise-specific performance information, including repetitions, sets, and duration.

## API Endpoints

Base URL:

```text
http://127.0.0.1:5555
```

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome route |
| GET | `/exercises` | Retrieve all exercises |
| POST | `/exercises` | Create an exercise |
| GET | `/exercises/<exercise_id>` | Retrieve one exercise |
| DELETE | `/exercises/<exercise_id>` | Delete an exercise |
| GET | `/workouts` | Retrieve all workouts |
| POST | `/workouts` | Create a workout |
| GET | `/workouts/<workout_id>` | Retrieve one workout |
| DELETE | `/workouts/<workout_id>` | Delete a workout |
| POST | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Add an exercise to a workout |

## Example API Requests

### Create an exercise

**POST** `/exercises`

Request body:

```json
{
  "name": "Push Ups",
  "category": "Strength",
  "equipment_needed": false
}
```

### Create a workout

**POST** `/workouts`

Request body:

```json
{
  "date": "2026-12-07",
  "duration_minutes": 45,
  "notes": "Upper body workout"
}
```

### Add an exercise to a workout

**POST** `/workouts/1/exercises/1/workout_exercises`

Request body:

```json
{
  "reps": 15,
  "sets": 3
}
```

The association can also record exercise duration using `duration_seconds`.

## Validation and Error Handling

The API uses Marshmallow schemas to validate and serialize incoming and outgoing data.

Validation includes:

- Required exercise and workout fields.
- Non-empty exercise names and categories.
- Positive workout durations.
- Positive repetitions, sets, and exercise durations when provided.
- At least one performance metric for a workout-exercise association.

The database also enforces constraints to protect data integrity, including unique workout-exercise associations.

Common HTTP responses include:

| Status code | Meaning |
|---|---|
| 200 | Request successful |
| 201 | Resource created successfully |
| 400 | Invalid request data |
| 404 | Requested resource not found |

## Sample Seed Data

The seed script creates:

- 5 exercises: Push Ups, Squats, Running, Bench Press, and Cycling.
- 2 workout sessions.
- 5 workout-exercise associations.

After successful execution, the script displays the number of records created.

## Development

To run the application:

```bash
cd server
export FLASK_APP=app.py
python3 app.py
```

To inspect registered routes:

```bash
flask routes
```

To apply database migrations:

```bash
flask db upgrade
```

## Author

Felix Ouma

GitHub: [https://github.com/felixouma10](https://github.com/felixouma10)

## License

This project was developed as part of a Moringa School learning assignment.