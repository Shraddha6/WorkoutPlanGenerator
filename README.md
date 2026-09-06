# AI Workout Plan Generator

A **Streamlit** web application that creates personalized weekly workout plans using the **Groq** LLM. The app collects user fitness goals, experience level, available training days, equipment, and any injury constraints, then generates a structured plan that can be viewed, downloaded, and shared.

---

## Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the App](#running-the-app)
- [Usage Guide](#usage-guide)
- [Contributing](#contributing)
- [License](#license)

---

## Features

- **Dynamic Prompt Generation** – Uses LangChain to build a detailed prompt for the LLM based on user inputs.
- **Input Validation** – Ensures sensible values (e.g., at least one training day).
- **Injury‑aware Plans** – Adjusts workouts to avoid user‑specified limitations.
- **Downloadable Output** – Users can download the generated plan as a plain‑text file.
- **Simple UI** – Clean, responsive Streamlit interface.

---

## Project Structure

```
WorkoutPlanGenerator/
├── app.py                  # Streamlit UI and interaction logic
├── workout_generator.py    # Calls Groq API, validates response, handles errors
├── prompt_builder.py       # Constructs the LangChain chat prompt template
├── config.py               # Constants, enums, and the WorkoutInputs dataclass
├── .env                    # Environment file for API keys (not version‑controlled)
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation (this file)
```

---

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/WorkoutPlanGenerator.git
   cd WorkoutPlanGenerator
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

---

## Configuration

The application requires a Groq API key. Create a `.env` file in the project root (it is already listed in `.gitignore`) and add:

```dotenv
GROQ_API_KEY=your_groq_api_key_here
```

> **Note:** Keep this key secret – never commit it to version control.

---

## Running the App

Start the Streamlit server:

```bash
streamlit run app.py
```

The app will be available at `http://localhost:8501`. Open this URL in your browser to interact with the generator.

---

## Usage Guide

1. **Select your fitness goal** – e.g., "Build muscle", "Lose weight", etc.
2. **Choose your experience level** – Beginner, Intermediate, Advanced.
3. **Set the number of training days per week** using the slider (1‑7).
4. **Pick your available equipment** – From body‑weight only to full‑gym.
5. (Optional) **Enter any injuries or limitations** – The plan will avoid exercises that could aggravate these.
6. Click **"🚀 Generate My Workout Plan"**.
7. Wait ~10‑20 seconds while the LLM creates your plan.
8. Review the generated plan, and use the **Download** button to save it as `workout_plan.txt`.

---

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

Typical workflow:

```bash
git checkout -b feature/your-feature-name
# make changes
git commit -am "Add your description"
git push origin feature/your-feature-name
# open a PR via the GitHub UI
```

Please ensure code follows the existing style and includes appropriate docstrings.

---

## License

This project is licensed under the MIT License – see the `LICENSE` file for details. 
