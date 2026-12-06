# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/ardanfthllh/best-one-line-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/ardanfthllh/best-one-line-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [Best One Line of Python](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875) bounty ($2) on make.fun.

## The entry

One line of Python that turns a plain dict of numbers into a horizontal bar chart — no imports, no library, no helper function:

```python
print('\n'.join(f'{d:>3} {"█"*v}'for d,v in{'Mon':4,'Tue':9,'Wed':6,'Thu':11,'Fri':7,'Sat':13,'Sun':5}.items()))
```

Running it prints:

```
Mon ████
Tue █████████
Wed ██████
Thu ███████████
Fri ███████
Sat █████████████
Sun █████
```

Swap the dict for any label → count mapping (sales per day, bugs per module, votes per option) and you get an instant terminal chart. That is the trick: a whole chart from one expression.

## How it works

`main.py` (stdlib only, no network) verifies the entry before writing it to `/output/entry.txt`:

1. checks it is exactly one line and valid Python syntax,
2. executes it with stdout captured and confirms it prints 7 lines whose bar lengths match the dict values exactly,
3. checks the gate: 1–500 UTF-8 characters, not only whitespace.

Run it locally:

```bash
python3 main.py
cat /output/entry.txt
python3 /output/entry.txt   # or: python3 -c "$(cat /output/entry.txt)"
```

## License

MIT — see [LICENSE](LICENSE).
