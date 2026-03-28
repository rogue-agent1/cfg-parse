#!/usr/bin/env python3
"""Context-free grammar parser using CYK algorithm."""
import sys, json

def to_cnf(rules):
    """Simple CNF conversion for rules already close to CNF."""
    cnf = {}
    for lhs, prods in rules.items():
        cnf[lhs] = []
        for prod in prods:
            symbols = prod.split()
            cnf[lhs].append(symbols)
    return cnf

def cyk(grammar, start, sentence):
    words = sentence.split()
    n = len(words)
    table = [[set() for _ in range(n)] for _ in range(n)]
    # Fill diagonal (terminals)
    for i, w in enumerate(words):
        for lhs, prods in grammar.items():
            for prod in prods:
                if len(prod) == 1 and prod[0] == w:
                    table[i][i].add(lhs)
    # Fill rest
    for length in range(2, n+1):
        for i in range(n - length + 1):
            j = i + length - 1
            for k in range(i, j):
                for lhs, prods in grammar.items():
                    for prod in prods:
                        if len(prod) == 2:
                            if prod[0] in table[i][k] and prod[1] in table[k+1][j]:
                                table[i][j].add(lhs)
    return start in table[0][n-1], table

# Example grammar for simple math expressions
MATH = {
    'S': [['S', 'P', 'S'], ['N']],
    'P': [['+'], ['-'], ['*']],
    'N': [['0'],['1'],['2'],['3'],['4'],['5'],['6'],['7'],['8'],['9'],['x'],['y']],
}

if __name__ == '__main__':
    if '--demo' in sys.argv:
        sent = sys.argv[2] if len(sys.argv) > 2 else '1 + 2 * 3'
        ok, table = cyk(MATH, 'S', sent)
        print(f"Grammar: simple math")
        print(f"Input: '{sent}'")
        print(f"Result: {'ACCEPTED' if ok else 'REJECTED'}")
    elif len(sys.argv) > 2:
        grammar = json.load(open(sys.argv[1]))
        sent = ' '.join(sys.argv[2:])
        start = grammar.pop('_start', 'S')
        ok, _ = cyk(grammar, start, sent)
        print(f"{'ACCEPTED' if ok else 'REJECTED'}")
    else:
        print("Usage: cfg_parse.py <grammar.json> <sentence>")
        print("       cfg_parse.py --demo '1 + 2 * 3'")
