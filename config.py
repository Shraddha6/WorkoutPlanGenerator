from dataclasses import dataclass

GROQ_MODEL = "openai/gpt-oss-20b"
GROQ_MAX_TOKENS = 2048
GROQ_TEMPERATURE = 0.1

FITNESS_GOALS = [
    "Build muscle",
    "Lose fat",
    "General fitness",
    "Improve endurance",
]

EXPERIENCE_LEVELS = [
    "Beginner",
    "Intermediate",
    "Advanced",
]

EQUIPMENT_OPTIONS = [
    "No equipment (bodyweight only)",
    "Home dumbbells",
    "Full gym",
]


@dataclass
class WorkoutInputs:
    goal: str
    experience_level: str
    days_per_week: int
    equipment: str
    injuries: str
