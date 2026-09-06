# Usage Guide for AI Workout Plan Generator

This guide walks you through the steps to run the **AI Workout Plan Generator** locally, from installation to generating your first personalized workout plan.

---

## Prerequisites

- **Python 3.9+** installed on your system.
- An active **Groq API key** (sign up at https://groq.com/ if you don’t have one).
- Basic familiarity with the command line.

---

## 1. Clone the Repository

```bash
git clone https://github.com/yourusername/WorkoutPlanGenerator.git
cd WorkoutPlanGenerator
```

---

## 2. Set Up a Virtual Environment (Recommended)

```bash
python -m venv venv
# Activate the environment
# macOS / Linux
source venv/bin/activate
# Windows
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If you encounter any issues, ensure `pip` is up‑to‑date:

```bash
pip install --upgrade pip
```

---

## 4. Configure the Groq API Key

Create a `.env` file in the project root (it is already ignored by Git). Add the following line, replacing the placeholder with your actual key:

```dotenv
GROQ_API_KEY=your_groq_api_key_here
```

> **Security tip:** Never commit `.env` to version control. The repository’s `.gitignore` already excludes it.

---

## 5. Run the Streamlit Application

```bash
streamlit run app.py
```

The app will launch and provide a local URL, typically `http://localhost:8501`. Open this URL in a web browser.

---

## 6. Interact with the UI

1. **Fitness Goal** – Choose what you aim to achieve (e.g., build muscle, lose weight).
2. **Experience Level** – Select Beginner, Intermediate, or Advanced.
3. **Training Days per Week** – Use the slider to indicate how many days you can train (1‑7).
4. **Equipment Access** – Pick the equipment you have available.
5. **Injuries / Limitations** – (Optional) Describe any injuries so the plan avoids problematic movements.
6. Click **"🚀 Generate My Workout Plan"**.

The app will display a loading spinner while the LLM processes your request (≈10‑20 seconds). Once complete, the generated plan appears below the button.

---

## 7. Download the Plan

A **Download** button lets you save the plan as `workout_plan.txt`. This plain‑text file can be printed, shared, or imported into note‑taking apps.

---

## 8. Troubleshooting

- **Error: `GROQ_API_KEY` not set** – Ensure the `.env` file exists and contains the correct key. Restart the Streamlit server after making changes.
- **No plan generated / API error** – Check your internet connection and verify that the API key is still valid.
- **Streamlit fails to start** – Confirm that all dependencies installed correctly. Re‑run `pip install -r requirements.txt`.

---

## 9. Extending the Project

If you wish to add new features (e.g., additional workout categories, custom prompt tweaks), follow these steps:

1. Create a new branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```
2. Implement changes in the appropriate module (`prompt_builder.py`, `workout_generator.py`, etc.).
3. Run the app locally to test.
4. Commit and push your branch, then open a Pull Request on GitHub.

---

## 10. Further Resources

- **Streamlit Documentation** – https://docs.streamlit.io/
- **LangChain Prompt Templates** – https://python.langchain.com/docs/modules/model_io/prompts/
- **Groq API Reference** – https://console.groq.com/docs/api-reference

---

Enjoy building your personalized workout plan! 🚀
