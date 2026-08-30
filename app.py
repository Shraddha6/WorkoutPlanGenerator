import streamlit as st

from config import FITNESS_GOALS, EXPERIENCE_LEVELS, EQUIPMENT_OPTIONS, WorkoutInputs
from workout_generator import generate_workout_plan

st.set_page_config(
    page_title="AI Workout Planner",
    page_icon="🏋️",
    layout="centered",
)

st.title("🏋️ AI Workout Plan Generator")
st.caption("Tell us about yourself and get a personalized weekly workout plan")

st.divider()

# ── Inputs ────────────────────────────────────────────────────────────────────

st.subheader("Your Profile")

col1, col2 = st.columns(2)

with col1:
    goal = st.selectbox(
        "Fitness goal",
        options=FITNESS_GOALS,
        help="What is the primary outcome you want from training?",
    )

with col2:
    experience_level = st.selectbox(
        "Experience level",
        options=EXPERIENCE_LEVELS,
        help="How long have you been training consistently?",
    )

col3, col4 = st.columns(2)

with col3:
    days_per_week = st.slider(
        "Training days per week",
        min_value=1,
        max_value=7,
        value=4,
        help="How many days can you commit to working out each week?",
    )

with col4:
    equipment = st.selectbox(
        "Equipment access",
        options=EQUIPMENT_OPTIONS,
        help="What equipment do you have available?",
    )

injuries = st.text_area(
    "Injuries or limitations (optional)",
    placeholder="e.g. bad knees, no overhead pressing, lower back pain",
    height=80,
    help="Leave blank if none. The plan will be adjusted to avoid aggravating these.",
)

st.divider()

# ── Generate ──────────────────────────────────────────────────────────────────

generate_clicked = st.button("🚀 Generate My Workout Plan", type="primary", use_container_width=True)

if generate_clicked:
    if days_per_week == 0:
        st.error("Please select at least 1 training day per week.")
    else:
        inputs = WorkoutInputs(
            goal=goal,
            experience_level=experience_level,
            days_per_week=days_per_week,
            equipment=equipment,
            injuries=injuries,
        )

        with st.spinner("Building your personalized plan — this takes about 10–20 seconds…"):
            plan, error = generate_workout_plan(inputs)

        if error:
            st.error(f"⚠️ {error}")
        else:
            st.success("Your plan is ready!")
            st.divider()

            if injuries and injuries.strip():
                st.info(
                    "**Heads up:** This plan has been adapted based on the limitations you mentioned. "
                    "Always consult a qualified healthcare professional before starting any new exercise "
                    "program, especially if you have existing injuries or medical conditions.",
                    icon="ℹ️",
                )

            st.markdown(plan)

            st.divider()
            st.download_button(
                label="⬇️ Download Plan as Text",
                data=plan,
                file_name="workout_plan.txt",
                mime="text/plain",
                use_container_width=True,
            )
