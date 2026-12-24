def calculate_confidence(factors):
    """Combine simple confidence factors as their product."""
    result = 1.0
    for factor in factors:
        result *= factor
    return result


def uncertain_rule(reason, confidence_factors, outcome, probability_weights=None):
    """Apply a rule and return the outcome with its certainty."""
    confidence = calculate_confidence(confidence_factors)

    
    if probability_weights:
        certainty = confidence * probability_weights.get(outcome, 0.0)
    else:
        certainty = confidence

    return {
        "reason": reason,
        "outcome": outcome,
        "certainty": round(certainty, 4)
    }


if __name__ == "__main__":
    # Example: 
    rules = [
        uncertain_rule(
            "Evidence is consistent with high temperature",
            [0.9, 0.8],
            "Possibly has a fever",
            {"Possibly has a fever": 0.95}
        ),
        uncertain_rule(
            "Weather and sky observations suggest rain",
            [0.7, 0.85],
            "Rain likely",
            {"Rain likely": 0.9}
        )
    ]

    for rule in rules:
        print(f"Reason: {rule['reason']}")
        print(f"Outcome: {rule['outcome']}")
        print(f"Certainty: {rule['certainty']}")
        print()
