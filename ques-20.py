
iris_like_data = [
    (5.1, 3.5, 1.4, 0.2),
    (4.9, 3.0, 1.4, 0.2),
    (6.0, 2.9, 4.5, 1.5),
    (5.7, 2.8, 4.1, 1.3),
    (6.7, 3.1, 5.6, 2.4),
    (6.3, 3.3, 6.0, 2.5),
]


def label_species(petal_length):
    """Assign a class label using petal length (a simple rule-based labeler)."""
    if petal_length < 2.0:
        return "Iris-setosa"
    if petal_length < 5.0:
        return "Iris-versicolor"
    return "Iris-virginica"


def categorize_petal_length(petal_length):
    """Categorize a sample by petal length."""
    if petal_length < 2.0:
        return "Short"
    if petal_length < 5.0:
        return "Medium"
    return "Long"


print("Sepal L | Sepal W | Petal L | Petal W | Label           | Category")
print("-" * 73)

counts = {}
for sepal_length, sepal_width, petal_length, petal_width in iris_like_data:
    species = label_species(petal_length)
    category = categorize_petal_length(petal_length)
    counts[species] = counts.get(species, 0) + 1
    print(f"{sepal_length:7.1f} | {sepal_width:7.1f} | {petal_length:7.1f} | "
          f"{petal_width:7.1f} | {species:<15} | {category}")

print("\nNumber of samples by label:")
for species, count in counts.items():
    print(f"{species}: {count}")
