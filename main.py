#!/usr/bin/env python3

# Universidad de La Laguna ULL
# Degree: Computer Engineering
# Signature: Computational Complexity
# Practice 04: Polynomial Reduction
# Authors: Adrián Castro Rodríguez, 
#          Cristhian Adoney Cruz Delgado, 
#          Michelangelo Da Cruz Bochicchio and 
#          Samuel Montoya Díaz
# Emails: alu0101649931@ull.edu.es, 
#         alu0101648293@ull.edu.es,
#         alu0101651217@ull.edu.es and 
#         alu0101564395@ull.edu.es

"""Entry point of the SAT -> 3-SAT reduction tool.
 
Pipeline:
    1. Read a SAT instance (CNF formula) from a JSON file.
    2. Reduce it to an equivalent 3-SAT instance.
    3. Write the resulting instance as JSON (file or standard output).
 
Usage:
    python main.py <input_file> [-o <output_file>]
"""
 
import argparse
import sys
 
from src.io_utils import load_instance, save_instance
from src.reduction import reduce_sat_to_3sat
 
 
def main():
    # Command-line arguments.
    parser = argparse.ArgumentParser(
        description="Reduce a SAT instance (CNF, JSON) to an equivalent 3-SAT instance."
    )
    parser.add_argument("input_file", help="Path to the input SAT instance (JSON).")
    parser.add_argument(
        "-o",
        "--output",
        default=None,
        help="Path of the output 3-SAT instance. If omitted, it is printed to standard output.",
    )
    args = parser.parse_args()
 
    # Step 1: read the SAT instance.
    try:
        original = load_instance(args.input_file)
    except (OSError, ValueError) as error:
        print(f"Error reading '{args.input_file}': {error}", file=sys.stderr)
        return 1
 
    # Step 2: apply the reduction.
    reduced = reduce_sat_to_3sat(original)
 
    # Status messages go to stderr, so stdout only contains the JSON result.
    print(
        f"[reduce] {len(original['clauses'])} clauses / {original['num_vars']} variables "
        f"-> {len(reduced['clauses'])} clauses / {reduced['num_vars']} variables",
        file=sys.stderr,
    )
 
    # Step 3: write the resulting 3-SAT instance.
    try:
        save_instance(reduced, args.output)
    except OSError as error:
        print(f"Error writing output: {error}", file=sys.stderr)
        return 1
 
    if args.output is not None:
        print(f"[write] Saved {args.output}", file=sys.stderr)
 
    return 0
 
 
if __name__ == "__main__":
    sys.exit(main())
 
