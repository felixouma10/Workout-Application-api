from marshmallow import (
    Schema,
    fields,
    validate,
    validates_schema,
    ValidationError
)


# Basic exercise information
class ExerciseSummarySchema(Schema):
    id = fields.Integer(dump_only=True)
    name = fields.String()
    category = fields.String()
    equipment_needed = fields.Boolean()


# Basic workout information
class WorkoutSummarySchema(Schema):
    id = fields.Integer(dump_only=True)
    date = fields.Date()
    duration_minutes = fields.Integer()
    notes = fields.String(allow_none=True)


# Workout-exercise association
class WorkoutExerciseSchema(Schema):
    id = fields.Integer(dump_only=True)

    workout_id = fields.Integer(dump_only=True)
    exercise_id = fields.Integer(dump_only=True)

    reps = fields.Integer(
        allow_none=True,
        validate=validate.Range(min=1)
    )

    sets = fields.Integer(
        allow_none=True,
        validate=validate.Range(min=1)
    )

    duration_seconds = fields.Integer(
        allow_none=True,
        validate=validate.Range(min=1)
    )

    exercise = fields.Nested(
        ExerciseSummarySchema,
        dump_only=True
    )

    workout = fields.Nested(
        WorkoutSummarySchema,
        dump_only=True
    )

    @validates_schema
    def validate_metrics(self, data, **kwargs):
        metrics = [
            data.get("reps"),
            data.get("sets"),
            data.get("duration_seconds")
        ]

        if not any(value is not None for value in metrics):
            raise ValidationError(
                "Provide at least one of reps, sets, or duration_seconds."
            )


# Full exercise schema
class ExerciseSchema(Schema):
    id = fields.Integer(dump_only=True)

    name = fields.String(
        required=True,
        validate=validate.Regexp(
        r".*\S.*",
        error="Name cannot be empty."
        )
    )

    category = fields.String(
        required=True,
        validate=validate.Regexp(
        r".*\S.*",
        error="Category cannot be empty."
        )
    )

    equipment_needed = fields.Boolean(required=True)

    workout_exercises = fields.Nested(
        WorkoutExerciseSchema,
        many=True,
        dump_only=True
    )

# Full workout schema
class WorkoutSchema(Schema):
    id = fields.Integer(dump_only=True)

    date = fields.Date(required=True)

    duration_minutes = fields.Integer(
        required=True,
        validate=validate.Range(min=1)
    )

    notes = fields.String(allow_none=True)

    workout_exercises = fields.Nested(
        WorkoutExerciseSchema,
        many=True,
        dump_only=True
    )
