# CAIN-42 fast synthesis engine

Finds short programs from input and output examples. It is a C version of the Python search in [Superorganism V6](https://github.com/cainstudio/cain42-superorganism-v6-maximum-evolution-2026-12-15), and the engine used in [V8](https://github.com/cainstudio/cain42-superorganism-v8-autonomous-scientific-evolution).

- **Same answers as the Python original:** 1,876 searches (solution, operation count, pruning, pool and goal counts) and 127,500 single operator calls compared, 0 differences.
- **Faster:** about 10 times on our 2-CPU machine (1.3 s against 13.5 s for the comparison set).
- **Five small domains:** strings, byte vectors, five-node graph states, integers and 32-bit words.

## Use
Linux on x86-64 with `gcc` and Python 3.10 or newer. No packages.
```
gcc -O2 -march=x86-64-v2 -shared -fPIC -o libengine8.so engine8.c
python3 test_parity.py
python3 example.py
```

## Limits
- Inputs hold at most 8 examples, and vectors at most 31 items.
- A new domain needs its operators added to `engine8.c` and `core8.py`. Run the parity test after any change: it caught a wrong operator number while we were building this.
- Being fast says nothing about being right on your problem. The programs fit the examples given and may still be wrong elsewhere.

The frozen copy used in the V8 experiments is in the V8 repository. `vendor/` holds unmodified V6 and V7 files.

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED · External verification of this repository: open

## External verification of CAIN-42
[Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) signed a paid offline review of 100 public repositories (165 checks, 8 December 2026). [Darla Brown](https://zenodo.org/records/25246277) signed a reproduction of the frozen KSR-81R engine (15 December 2026; raw output not public yet). Neither covered this repository.
