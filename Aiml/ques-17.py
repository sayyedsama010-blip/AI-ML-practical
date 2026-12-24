from itertools import product

P_B = {"T": 0.001, "F": 0.999}
P_E = {"T": 0.002, "F": 0.998}

P_A = {
    ("T", "T"): {"T": 0.95, "F": 0.05},
    ("T", "F"): {"T": 0.94, "F": 0.06},
    ("F", "T"): {"T": 0.29, "F": 0.71},
    ("F", "F"): {"T": 0.001, "F": 0.999},
}

P_J = {"T": {"T": 0.90, "F": 0.10}, "F": {"T": 0.05, "F": 0.95}}
P_M = {"T": {"T": 0.70, "F": 0.30}, "F": {"T": 0.01, "F": 0.99}}


STRUCTURE = {
    "Burglary": [],
    "Earthquake": [],
    "Alarm": ["Burglary", "Earthquake"],
    "JohnCalls": ["Alarm"],
    "MaryCalls": ["Alarm"],
}


def joint_probability(state):
    """Return P(state) for a complete assignment such as {'Burglary': 'T', ...}."""
    burglary = state["Burglary"]
    earthquake = state["Earthquake"]
    alarm = state["Alarm"]

    probability = P_B[burglary] * P_E[earthquake]
    probability *= P_A[(burglary, earthquake)][alarm]
    probability *= P_J[state["Alarm"]][state["JohnCalls"]]
    probability *= P_M[state["Alarm"]][state["MaryCalls"]]
    return probability


def all_joint_probabilities():
    """Compute every entry in the joint distribution and verify its sum."""
    nodes = list(STRUCTURE)
    states = {"T", "F"}
    result = {}

    for values in product(("T", "F"), repeat=len(nodes)):
        assignment = dict(zip(nodes, values))
        probability = joint_probability(assignment)
        result[tuple(values)] = probability

    return result


if __name__ == "__main__":
    joints = all_joint_probabilities()
    print("Static structure:")
    for node, parents in STRUCTURE.items():
        print(f"  {node}: parents = {parents}")

    print("\nSelected joint probabilities:")
    nodes = list(STRUCTURE)
    examples = [
        ("T", "F", "T", "T", "T"),
        ("F", "F", "F", "F", "F"),
    ]
    for assignment in examples:
        print(dict(zip(nodes, assignment)), "=", joints[assignment])

    print("\nSum of all joint probabilities:", sum(joints.values()))
