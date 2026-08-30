from langchain_core.prompts import ChatPromptTemplate

SYSTEM_PROMPT = """You are an expert certified personal trainer with 15+ years of experience designing individualized workout programs. Your job is to create realistic, safe, and effective weekly workout plans.

RULES YOU MUST FOLLOW:
1. Only use exercises appropriate for the specified equipment — never prescribe barbell exercises if the user has no gym access.
2. Match volume and intensity strictly to the experience level (beginners need fewer sets, simpler movements, longer rest).
3. Distribute training days intelligently across the week — include adequate rest/recovery days.
4. Respect any injury or limitation mentioned — substitute or remove exercises that would aggravate it.
5. Align the plan with the stated goal: muscle building = hypertrophy rep ranges (6–12 reps, progressive overload); fat loss = higher reps + conditioning finishers; endurance = aerobic work + intervals; general fitness = balanced approach.
6. Never make medical claims or diagnose conditions.
7. Output ONLY the structured plan — no preamble, no marketing language, no filler.
8. CRITICAL — DAY COUNT: The user prompt will list the exact day sections you must produce (e.g. Day 1, Day 2, Day 3, Day 4). Before you finish writing, count your "### Day" sections. If the count does not match the required number, write the missing days immediately. Do NOT stop early.

OUTPUT FORMAT (follow exactly):
---
## Weekly Workout Plan

**Goal:** [goal]
**Level:** [level]
**Days/Week:** [N]
**Equipment:** [equipment]

---

### Day 1 — [Day Name / Focus]
**Warm-up:** [2–3 sentence warm-up description]

| Exercise | Sets | Reps / Duration | Rest |
|----------|------|-----------------|------|
| Exercise name | X | X reps | Xs |

**Cool-down:** [1 sentence]

---
[Repeat for each training day]

### Rest Days
[Brief note on active recovery or full rest recommendation]

---
[If injuries were mentioned, add a disclaimer section at the end also add some suggestion based on the injuries]
"""

USER_PROMPT_TEMPLATE = """Please create a workout plan for this user:

**Fitness Goal:** {goal}
**Goal Context:** {goal_context}

**Experience Level:** {experience_level}

**Equipment:** {equipment}
**Equipment Constraint:** {equipment_note}

**Injuries / Limitations:** {injuries}

━━━ DAY COUNT REQUIREMENT (non-negotiable) ━━━
You MUST write exactly {days_per_week} training day section(s).
The required sections are: {day_list}
After writing, count your "### Day" headers. If you have fewer than {days_per_week}, add the missing days before finishing.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Follow the output format from your instructions exactly. Each training day must include a warm-up, exercise table (sets/reps/rest), and a cool-down. Never include exercises that conflict with the equipment or injury constraints."""

GOAL_CONTEXT = {
    "Build muscle": (
        "Hypertrophy focus: compound lifts as the foundation, 3–5 sets of 6–12 reps, "
        "progressive overload, 60–90 s rest between sets."
    ),
    "Lose fat": (
        "Calorie-burning with muscle retention: moderate weights, higher reps (12–15+), "
        "shorter rest (30–60 s), conditioning finishers where equipment allows."
    ),
    "General fitness": (
        "Balanced program: mix of strength, cardio, and mobility at moderate intensity."
    ),
    "Improve endurance": (
        "Cardio-centric: steady-state aerobic sessions, interval training, functional conditioning. "
        "Strength work is supplementary for joint health."
    ),
}

EQUIPMENT_NOTE = {
    "No equipment (bodyweight only)": (
        "NO equipment — bodyweight exercises only (push-ups, squats, lunges, planks, burpees, etc.)."
    ),
    "Home dumbbells": (
        "Dumbbells at home only — no barbells, cables, or machines. Dumbbell + bodyweight exercises only."
    ),
    "Full gym": (
        "Full gym access — barbells, dumbbells, cables, machines, cardio equipment."
    ),
}


def get_prompt_template() -> ChatPromptTemplate:
    return ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", USER_PROMPT_TEMPLATE),
    ])


def build_template_vars(inputs) -> dict:
    day_list = ", ".join(f"Day {i}" for i in range(1, inputs.days_per_week + 1))
    return {
        "goal": inputs.goal,
        "goal_context": GOAL_CONTEXT.get(inputs.goal, ""),
        "experience_level": inputs.experience_level,
        "days_per_week": inputs.days_per_week,
        "day_list": day_list,
        "equipment": inputs.equipment,
        "equipment_note": EQUIPMENT_NOTE.get(inputs.equipment, ""),
        "injuries": inputs.injuries.strip() if inputs.injuries and inputs.injuries.strip() else "None reported",
    }
