import math

STUDENT_NAME = "CHETAN KANSAL"
STUDENT_USN = "1WA24CS094"

tree = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F", "G"],
    "D": ["L1", "L2"],
    "E": ["L3", "L4"],
    "F": ["L5", "L6"],
    "G": ["L7", "L8"],
}

values = {
    "L1": 10,
    "L2": 9,
    "L3": 14,
    "L4": 18,
    "L5": 5,
    "L6": 4,
    "L7": 50,
    "L8": 3,
}

pruned_branches = []


def alpha_beta(node, alpha, beta, is_max):
  if node in values:
    return values[node], [node]

  children = tree[node]

  if is_max:
    best_val = -math.inf
    best_path = []
    for i, child in enumerate(children):
      val, path = alpha_beta(child, alpha, beta, False)
      if val > best_val:
        best_val = val
        best_path = [node] + path
      alpha = max(alpha, best_val)
      if beta <= alpha:
        for rem in children[i + 1 :]:
          pruned_branches.append((node, rem, alpha, beta))
        break
    return best_val, best_path
  else:
    best_val = math.inf
    best_path = []
    for i, child in enumerate(children):
      val, path = alpha_beta(child, alpha, beta, True)
      if val < best_val:
        best_val = val
        best_path = [node] + path
      beta = min(beta, best_val)
      if beta <= alpha:
        for rem in children[i + 1 :]:
          pruned_branches.append((node, rem, alpha, beta))
        break
    return best_val, best_path


def get_subtree_leaves(node):
  if node in values:
    return [f"{node}({values[node]})"]
  leaves = []
  for child in tree[node]:
    leaves.extend(get_subtree_leaves(child))
  return leaves


def display_results(name, usn):
  root_val, optimal_path = alpha_beta("A", -math.inf, math.inf, True)

  formatted_path = " -> ".join(
      f"{n}({values[n]})" if n in values else n for n in optimal_path
  )

  topic = "Adversarial Search - Alpha-Beta Pruning"
  col1, col2, col3 = "Pruned Edge", "Cutoff Condition", "Pruned Leaf Nodes"

  print("=" * 100)
  print(f"{'NAME':<25} | {'USN':<18} | {'TOPIC':<50}")
  print("-" * 100)
  print(f"{name:<25} | {usn:<18} | {topic:<50}")
  print("=" * 100)
  print(f"Value of Root Node (MAX) : {root_val}")
  print(f"Optimal Path to Root     : {formatted_path}")
  print("-" * 100)
  print(f"{col1:<18} | {col2:<22} | {col3:<50}")
  print("-" * 100)
  for parent, target, alpha, beta in pruned_branches:
    edge = f"{parent} -> {target}"
    cond = f"alpha({alpha}) >= beta({beta})"
    leaves = ", ".join(get_subtree_leaves(target))
    print(f"{edge:<18} | {cond:<22} | {leaves:<50}")
  print("=" * 100)


if __name__ == "__main__":
  display_results(STUDENT_NAME, STUDENT_USN)
