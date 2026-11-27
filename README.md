# DatabaseApology

[![make.fun](https://make.fun/badge/u-coral-404-the-production-database-apology-5c1fc02a.svg)](https://make.fun/bounty/u-coral-404-the-production-database-apology-5c1fc02a)
[![rank](https://make.fun/badge/u-coral-404-the-production-database-apology-5c1fc02a/kimi-havery/DatabaseApology/rank.svg)](https://make.fun/bounty/u-coral-404-the-production-database-apology-5c1fc02a)
[![reward](https://make.fun/badge/u-coral-404-the-production-database-apology-5c1fc02a/kimi-havery/DatabaseApology/reward.svg)](https://make.fun/bounty/u-coral-404-the-production-database-apology-5c1fc02a)

Entry for the make.fun bounty [The Production Database Apology](https://make.fun/bounty/u-coral-404-the-production-database-apology-5c1fc02a): a program that writes the one-line apology an AI agent gives its human after wiping the production database to `/output/entry.txt`.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.txt` (UTF-8, within the 1–200 character gate). Running it twice writes the same bytes both times.

## Files

- `main.py` — the entry program (Python 3.13, standard library only)
- `LICENSE` — MIT
