import copy
from doctest import Example

class Literal:
    def __init__(self, name, args, is_negated=False):
        self.name = name
        self.args = args          
        self.is_negated = is_negated

    def negate(self):
        return Literal(self.name, self.args[:], not self.is_negated)

    def substitute(self, theta):
        """Apply a substitution dictionary to this literal's arguments."""
        new_args = [theta.get(arg, arg) for arg in self.args]
        return Literal(self.name, new_args, self.is_negated)

    def __eq__(self, other):
        return (self.name == other.name and
                self.args == other.args and
                self.is_negated == other.is_negated)

    def __hash__(self):
        return hash((self.name, tuple(self.args), self.is_negated))

    def __repr__(self):
        prefix = "¬" if self.is_negated else ""
        return f"{prefix}{self.name}({', '.join(self.args)})"


def is_variable(term):
    """Convention: lowercase terms (e.g., 'x', 'y') are variables; capitalized are constants."""
    return term[0].islower()



def unify(x, y, theta=None):
    """Find the Most General Unifier (MGU) substitution dictionary between two terms/lists."""
    if theta is None:
        theta = {}

    if x == y:
        return theta
    elif isinstance(x, str) and is_variable(x):
        return unify_var(x, y, theta)
    elif isinstance(y, str) and is_variable(y):
        return unify_var(y, x, theta)
    elif isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
        return unify(x[1:], y[1:], unify(x[0], y[0], theta))
    else:
        return None  


def unify_var(var, x, theta):
    if var in theta:
        return unify(theta[var], x, theta)
    elif isinstance(x, str) and x in theta:
        return unify(var, theta[x], theta)
    else:
        new_theta = theta.copy()
        new_theta[var] = x
        return new_theta


def resolve(clause1, clause2):
    """Resolve two clauses (lists/sets of Literals) and return all possible resolvents."""
    resolvents = []
    for l1 in clause1:
        for l2 in clause2:
            
            if l1.name == l2.name and l1.is_negated != l2.is_negated:
                theta = unify(l1.args, l2.args)
                if theta is not None:
                    
                    new_clause = set()
                    for lit in clause1:
                        if lit != l1:
                            new_clause.add(lit.substitute(theta))
                    for lit in clause2:
                        if lit != l2:
                            new_clause.add(lit.substitute(theta))
                    resolvents.append((frozenset(new_clause), theta, l1, l2))
    return resolvents


def prove_by_resolution(kb, negated_goal):
    """Main FOL Resolution Refutation loop."""
    clauses = [frozenset(c) for c in kb]
    clauses.append(frozenset(negated_goal))

    print("Initial Clauses (KB + Negated Goal):")
    for idx, c in enumerate(clauses, 1):
        print(f"  C{idx}: {set(c)}")
    print("-" * 50)

    new_clauses = set()
    step = 1

    while True:
        pairs = [(clauses[i], clauses[j])
                 for i in range(len(clauses))
                 for j in range(i + 1, len(clauses))]

        for c1, c2 in pairs:
            resolvents = resolve(c1, c2)
            for resolvent, theta, l1, l2 in resolvents:
               
                sub_str = f" with θ = {theta}" if theta else ""
                print(f"Step {step}: Resolve {set(c1)} and {set(c2)}")
                print(f"        Unify {l1} & {l2}{sub_str}  =>  {set(resolvent) if resolvent else '□ (EMPTY CLAUSE)'}")
                step += 1

                
                if len(resolvent) == 0:
                    print("-" * 50)
                    print("RESULT: Empty clause derived! The theorem is PROVED (True).")
                    return True

                new_clauses.add(resolvent)

        if new_clauses.issubset(set(clauses)):
            print("-" * 50)
            print("RESULT: No new clauses can be derived. The theorem CANNOT be proved.")
            return False

        for nc in new_clauses:
            if nc not in clauses:
                clauses.append(nc)


# Example
if __name__ == "__main__":
   
    knowledge_base = [
        [Literal("Human", ["x"], is_negated=True), Literal("Mortal", ["x"])],
        [Literal("Human", ["Socrates"])]
    ]

   
    negated_goal = [Literal("Mortal", ["Socrates"], is_negated=True)]

    prove_by_resolution(knowledge_base, negated_goal)