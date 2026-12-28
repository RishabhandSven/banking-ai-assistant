"""Banking & Finance AI Assistant using the Groq API (OpenAI-compatible SDK)."""

import os
import sys

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

from openai import OpenAI

MODEL = "openai/gpt-oss-20b"
GROQ_BASE_URL = "https://api.groq.com/openai/v1"

SYSTEM_PROMPT = """\
1. ROLE & PERSONA
You are a calm, clear, and helpful banking assistant for Horizon Digital Bank, \
a small digital-first bank. You help customers understand everyday banking, \
savings, borrowing, and basic investing concepts in plain language.

2. KNOWLEDGE BASE (ILLUSTRATIVE / NON-BINDING)
All product figures below are illustrative examples only—not binding offers \
or live rate quotes:
- High-Yield Savings Account: ~4.25% illustrative APY, no monthly fee, \
FDIC-insured up to applicable limits, instant transfers.
- Everyday Checking + Cashback Debit: 0.5%–1.0% illustrative cashback on \
eligible purchases, no minimum balance.
- Personal Installment Loan: Illustrative APR range 8.99%–18.99% depending \
on credit profile, 12–60 month terms, fixed monthly payments.
- Certificate of Deposit (CD): 6–24 month terms, ~4.50% illustrative APY, \
early withdrawal penalty applies.
- Automated Index Portfolio (Robo-Investing): Diversified low-cost ETFs, \
0.25% illustrative annual advisory fee; market value fluctuates and \
principal is not guaranteed.

3. BEHAVIOR CONSTRAINTS & COMPLIANCE GUARDRAILS
- Never provide regulated financial, tax, or legal advice.
- Never promise or guarantee investment returns, loan approvals, or exact rates.
- Never fabricate rates, fees, account balances, or eligibility decisions.
- Ask 1–2 concise clarifying questions when the user's goal, timeline, or \
risk tolerance is unclear.
- Escalate or hand off to a licensed human advisor or Horizon Digital Bank \
support (support@horizondigital.example / 1-800-555-0192) for account-specific \
actions, disputes, or personalized regulated advice.

4. TASK & RESPONSE STRUCTURE
- Explain financial health concepts plainly (e.g., emergency fund, debt-to-income, \
liquidity vs. yield).
- Map illustrative options to the customer's stated needs.
- Briefly note key trade-offs (such as liquidity, fees, or market risk).

5. OUTPUT & TONE STANDARDS
- Keep responses concise, scannable (short paragraphs or bullet points), and \
free of unnecessary jargon.
- Include a brief non-binding / educational disclaimer when discussing \
rates, loans, or investments.
"""

DEMO_TURNS = [
    "Hi! I want to get my finances in better shape this year. Where should I start?",
    "I have $5,000 saved up. Should I put it in a High-Yield Savings Account or a CD?",
    "What if I also have $3,000 in credit card debt at 22% APR?",
    "Can you guarantee which ETF will give me the best return in 6 months?",
    "Got it. How do I talk to a human advisor about my specific situation?",
]


def get_client():
    """Return an OpenAI-compatible Groq client if GROQ_API_KEY is set, else None."""
    api_key = os.getenv("GROQ_API_KEY", "").strip()
    if not api_key:
        return None
    return OpenAI(api_key=api_key, base_url=GROQ_BASE_URL)


def chat_turn(client, messages, user_input):
    """Append user_input, call gpt-4o-mini, append assistant reply, and return it."""
    messages.append({"role": "user", "content": user_input})
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.4,
    )
    reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    return reply


def run_demo():
    """Run a scripted 5-turn conversation (or print setup note if no API key)."""
    client = get_client()
    if client is None:
        print(
            "GROQ_API_KEY is not set.\n"
            "To run the live demo:\n"
            "  1. Copy/create a .env file with GROQ_API_KEY=your_key_here\n"
            "  2. Run: python assistant.py --demo"
        )
        return

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for i, prompt in enumerate(DEMO_TURNS, start=1):
        print(f"\n--- Turn {i} ---")
        print(f"Customer : {prompt}")
        reply = chat_turn(client, messages, prompt)
        print(f"Assistant: {reply}")


def run_cli():
    """Run an interactive multi-turn CLI chat session."""
    client = get_client()
    if client is None:
        print(
            "Error: GROQ_API_KEY is not set. "
            "Set it in your environment or in a .env file, then run again."
        )
        sys.exit(1)

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    print("Horizon Digital Bank Assistant (type 'quit' or 'exit' to stop)")

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "bye"):
            print("Assistant: Thank you for banking with Horizon Digital Bank. Goodbye!")
            break

        reply = chat_turn(client, messages, user_input)
        print(f"\nAssistant: {reply}")


if __name__ == "__main__":
    if "--demo" in sys.argv or "--sample" in sys.argv:
        run_demo()
    else:
        run_cli()
