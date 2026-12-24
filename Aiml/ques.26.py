
from math import sqrt


TRAINING_DATA = [
    
    (75000, 780, 15000, 0.20, "Approved"),
    (60000, 720, 20000, 0.25, "Approved"),
    (90000, 810, 30000, 0.18, "Approved"),
    (45000, 650, 12000, 0.35, "Approved"),
    (35000, 580, 25000, 0.55, "Rejected"),
    (28000, 520, 18000, 0.62, "Rejected"),
    (42000, 610, 35000, 0.48, "Rejected"),
    (50000, 560, 40000, 0.58, "Rejected"),
]


def predict_loan(income, credit_score, loan_amount, debt_to_income, k=3):
    """Predict loan approval using k-nearest-neighbors with scaled features."""
    applicant = (income, credit_score, loan_amount, debt_to_income)

    ranges = (
        (20000, 100000),
        (300, 850),
        (5000, 50000),
        (0.10, 0.70),
    )

    def scale(features):
        return tuple(
            (value - low) / (high - low)
            for value, (low, high) in zip(features, ranges)
        )

    applicant_scaled = scale(applicant)
    distances = []

    for train_income, train_score, train_amount, train_dti, label in TRAINING_DATA:
        training_scaled = scale(
            (train_income, train_score, train_amount, train_dti)
        )
        distance = sqrt(
            sum(
                (a - b) ** 2
                for a, b in zip(applicant_scaled, training_scaled)
            )
        )
        distances.append((distance, label))

    neighbors = sorted(distances)[:k]
    approved = sum(label == "Approved" for _, label in neighbors)
    rejected = k - approved
    return "Approved" if approved > rejected else "Rejected"


if __name__ == "__main__":
    applicant = {
        "income": 55000,
        "credit_score": 690,
        "loan_amount": 22000,
        "debt_to_income": 0.30,
    }

    result = predict_loan(**applicant)
    print("Applicant:", applicant)
    print("Loan status:", result)
