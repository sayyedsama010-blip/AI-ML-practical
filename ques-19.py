import math

TRAINING_DATA = [
    ("hot", "high", "Sunny"),
    ("hot", "high", "Sunny"),
    ("hot", "normal", "Sunny"),
    ("mild", "high", "Sunny"),
    ("cool", "normal", "Rainy"),
    ("cool", "normal", "Rainy"),
    ("mild", "normal", "Rainy"),
    ("cool", "high", "Rainy"),
]


def predict_weather(temperature, humidity):
    """Predict weather with a categorical Naive Bayes model."""
    conditions = sorted({row[2] for row in TRAINING_DATA})
    total = len(TRAINING_DATA)
    probabilities = {}

    for condition in conditions:
        rows = [row for row in TRAINING_DATA if row[2] == condition]
        probability = len(rows) / total

        
        temp_values = {row[0] for row in TRAINING_DATA}
        humidity_values = {row[1] for row in TRAINING_DATA}
        temperature_count = sum(row[0] == temperature for row in rows)
        humidity_count = sum(row[1] == humidity for row in rows)
        probability *= (temperature_count + 1) / (len(rows) + len(temp_values))
        probability *= (humidity_count + 1) / (len(rows) + len(humidity_values))
        probabilities[condition] = probability

    return probabilities


def main():
    print("Probabilistic Weather Prediction (Naive Bayes)")
    temperature = input("Enter temperature (hot/mild/cool): ").strip().lower()
    humidity = input("Enter humidity (high/normal): ").strip().lower()

    probabilities = predict_weather(temperature, humidity)
    total_probability = sum(probabilities.values())
    normalized = {
        condition: probability / total_probability
        for condition, probability in probabilities.items()
    }
    prediction = max(normalized, key=normalized.get)

    print("\nPrediction:", prediction)
    for condition, probability in normalized.items():
        print(f"{condition}: {probability:.4f}")


if __name__ == "__main__":
    main()
