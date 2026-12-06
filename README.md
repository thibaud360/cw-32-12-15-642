# A(32, 12, 15) ≥ 642

A binary constant-weight code with length 32, weight 15 and minimum Hamming distance 12, with **642 codewords**. Equivalently: 642 subsets of size 15 of a 32-element set, any two sharing at most 9 elements.

`code_642.txt` has one codeword per line as a 32-character 0/1 string.

## Verify

```
python3 verify.py code_642.txt
```

It checks that every line has length 32 and weight 15, that all words are distinct, and that every pair (205,761 pairs) is at distance at least 12.

## Context

- Andries Brouwer's [table of constant weight codes](https://aeb.win.tue.nl/codes/Andw.html) listed 640 for A(32,12,15) as of 6 December 2026.
- OpenAI's Dot agent announced 641, then 642, on 6 December 2026 ([report](https://www.tokenpost.com/news/technology/69686)). As of that report, the 642 code itself had not been published.
- This code was found independently and also reaches 642. It ties that announced result; it does not claim a new record over it.

Published 6 December 2026.
