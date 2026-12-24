def calculate_metrics(tp, tn, fp, fn):
    """Calculate classifier metrics from confusion-matrix values."""
    total = tp + tn + fp + fn

    accuracy = (tp + tn) / total if total else 0
    precision = tp / (tp + fp) if (tp + fp) else 0
    recall = tp / (tp + fn) if (tp + fn) else 0
    f1_score = (2 * precision * recall / (precision + recall)
                if (precision + recall) else 0)

    return accuracy, precision, recall, f1_score


try:
    tp = int(input("Enter True Positives (TP): "))
    tn = int(input("Enter True Negatives (TN): "))
    fp = int(input("Enter False Positives (FP): "))
    fn = int(input("Enter False Negatives (FN): "))

    if min(tp, tn, fp, fn) < 0:
        print("Values cannot be negative.")
    else:
        accuracy, precision, recall, f1_score = calculate_metrics(tp, tn, fp, fn)

        print("\nConfusion Matrix:")
        print("                Predicted Positive  Predicted Negative")
        print(f"Actual Positive       {tp:<18} {fn}")
        print(f"Actual Negative       {fp:<18} {tn}")

        print(f"\nAccuracy:  {accuracy * 100:.2f}%")
        print(f"Precision: {precision * 100:.2f}%")
        print(f"Recall:    {recall * 100:.2f}%")
        print(f"F1-Score:  {f1_score * 100:.2f}%")
except ValueError:
    print("Please enter valid integer values.")
