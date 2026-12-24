# Apply Bayesian 

def bayesian_diagnosis(prior, sensitivity, false_positive_rate):
    """Calculate P(disease | positive test) using Bayes' theorem."""
    positive_given_no_disease = false_positive_rate
    positive_given_disease = sensitivity

    numerator = positive_given_disease * prior
    denominator = numerator + positive_given_no_disease * (1 - prior)

    if denominator == 0:
        raise ValueError("The probabilities result in a zero denominator")

    return numerator / denominator


#Example
prior_probability = 0.01       # P(Disease)
sensitivity = 0.95             # P(Positive | Disease)
specificity = 0.90             # P(Negative | No disease)
false_positive_rate = 1 - specificity  # P(Positive | No disease)

posterior = bayesian_diagnosis(
    prior_probability, sensitivity, false_positive_rate
)

print("Prior probability of disease: {:.2%}".format(prior_probability))
print("Test sensitivity: {:.2%}".format(sensitivity))
print("Test specificity: {:.2%}".format(specificity))
print("Probability of disease given a positive test: {:.2%}".format(posterior))

if posterior >= 0.5:
    print("Decision: Disease is more likely than not; further confirmatory testing is recommended.")
else:
    print("Decision: Disease is still unlikely; consider follow-up or additional tests.")
