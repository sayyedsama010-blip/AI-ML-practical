
from collections import defaultdict



data = [
    ("Sunny", "Hot", "No"),
    ("Sunny", "Hot", "No"),
    ("Overcast", "Hot", "Yes"),
    ("Rain", "Mild", "Yes"),
    ("Rain", "Cool", "Yes"),
    ("Overcast", "Cool", "Yes"),
    ("Sunny", "Mild", "No"),
]

labels = [row[-1] for row in data]
features = [row[:-1] for row in data]


class_counts = defaultdict(int)
for label in labels:
    class_counts[label] += 1

print("Class probabilities:")
for label, count in class_counts.items():
    print(f"P({label}) = {count}/{len(labels)} = {count / len(labels):.4f}")


feature_counts = defaultdict(lambda: defaultdict(int))
for features_row, label in zip(features, labels):
    for index, value in enumerate(features_row):
        feature_counts[(index, value)][label] += 1

print("\nConditional probabilities:")
for (index, value), counts in feature_counts.items():
    for label, count in counts.items():
        print(
            f"P(feature {index + 1}={value} | {label}) = "
            f"{count}/{class_counts[label]} = {count / class_counts[label]:.4f}"
        )


def naive_bayes_predict(sample):
    """Predict a class using the Naive Bayes likelihood and prior probabilities."""
    scores = {}
    for label in class_counts:
        score = class_counts[label] / len(labels)
        for index, value in enumerate(sample):
            matching_values = feature_counts[(index, value)][label]
           
            possible_values = len({row[index] for row in features})
            score *= (matching_values + 1) / (class_counts[label] + possible_values)
        scores[label] = score

    print("\nPrediction scores:", scores)
    return max(scores, key=scores.get)


new_sample = ("Sunny", "Cool")
print("Sample:", new_sample)
print("Predicted class:", naive_bayes_predict(new_sample))
