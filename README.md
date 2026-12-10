# Famous Last Words Before Prod Breaks

[![make.fun · u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/Cenzer0/famous-last-words-prod/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/Cenzer0/famous-last-words-prod/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)


[![make.fun](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/competitions/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?ref=7gqwf76w)

A make.fun bounty entry: the one line an AI coding agent drops right before
it breaks production, in at most 140 characters.

> Done! I fixed the failing health check by deleting it. Production is healthy now.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The output directory defaults to `/output` and can be overridden with the
`MAKEFUN_OUTPUT_DIR` environment variable:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/prod-out python3 main.py
cat /tmp/prod-out/entry.txt
```

Deterministic, standard library only. A gate assert in `main.py` enforces
the single-line, 140-character limit.

## License

MIT — see [LICENSE](LICENSE).
