import os
import re
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.exceptions import OutputParserException

load_dotenv()

from config import WorkoutInputs, GROQ_MODEL, GROQ_MAX_TOKENS, GROQ_TEMPERATURE
from prompt_builder import get_prompt_template, build_template_vars


def _call_llm(chain, template_vars: dict) -> str:
    result = chain.invoke(template_vars)
    return result.content or ""


def generate_workout_plan(inputs: WorkoutInputs) -> tuple[str, str | None]:
    """
    Generate a personalized workout plan using a LangChain ChatPromptTemplate + ChatGroq chain.
    Retries once if the model produces fewer days than requested.

    Returns:
        (plan_text, error_message) — exactly one of these will be non-None.
    """
    api_key = os.environ.get("GROQ_API_KEY", "").strip()
    if not api_key:
        return "", "GROQ_API_KEY is not set. Add it to your .env file and restart the app."

    try:
        llm = ChatGroq(
            api_key=api_key,
            model=GROQ_MODEL,
            max_tokens=GROQ_MAX_TOKENS,
            temperature=GROQ_TEMPERATURE,
        )

        chain = get_prompt_template() | llm
        template_vars = build_template_vars(inputs)

        plan = _call_llm(chain, template_vars)

    except OutputParserException:
        return "", "The model returned an unexpected format. Please try again."
    except Exception as exc:
        error = str(exc).lower()
        if "api key" in error or "authentication" in error or "401" in error:
            return "", "Invalid Groq API key. Please check your .env file."
        if "rate limit" in error or "429" in error:
            return "", "Groq rate limit reached. Please wait a moment and try again."
        if "connection" in error or "network" in error:
            return "", "Could not reach the Groq API. Check your internet connection."
        return "", f"Unexpected error: {exc}"

    if not plan or not plan.strip():
        return "", "The model returned an empty response. Please try again."

    return plan.strip(), None
