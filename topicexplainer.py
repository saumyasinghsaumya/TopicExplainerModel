
from engine import ask


def run():
    topic = input("Topic: ").strip()

    if not topic:
        return

    levels = {
        "1": "beginner",
        "2": "intermediate",
        "3": "advanced"
    }

    languages = {
        "1": "English",
        "2": "Hindi",
        "3": "Hinglish"
    }

    print("\nChoose Explanation Level:")
    print("1. Beginner")
    print("2. Intermediate")
    print("3. Advanced")

    choice = input("Enter choice: ").strip()
    level = levels.get(choice, "beginner")

    print("\nChoose Language:")
    print("1. English")
    print("2. Hindi")
    print("3. Hinglish")

    lang_choice = input("Enter choice: ").strip()
    language = languages.get(lang_choice, "English")

    instructions = {
    "English": """
    Write entirely in English.
    """,

    "Hindi": """
    Write entirely in natural Hindi using Devanagari script.
    """,

    "Hinglish": """
    STRICT LANGUAGE RULE:

    Write in Roman Hinglish, NOT English.

    Use Hindi grammar and sentence structure.
    Write Hindi words using English alphabets only.
    Mix English technical terms naturally.

    Every explanation must sound like a person
    speaking Hindi mixed with English.

    Follow this writing style:

    "Deep Learning, Machine Learning ka ek advanced
    part hai. Isme computer artificial neural networks
    ki help se data se patterns seekhta hai."

    "Jaise agar hum computer ko thousands of cat aur
    dog images dikhayein, toh woh dheere-dheere
    dono ke beech difference samajhna seekh sakta hai."

    Do not write complete English sentences.
    Do not use Devanagari script.
    """
}

    prompt = (
        f"Explain {topic} to a {level} learner.\n\n"
        f"Language: {language}\n"
        f"{instructions[language]}\n\n"
        "Include these sections:\n"
        "1. Definition\n"
        "2. Everyday Example\n"
        "3. Two Practical Applications\n\n"
        "Be accurate, clear and concise."
    )

    print(f"\nGenerating {language} explanation...\n")

    answer = ask("You are a helpful teacher.", prompt)

    print(answer)


if __name__ == "__main__":
    run()
