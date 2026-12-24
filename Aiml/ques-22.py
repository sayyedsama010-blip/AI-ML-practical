
try:

    user_input = input("Enter numerical data separated by commas: ").strip()
    data = [float(value.strip()) for value in (user_input.split(",") if user_input else "10,20,30,40,50".split(","))]

    if not data:
        raise ValueError("No data entered")

    minimum = min(data)
    maximum = max(data)

    if maximum == minimum:
        min_max_scaled = [0.0 for _ in data]
    else:
        min_max_scaled = [(value - minimum) / (maximum - minimum) for value in data]

    mean = sum(data) / len(data)
    variance = sum((value - mean) ** 2 for value in data) / len(data)
    standard_deviation = variance ** 0.5
    standardized = (
        [(value - mean) / standard_deviation for value in data]
        if standard_deviation != 0
        else [0.0 for _ in data]
    )

    print("Original data:", data)
    print("Min-Max scaled data:", [round(value, 4) for value in min_max_scaled])
    print("Standardized data:", [round(value, 4) for value in standardized])
except (ValueError, ZeroDivisionError) as error:
    print("Invalid input:", error)
