import itertools

STUDENT_NAME = "CHETAN KANSAL"
STUDENT_USN = "1WA24CS094"


def is_var(term):
  return isinstance(term, str) and term.islower()


def substitute(term, subst):
  if isinstance(term, str):
    while term in subst:
      term = subst[term]
    return term
  elif isinstance(term, tuple):
    return tuple(substitute(t, subst) for t in term)
  return term


def apply_subst_literal(lit, subst):
  neg, pred, args = lit
  return (neg, pred, tuple(substitute(a, subst) for a in args))


def occurs_check(var, term, subst):
  term = substitute(term, subst)
  if var == term:
    return True
  if isinstance(term, tuple):
    return any(occurs_check(var, t, subst) for t in term)
  return False


def unify_terms(t1, t2, subst=None):
  if subst is None:
    subst = {}
  t1 = substitute(t1, subst)
  t2 = substitute(t2, subst)

  if t1 == t2:
    return subst
  if is_var(t1):
    if occurs_check(t1, t2, subst):
      return None
    new_subst = subst.copy()
    new_subst[t1] = t2
    return new_subst
  if is_var(t2):
    if occurs_check(t2, t1, subst):
      return None
    new_subst = subst.copy()
    new_subst[t2] = t1
    return new_subst
  if isinstance(t1, tuple) and isinstance(t2, tuple) and len(t1) == len(t2):
    for a, b in zip(t1, t2):
      subst = unify_terms(a, b, subst)
      if subst is None:
        return None
    return subst
  return None


def unify_literals(l1, l2):
  neg1, pred1, args1 = l1
  neg2, pred2, args2 = l2
  if neg1 == neg2 or pred1 != pred2 or len(args1) != len(args2):
    return None
  return unify_terms(args1, args2, {})


def rename_term(term, mapping, counter):
  if is_var(term):
    if term not in mapping:
      mapping[term] = f"{term}_{counter[0]}"
      counter[0] += 1
    return mapping[term]
  if isinstance(term, tuple):
    return tuple(rename_term(t, mapping, counter) for t in term)
  return term


def standardize_clause(clause, counter):
  mapping = {}
  new_lits = set()
  for neg, pred, args in clause:
    new_args = tuple(rename_term(arg, mapping, counter) for arg in args)
    new_lits.add((neg, pred, new_args))
  return frozenset(new_lits)


def format_literal(lit):
  neg, pred, args = lit
  prefix = "~" if neg else ""
  return f"{prefix}{pred}({', '.join(args)})"


def format_clause(clause):
  if not clause:
    return "{ } (Empty)"
  return " v ".join(sorted(format_literal(l) for l in clause))


def resolve(c1, c2, counter):
  c1_std = standardize_clause(c1, counter)
  c2_std = standardize_clause(c2, counter)
  resolvents = []

  for l1 in c1_std:
    for l2 in c2_std:
      mgu = unify_literals(l1, l2)
      if mgu is not None:
        rem1 = {apply_subst_literal(x, mgu) for x in c1_std if x != l1}
        rem2 = {apply_subst_literal(x, mgu) for x in c2_std if x != l2}
        resolvents.append((frozenset(rem1 | rem2), mgu))
  return resolvents


def fol_resolution_with_trace(clauses, name, usn, max_steps=2000):
  kb = list(clauses)
  seen = set(clauses)
  parents = {}
  counter = [1]

  steps = 0
  while steps < max_steps:
    new_items = []
    for c1, c2 in itertools.combinations(kb, 2):
      steps += 1
      if steps > max_steps:
        break
      for res, mgu in resolve(c1, c2, counter):
        if res not in seen:
          seen.add(res)
          parents[res] = (c1, c2, mgu)
          new_items.append(res)
          if len(res) == 0:
            print_proof(res, parents, name, usn)
            return True
    if not new_items:
      return False
    kb.extend(new_items)
  return False


def print_proof(empty_clause, parents, name, usn):
  steps = []

  def trace(clause):
    if clause in parents:
      c1, c2, mgu = parents[clause]
      trace(c1)
      trace(c2)
      steps.append((c1, c2, mgu, clause))

  trace(empty_clause)

  topic = "Proof by Resolution in First-Order Logic (FOL)"
  print("=" * 115)
  print(f"{'NAME':<25} | {'USN':<18} | {'TOPIC':<65}")
  print("-" * 115)
  print(f"{name:<25} | {usn:<18} | {topic:<65}")
  print("=" * 115)

  print(
      f"{'Step':<5} | {'Clause 1':<32} | {'Clause 2':<32} | {'Resolvent':<35}"
  )
  print("-" * 115)
  for idx, (c1, c2, mgu, res) in enumerate(steps, 1):
    print(
        f"{idx:<5} | {format_clause(c1):<32} | {format_clause(c2):<32} |"
        f" {format_clause(res):<35}"
    )
  print("=" * 115)
  print(f"Result: {{ }} -> Hence proved. (Verified by {name} - {usn})")


clauses = [
    frozenset({(True, "food", ("x",)), (False, "likes", ("John", "x"))}),
    frozenset({(False, "food", ("Apple",))}),
    frozenset({(False, "food", ("Vegetables",))}),
    frozenset({
        (True, "eats", ("y", "z")),
        (False, "killed", ("y",)),
        (False, "food", ("z",)),
    }),
    frozenset({(False, "eats", ("Anil", "Peanuts"))}),
    frozenset({(False, "alive", ("Anil",))}),
    frozenset(
        {(True, "eats", ("Anil", "w")), (False, "eats", ("Harry", "w"))}
    ),
    frozenset({(False, "killed", ("g",)), (False, "alive", ("g",))}),
    frozenset({(True, "alive", ("k",)), (True, "killed", ("k",))}),
    frozenset({(True, "likes", ("John", "Peanuts"))}),
]

if __name__ == "__main__":
  fol_resolution_with_trace(clauses, STUDENT_NAME, STUDENT_USN)
