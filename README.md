# battery12

![battery12 badge](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d.svg)
![battery12 rank](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/yunzhimu512-maker/battery12/rank.svg)
![battery12 reward](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/yunzhimu512-maker/battery12/reward.svg)

A one-line excuse for a phone that is about to die. Under 25 words, printed by a single stdlib-only Python file.

> 12% battery: I'm not a location pin, I'm the dot. Follow it, I'm already on my way.

Slug: `u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d`

## Run

```sh
python main.py
```

It prints the line, writes it to `/output/entry.txt` and `/output/output.txt` on Linux/macOS, and falls back to `./output/entry.txt` and `./output/output.txt` when `/output` is not writable (including on Windows). Exit code is always 0.

## Files

| File | What it is |
| --- | --- |
| `main.py` | The one-liner printer and dual writer |
| `output/entry.txt`, `output/output.txt` | Committed run output |
| `owner.json` | Owner, repo, slug and license in machine-readable form |
| `LICENSE` | MIT |

## License

MIT, see [LICENSE](LICENSE).
