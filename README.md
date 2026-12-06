# x-post-kit

[![CI](https://github.com/mm783025781-rgb/x-post-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/mm783025781-rgb/x-post-kit/actions/workflows/ci.yml)
![python](https://img.shields.io/badge/python-3.10%2B-blue) ![license](https://img.shields.io/badge/license-MIT-green)

Small, dependency-free tools for writing posts that fit X's **weighted** 280 limit, built for bilingual (中文 / English) market posts.

Most counters get Chinese wrong: X counts each CJK character and most emoji as **2**, and every URL as **23**. Blank lines count too. `x-post-kit` follows the twitter-text v3 weighting so the number you see is the number X sees.

## Install

```bash
pip install git+https://github.com/mm783025781-rgb/x-post-kit
```

## Use

```bash
echo "比特币跌破已实现价格 $BTC" | xpk count      # 25/280
xpk lint draft.txt                               # pre-publish checks
xpk tg chart.png "draft for review"              # send image to your own Telegram
```

```python
from xpostkit import weighted_length, lint

weighted_length("BTC 跌了 🚀")      # 11
for issue in lint(open("draft.txt").read()):
    print(issue)
```

## Lint rules

| code | level | what it catches |
|---|---|---|
| `too-long` | error | over the weighted limit, with how much to cut |
| `ambiguous-cashtag` | warn | `$GOLD`, `$SILVER`, `$OIL` are stock tickers, not the commodity |
| `cashtag-spam` | warn | more than two cashtags |
| `extra-blank-lines` | warn | triple newlines that waste characters |
| `unsourced-claim` | warn | "reportedly" with no named source |
| `no-number` | info | market post without a hard number |
| `generic-cta` | info | ends on "Thoughts?" instead of a real question |

## Telegram

`xpk tg` reads `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` from the environment. Images go to your own chat for review before anything is posted.

## Develop

```bash
pip install -e ".[dev]"
pytest -q && ruff check .
```

MIT licensed.
