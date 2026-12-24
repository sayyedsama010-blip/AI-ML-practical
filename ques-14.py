
rules = [
    (["has_feathers", "lays_eggs"], "bird"),
    (["bird", "flies"], "can_fly"),
]


def forward_chain(facts):
    """Derive facts by repeatedly applying rules whose premises are known."""
    known = set(facts)
    added = True

    while added:
        added = False
        for premises, conclusion in rules:
            if all(p in known for p in premises) and conclusion not in known:
                print(f"Rule {premises} -> {conclusion} fired")
                known.add(conclusion)
                added = True

    return known


def backward_chain(goal, facts):
    """Check whether goal can be proved from facts using rules."""
    facts = set(facts)

    def prove(current):
        if current in facts:
            print(f"Known fact: {current}")
            return True

        for premises, conclusion in rules:
            if conclusion == current:
                print(f"To prove {current}, prove {premises}")
                if all(prove(p) for p in premises):
                    return True
        return False

    return prove(goal)


# Semantic network: 
semantic_network = [
    ("Tweety", "is_a", "bird"),
    ("bird", "has_property", "lays_eggs"),
    ("bird", "can", "fly"),
]


def infer_with_forward_chaining(network):
    """Use forward chaining to infer facts from semantic-network relations."""
    inferred = set((subject, relation, obj) for subject, relation, obj in network)

    for subject, relation, obj in list(inferred):
        if relation == "is_a":
            for parent, parent_relation, value in list(inferred):
                if parent == obj:
                    candidate = (subject, parent_relation, value)
                    if candidate not in inferred:
                        inferred.add(candidate)
                        print(f"Inferred: {subject} -[{parent_relation}]-> {value}")

    return inferred


if __name__ == "__main__":
    initial_facts = ["has_feathers", "lays_eggs", "flies"]

    print("Forward chaining:")
    result = forward_chain(initial_facts)
    print("Derived facts:", ", ".join(sorted(result)))

    print("\nBackward chaining:")
    print("can_fly proved:", backward_chain("can_fly", initial_facts))

    print("\nSemantic network:")
    for fact in semantic_network:
        print(f"{fact[0]} -[{fact[1]}]-> {fact[2]}")

    print("\nSemantic network forward chaining:")
    inferred = infer_with_forward_chaining(semantic_network)
    print("Final network:")
    for subject, relation, obj in sorted(inferred):
        print(f"{subject} -[{relation}]-> {obj}")
