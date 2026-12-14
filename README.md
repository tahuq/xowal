# xowal

xowal exists because collate order on locale identifiers kept going wrong in our scripts.

Collate order checks for locale identifiers (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)
- [Releases](https://github.com/tahuq/xowal/releases)
- [Wiki](https://github.com/tahuq/xowal/wiki)

## The problem

Edge cases drive this project. Example one: fallback chains decide what a user sees when a translation is missing. Example two: number formatting swaps comma and period between locales.

## Setup

```sh
pip install git+https://github.com/tahuq/xowal
```

Zero dependencies; requires Python 3.10 or newer.

## Quick start

```sh
python -m xowal sample.locale
```

From code:

```python
from main import run

code = run(["--apply", "sample.locale"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## Command-line options

| Option | Effect |
|---|---|
| `--no-output` | only the exit status matters |
| `--from-stdin` | take input on standard input |
| `--stop` | halt after the first failing check |
| `--first N` | check only the first N locales |
| `--json` | emit a JSON array of findings |

## Checks

- Script subtags like zh-Hant matter more than region for Chinese.
- Plural rules vary: some languages have six plural forms.
- BCP 47 tags use hyphens while POSIX locales use underscores.
- Sorting order depends on locale, not on code point order.

## Common questions

**Same input, same output?**
Yes, byte for byte.

**CI friendly?**
Yes; exit status plus optional JSON.


## Not supported

Regional variants are recognised but not normalised.

## Reporting issues

Please paste the exact input; most bugs are edge cases.

## Reference

Fallback chains decide what a user sees when a translation is missing. Number formatting swaps comma and period between locales. Script subtags like zh-Hant matter more than region for Chinese. Plural rules vary: some languages have six plural forms. BCP 47 tags use hyphens while POSIX locales use underscores. Sorting order depends on locale, not on code point order.

## Example run

```
[OK] xowal locale=1 fallback chains decide what a user sees when a translation i
[WARN] xowal locale=2 number formatting swaps comma and period between locales
[OK] xowal locale=3 script subtags like zh-Hant matter more than region for Chin
[FIXABLE] xowal locale=4 plural rules vary: some languages have six plural forms
[FIXABLE] xowal locale=5 BCP 47 tags use hyphens while POSIX locales use underscores
[WARN] xowal locale=6 sorting order depends on locale, not on code point order
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Results on stdout, errors on stderr. Everything is a command-line option. Unclear input is flagged rather than interpreted.

## Releases

- No release yet.
