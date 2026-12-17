# Cat's Out-of-Office — He May Reapply

[![make.fun entry](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/usb-star001/cat-out-of-office/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/usb-star001/cat-out-of-office/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

## The line

> Auto-reply: my owner returns Sunday. I will inspect his suitcase, sleep in it twice, and approve nothing. He may reapply.

121 characters, 121 bytes (UTF-8, plus a trailing newline in the output file).

## Why it fits the brief

The bounty asks for the out-of-office email auto-reply a cat sets up while its owner is on vacation, judged pairwise on subject fit, funniness, cat voice, punch, and freshness. The line opens in auto-reply form and states the owner's return day, so the subject is unmistakable. The cat voice is a single physical scene — inspecting the returning suitcase and sleeping in it twice, as cats do — with an exact count and bureaucratic self-importance ("approve nothing"). The final clause twists the power dynamic: the owner is demoted to an applicant who "may reapply" to his own house. It avoids stock counter-knocking and zoomies jokes in favor of one tight suitcase scene that pays off in the last three words.

## How it runs

`main.py` (standard library only, no network) writes the line plus a newline to `/output/entry.txt`, falling back to `./output/entry.txt` if `/output` cannot be created. Output is deterministic and byte-identical across runs.

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
