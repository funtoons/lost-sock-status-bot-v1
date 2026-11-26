# Lost Sock Status Bot

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce/funtoons/lost-sock-status-bot-v1/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce/funtoons/lost-sock-status-bot-v1/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce)

A tiny deterministic program for the make.fun bounty
**Funniest Lost Sock Status Update**. It writes one status update,
in the voice of a lost sock, to `/output/entry.txt`.

## The entry

> The washing machine keeps one sock from every load as rent. I wasn't lost. I was collected.

91 characters, one line, no more, no less.

## Run

```sh
python3 main.py
```

That writes the entry to `/output/entry.txt`. The program uses only
the Python standard library, makes no network requests, uses no
randomness and no clock, so two runs produce byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
