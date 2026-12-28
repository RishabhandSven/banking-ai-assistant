# Banking & Finance AI Assistant

Repository path: `week1/assignment_2/`

A multi-turn Banking & Finance AI Assistant for **Horizon Digital Bank** powered by the OpenAI API (`gpt-4o-mini`).

## Setup & Usage

1. Install dependencies:
   ```bash
   pip install openai python-dotenv
   ```
   *(Note: `python-dotenv` is optional if `OPENAI_API_KEY` is already set in your environment.)*

2. Create a `.env` file in `week1/assignment_2/` (never commit `.env`):
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

3. Run interactive CLI mode:
   ```bash
   python assistant.py
   ```

4. Run the scripted 5-turn demo:
   ```bash
   python assistant.py --demo
   ```

## System Prompt Design Decisions

The `SYSTEM_PROMPT` in `assistant.py` is structured into 5 explicit sections:
1. **Role & Persona:** Calm, clear digital-first banking assistant for Horizon Digital Bank.
2. **Knowledge Base:** Sample savings, checking, loan, CD, and robo-investing products with clear illustrative/non-binding disclaimers.
3. **Behavior Constraints & Compliance Guardrails:** Prohibits regulated financial advice, guaranteed returns, or fabricated rates; encourages clarifying questions and human advisor handoff.
4. **Task & Response Structure:** Explains financial health concepts plainly, maps options to user needs, and highlights trade-offs.
5. **Output & Tone Standards:** Concise, scannable formatting with jargon-free language.

**Why `gpt-4o-mini`?** It offers low latency and low cost per token while following structured system prompts and compliance guardrails reliably for customer-facing Q&A.

## Bot vs. Assistant vs. Agent

- **Rule-based Bot (Assignment 1):** Fixed keyword matching; predictable and zero-cost, but brittle on phrasing and has no memory.
- **LLM-backed AI Assistant (Assignment 2):** Understands natural language, maintains multi-turn context, and adapts explanations, while staying within prompt guardrails.
- **Tool-calling AI Agent:** Goes a step further by calling live APIs/tools (e.g., checking real-time balances, submitting loan applications, or booking advisor appointments).
