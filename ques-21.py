
from collections import defaultdict

TRAINING_DATA = [
    (95, 88, "Pass"),
    (88, 82, "Pass"),
    (72, 76, "Pass"),
    (65, 70, "Pass"),
    (58, 65, "Fail"),
    (45, 52, "Fail"),
    (35, 48, "Fail"),
    (78, 58, "Fail"),
    (82, 62, "Pass"),
    (55, 74, "Pass"),
]


def category(value):
    """Convert a percentage into Low, Medium, or High."""
    if value < 60:
        return "Low"
    if value < 75:
        return "Medium"
    return "High"


def train(data):
    """Learn class priors and feature likelihoods with Laplace smoothing."""
    class_counts = defaultdict(int)
    attendance_counts = defaultdict(lambda: defaultdict(int))
    internal_counts = defaultdict(lambda: defaultdict(int))

    for attendance, internal, result in data:
        class_counts[result] += 1
        attendance_counts[result][category(attendance)] += 1
        internal_counts[result][category(internal)] += 1

    classes = list(class_counts)
    total = len(data)
    priors = {cls: class_counts[cls] / total for cls in classes}

    
    likelihoods = {}
    for cls in classes:
        likelihoods[cls] = {
            "attendance": {
                cat: (attendance_counts[cls][cat] + 1)
                / (class_counts[cls] + 3)
                for cat in ("Low", "Medium", "High")
            },
            "internal": {
                cat: (internal_counts[cls][cat] + 1)
                / (class_counts[cls] + 3)
                for cat in ("Low", "Medium", "High")
            },
        }
    return priors, likelihoods, classes


def predict(attendance, internal, priors, likelihoods, classes):
    """Calculate posterior probabilities for each exam outcome."""
    attendance_cat = category(attendance)
    internal_cat = category(internal)
    scores = {}

    for cls in classes:
        scores[cls] = (
            priors[cls]
            * likelihoods[cls]["attendance"][attendance_cat]
            * likelihoods[cls]["internal"][internal_cat]
        )

    evidence = sum(scores.values())
    posteriors = {cls: score / evidence for cls, score in scores.items()}
    predicted = max(posteriors, key=posteriors.get)
    return predicted, posteriors


def main():
    priors, likelihoods, classes = train(TRAINING_DATA)

    try:
        attendance = float(input("Enter attendance percentage: "))
        internal = float(input("Enter internal assessment score (percentage): "))
    except ValueError:
        print("Please enter numeric percentages.")
        return

    if not (0 <= attendance <= 100 and 0 <= internal <= 100):
        print("Percentages must be between 0 and 100.")
        return

    predicted, posteriors = predict(
        attendance, internal, priors, likelihoods, classes
    )

    print("\nAttendance category:", category(attendance))
    print("Internal assessment category:", category(internal))
    for outcome in classes:
        print(f"P({outcome} | evidence): {posteriors[outcome]:.4f}")
    print("Predicted outcome:", predicted)


if __name__ == "__main__":
    main()
