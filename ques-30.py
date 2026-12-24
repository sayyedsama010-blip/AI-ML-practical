"""Rule-based/probabilistic viral infection likelihood predictor."""


def predict(fever: str, cough: str, covid_result: str, blood_report: str) -> tuple[str, float]:
    """Return a diagnosis category and estimated likelihood percentage."""
    fever = fever.strip().lower()
    cough = cough.strip().lower()
    covid = covid_result.strip().lower()
    blood = blood_report.strip().lower()

    score = 0.0

    if fever == "yes":
        score += 0.25
    if cough == "yes":
        score += 0.20

    if covid in ("yes", "positive"):
        score += 0.45
    elif covid in ("no", "negative"):
        score -= 0.15

    if blood in ("pending", "not available", "na", ""):
        score += 0.05

    likelihood = max(0.0, min(1.0, score))

    if covid in ("yes", "positive"):
        return "Likely viral infection (COVID-positive)", likelihood * 100
    if likelihood >= 0.60:
        return "Likely viral infection", likelihood * 100
    if likelihood >= 0.35:
        return "Possible viral infection", likelihood * 100
    return "Low likelihood of viral infection", likelihood * 100


def ask_yes_no(prompt: str) -> str:
    while True:
        value = input(prompt).strip().lower()
        if value in ("yes", "no"):
            return value
        print("Please enter Yes or No.")


def main() -> None:
    fever = ask_yes_no("Fever (Yes/No): ")
    cough = ask_yes_no("Cough (Yes/No): ")

    while True:
        covid = input("COVID test result (Yes/No/Not Available): ").strip().lower()
        if covid in ("yes", "no", "not available"):
            break
        print("Please enter Yes, No, or Not Available.")

    blood = input("Blood Test Report (Pending/Available): ").strip()
    result, likelihood = predict(fever, cough, covid, blood)
    print(f"\nPrediction: {result}")
    print(f"Estimated likelihood: {likelihood:.1f}%")
    print("This is a screening aid, not a medical diagnosis.")


if __name__ == "__main__":
    main()
