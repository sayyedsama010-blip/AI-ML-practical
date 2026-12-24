
def disease_diagnosis():
    print("\nRule-Based Disease Diagnosis (IF-THEN Rules)")
    print("Enter 1 if a symptom is present and 0 if absent.")

    fever = input("Fever: ").strip()
    cough = input("Cough: ").strip()
    headache = input("Headache: ").strip()
    runny_nose = input("Runny nose: ").strip()

    symptoms = {
        "fever": fever == "1",
        "cough": cough == "1",
        "headache": headache == "1",
        "runny nose": runny_nose == "1",
    }

    diagnoses = []

# IF-THEN diagnosis rules
    if symptoms["fever"] and symptoms["cough"]:
        diagnoses.append("Flu")
    if symptoms["fever"] and symptoms["headache"]:
        diagnoses.append("Viral fever")
    if symptoms["runny nose"] and symptoms["cough"]:
        diagnoses.append("Common cold")
    if symptoms["fever"] and symptoms["headache"] and symptoms["runny nose"]:
        diagnoses.append("Allergy or sinus infection")

    if diagnoses:
        print("Possible diagnosis:")
        for diagnosis in diagnoses:
            print("-", diagnosis)
    else:
        print("No disease matched the entered symptoms.")


def blocks_world():
    print("\nClassic AI Blocks World")
    print("Enter blocks separated by commas (for example: A,B,C).")
    blocks = [block.strip() for block in input("Blocks: ").split(",") if block.strip()]

    if not blocks or len(set(blocks)) != len(blocks):
        print("Invalid block list: blocks must be non-empty and unique.")
        return

    
    on = {}
    print("Enter the block below each block. Enter TABLE if it is on the table.")
    for block in blocks:
        below = input(f"Below {block}: ").strip()
        if below.upper() == "TABLE":
            on[block] = None
        else:
            on[block] = below

   
    print("\nState representation:")
    for block, below in on.items():
        print(f"on({block}, {below if below is not None else 'table'})")

    
    supported_blocks = {below for below in on.values() if below is not None}
    clear = [block for block in blocks if block not in supported_blocks]

    
    errors = []
    for block, below in on.items():
        if below is not None and below not in blocks:
            errors.append(f"on({block}, {below}): {below} is not in the block list")
        if below == block:
            errors.append(f"on({block}, {block}): a block cannot support itself")

  
    def cycle_from(start):
        visited = set()
        current = start
        while current in on and on[current] is not None:
            if current in visited:
                return True
            visited.add(current)
            current = on[current]
        return False

    if any(cycle_from(block) for block in blocks):
        errors.append("The on relations contain a cycle")

    if len(errors) == 0:
        print("\nClear blocks:", ", ".join(clear))
        for block in clear:
            print(f"clear({block})")
        print("Table blocks:", ", ".join(block for block in blocks if on[block] is None))

        print("Valid stacking state.")
    else:
        print("\nInvalid stacking state:")
        for error in errors:
            print("-", error)


def main():
    print("Question 28")
    print("1. Rule-based disease diagnosis")
    print("2. Blocks World state representation and validation")
    choice = input("Choose 1 or 2: ").strip()

    if choice == "1":
        disease_diagnosis()
    elif choice == "2":
        blocks_world()
    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()
