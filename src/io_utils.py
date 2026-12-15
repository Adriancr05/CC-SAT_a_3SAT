"""Reading, validating and writing CNF instances stored as JSON."""
 
import json
import os
import sys
 
 
def _is_integer(value):
    # In Python, True and False are also integers, so they are excluded explicitly.
    return isinstance(value, int) and not isinstance(value, bool)
 
 
def validate_instance(data):
    """Check that `data` is a well-formed CNF instance.
 
    Raises:
        ValueError: with a message describing the first problem found.
    """
    if not isinstance(data, dict):
        raise ValueError("the JSON content must be an object")
 
    for key in ("num_vars", "clauses"):
        if key not in data:
            raise ValueError(f"missing field '{key}'")
 
    num_vars = data["num_vars"]
    clauses = data["clauses"]
 
    if not _is_integer(num_vars) or num_vars < 0:
        raise ValueError("'num_vars' must be a non-negative integer")
    if not isinstance(clauses, list):
        raise ValueError("'clauses' must be a list")
 
    for number, clause in enumerate(clauses, start=1):
        if not isinstance(clause, list) or len(clause) == 0:
            raise ValueError(f"clause {number} must be a non-empty list")
        for literal in clause:
            if not _is_integer(literal) or literal == 0:
                raise ValueError(f"clause {number} contains an invalid literal: {literal!r}")
            if abs(literal) > num_vars:
                raise ValueError(
                    f"clause {number} uses literal {literal}, but num_vars is {num_vars}"
                )
 
 
def load_instance(path):
    """Read a SAT instance from a JSON file and validate it.
 
    Raises:
        OSError: if the file cannot be read.
        ValueError: if the content is not valid JSON or not a valid instance.
    """
    with open(path, encoding="utf-8") as file:
        try:
            data = json.load(file)
        except json.JSONDecodeError as error:
            raise ValueError(f"not valid JSON ({error})") from error
 
    validate_instance(data)
    return {"num_vars": data["num_vars"], "clauses": data["clauses"]}
 
 
def format_instance(instance):
    """Serialize an instance as JSON text with one clause per line."""
    clauses = instance["clauses"]
    if clauses:
        lines = ",\n".join(f"    {json.dumps(clause)}" for clause in clauses)
        clauses_text = f"[\n{lines}\n  ]"
    else:
        clauses_text = "[]"
    return f'{{\n  "num_vars": {instance["num_vars"]},\n  "clauses": {clauses_text}\n}}\n'
 
 
def save_instance(instance, path=None):
    """Write an instance as JSON to `path`, or to standard output if `path` is None.
 
    Raises:
        OSError: if the file cannot be written.
    """
    text = format_instance(instance)
 
    if path is None:
        sys.stdout.write(text)
        return
 
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        file.write(text)
 
