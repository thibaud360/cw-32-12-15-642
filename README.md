# A(32, 12, 15) ≥ 643

A binary constant-weight code with length 32, weight 15 and minimum Hamming distance 12, with **643 codewords**. Equivalently: 643 subsets of size 15 of a 32-element set, any two sharing at most 9 elements.

`code_643.txt` has one codeword per line as a 32-character 0/1 string. `code_642.txt` is an earlier 642-word version.

## Verify

```
python3 verify.py code_643.txt
```

It checks that every line has length 32 and weight 15, that all words are distinct, and that every pair (206,403 pairs) is at distance at least 12.

## Context

- The current record is **646**, by Curtis Doering (sent to Andries Brouwer on 5 December 2026), listed in Brouwer's [table of constant weight codes](https://aeb.win.tue.nl/codes/Andw.html) with the [code file](https://aeb.win.tue.nl/codes/cwc/d12/a32.12.15.646H).
- OpenAI's Dot agent announced 641, then 642, on 6 December 2026 ([report](https://www.tokenpost.com/news/technology/69686)).
- This code was found independently and reaches 643, one more than Dot's announced 642. It is below the 646 record and does not claim a record.

Published 6 December 2026.
