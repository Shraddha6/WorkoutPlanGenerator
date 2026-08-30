# AI Workout Plan Generator

A Streamlit app that generates personalized weekly workout plans.

---

## Project Structure

```
WorkoutPlanGenerator/
├── app.py                  # Streamlit UI
├── workout_generator.py    # Groq API call + validation logic
├── prompt_builder.py       # LangChain prompt template
├── config.py               # Constants and WorkoutInputs dataclass
├── .env                    # API key (not committed)
└── requirements.txt
```

---

## Setup

**1. Clone the repo and install dependencies**
```bash
pip install -r requirements.txt
```

**2. Add your Groq API key to `.env`**
```
GROQ_API_KEY=your_groq_api_key_here
```

**3. Run the app**
```bash
streamlit run app.py
```

---

## What it collects

| Input | Type |
|-------|------|
| Fitness goal | Dropdown |
| Experience level | Dropdown |
| Days available per week | Slider (1–7) |
| Equipment access | Dropdown |
| Injuries / limitations | Optional text |

---

## Tech Stack

- **Python** — type hints, dataclasses, try/except error handling
- **Streamlit** — single-page UI
- **LangChain** — `ChatPromptTemplate` for structured prompt building
- **Groq** — LLM inference 
