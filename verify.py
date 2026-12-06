"""Check that a file is a binary constant-weight code with n=32, w=15, d>=12.

Usage: python3 verify.py code_642.txt
"""
import itertools
import sys

N, W, D = 32, 15, 12

words = [line.strip() for line in open(sys.argv[1]) if line.strip()]
assert all(len(x) == N and set(x) <= {"0", "1"} for x in words), "bad line format"
assert all(x.count("1") == W for x in words), "a word does not have weight 15"
values = [int(x, 2) for x in words]
assert len(set(values)) == len(values), "duplicate words"

min_dist = min(bin(a ^ b).count("1") for a, b in itertools.combinations(values, 2))
assert min_dist >= D, f"minimum distance {min_dist} < {D}"

print(f"VALID: {len(values)} words, n={N}, w={W}, minimum distance {min_dist}")
