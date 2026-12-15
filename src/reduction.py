"""Polynomial-time reduction SAT <=p 3-SAT.
 
Each clause is rewritten independently according to its size k. Every `y`
below is a fresh variable that appears nowhere else in the formula.
 
    k = 1 : (l1)  ->  (l1 v y1 v y2) (l1 v -y1 v y2) (l1 v y1 v -y2) (l1 v -y1 v -y2)
    k = 2 : (l1 v l2)  ->  (l1 v l2 v y1) (l1 v l2 v -y1)
    k = 3 : unchanged
    k > 3 : (l1 v l2 v ... v lk)  ->
            (l1 v l2 v y1) (-y1 v l3 v y2) ... (-y(k-3) v l(k-1) v lk)
 
The output formula is satisfiable if and only if the input formula is.
The running time and the output size are linear in the input size.
"""
 
 
def reduce_sat_to_3sat(instance):
    """Reduce a SAT (CNF) instance to an equisatisfiable 3-SAT instance.
 
    Args:
        instance: {"num_vars": int, "clauses": [[int, ...], ...]} with DIMACS literals.
 
    Returns:
        A new instance in the same format where every clause has exactly 3 literals.
        Variables numbered above the original `num_vars` were added by the reduction.
 
    Raises:
        ValueError: if the instance contains an empty clause.
    """
    last_var = instance["num_vars"]  # highest variable number in use so far
    result = []
 
    for clause in instance["clauses"]:
        size = len(clause)
 
        if size == 0:
            raise ValueError("empty clauses are not supported")
 
        elif size == 1:
            l1 = clause[0]
            y1 = last_var + 1
            y2 = last_var + 2
            last_var += 2
            result.append([l1, y1, y2])
            result.append([l1, -y1, y2])
            result.append([l1, y1, -y2])
            result.append([l1, -y1, -y2])
 
        elif size == 2:
            l1, l2 = clause
            y1 = last_var + 1
            last_var += 1
            result.append([l1, l2, y1])
            result.append([l1, l2, -y1])
 
        elif size == 3:
            result.append(list(clause))
 
        else:
            # A chain of (size - 2) clauses linked by (size - 3) new variables.
            last_var += 1
            y_prev = last_var
            result.append([clause[0], clause[1], y_prev])
 
            for literal in clause[2:-2]:  # the middle literals
                last_var += 1
                y_next = last_var
                result.append([-y_prev, literal, y_next])
                y_prev = y_next
 
            result.append([-y_prev, clause[-2], clause[-1]])
 
    return {"num_vars": last_var, "clauses": result}
 
