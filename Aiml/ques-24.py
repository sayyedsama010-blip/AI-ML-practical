
def predict_viral_infection(fever, cough, covid_test="Not Available", blood_test="Pending"):
    """Predict viral infection likelihood from patient symptoms."""
    fever = fever.lower() == "yes"
    cough = cough.lower() == "yes"
    covid_test = covid_test.lower()
    blood_test = blood_test.lower()

    probability = 0.15

   
    if fever:
        probability += 0.25
    if cough:
        probability += 0.20
    if fever and cough:
        probability += 0.15

    
    if covid_test in ("positive", "yes"):
        probability += 0.35
    elif covid_test in ("negative", "no"):
        probability -= 0.20

    if "available" not in blood_test and blood_test not in ("normal", "abnormal"):
  
        pass
    elif "abnormal" in blood_test:
        probability += 0.10

    probability = max(0.0, min(1.0, probability))

    if probability >= 0.70:
        diagnosis = "High likelihood of viral infection"
    elif probability >= 0.40:
        diagnosis = "Possible viral infection"
    else:
        diagnosis = "Low likelihood of viral infection"

    return probability, diagnosis


if __name__ == "__main__":
   
    fever = input("Fever (Yes/No): ").strip()
    cough = input("Cough (Yes/No): ").strip()
    covid_test = input("COVID-Test Result (Positive/Negative/Not Available): ").strip()
    blood_test = input("Blood Test Report (Normal/Abnormal/Pending): ").strip()

    probability, diagnosis = predict_viral_infection(
        fever, cough, covid_test or "Not Available", blood_test or "Pending"
    )
    print(f"Likelihood: {probability:.0%}")
    print(f"Assessment: {diagnosis}")
