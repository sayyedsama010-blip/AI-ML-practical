# Probability Calculator and Rule-Based Legal Eligibility Checker


def calculate_probabilities(prior, evidence_given_positive, evidence_given_negative):
    """Calculate prior, conditional, and posterior probabilities."""
    conditional_positive = evidence_given_positive
    posterior_positive = (
        evidence_given_positive * prior
        / ((evidence_given_positive * prior)
           + (evidence_given_negative * (1 - prior)))
    )
    posterior_negative = 1 - posterior_positive

    return {
        "prior": prior,
        "conditional_positive": conditional_positive,
        "conditional_negative": evidence_given_negative,
        "posterior_positive": posterior_positive,
        "posterior_negative": posterior_negative,
    }


def legal_eligibility(age, citizen=False, licensed=False, criminal_record=False):
    """Apply simple rules to determine voting, driving and employment eligibility."""
    voting = age >= 18 and citizen and not criminal_record
    driving = age >= 18 and licensed
    employment = age >= 18 and not criminal_record

    return {
        "voting": "Eligible" if voting else "Not Eligible",
        "driving": "Eligible" if driving else "Not Eligible",
        "employment": "Eligible" if employment else "Not Eligible",
    }


def main():
    print("=== Probability Calculation ===")
    prior = float(input("Enter prior probability (0 to 1): "))
    positive_given_positive = float(input("Enter P(Evidence | Positive): "))
    positive_given_negative = float(input("Enter P(Evidence | Negative): "))

    if not (0 <= prior <= 1 and 0 <= positive_given_positive <= 1 and
            0 <= positive_given_negative <= 1):
        print("Probabilities must be between 0 and 1.")
        return

    denominator = (positive_given_positive * prior) + (
        positive_given_negative * (1 - prior))
    if denominator == 0:
        print("Posterior cannot be calculated because P(Evidence) is zero.")
    else:
        probabilities = calculate_probabilities(
            prior, positive_given_positive, positive_given_negative)
        print(f"Prior P(Positive): {probabilities['prior']:.4f}")
        print("Conditional probabilities:")
        print(f"  P(Evidence | Positive): {probabilities['conditional_positive']:.4f}")
        print(f"  P(Evidence | Negative): {probabilities['conditional_negative']:.4f}")
        print(f"Posterior P(Positive | Evidence): {probabilities['posterior_positive']:.4f}")

    print("\n=== Legal Eligibility Checker ===")
    age = int(input("Enter age: "))
    citizen = input("Is the person a citizen? (yes/no): ").strip().lower() == "yes"
    licensed = input("Does the person have a driving licence? (yes/no): ").strip().lower() == "yes"
    criminal_record = input("Does the person have a criminal record? (yes/no): ").strip().lower() == "yes"

    results = legal_eligibility(age, citizen, licensed, criminal_record)
    for activity, status in results.items():
        print(f"{activity.capitalize()}: {status}")


if __name__ == "__main__":
    main()
