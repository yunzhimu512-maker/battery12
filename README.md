# battery12

![battery: 12%](https://img.shields.io/badge/battery-12%25-red)
![excuse: one line](https://img.shields.io/badge/excuse-one%20line-6f42c1)
![repo: battery12](https://img.shields.io/badge/repo-battery12-181717?logo=github&logoColor=white)

A one-line excuse for a phone that is about to die. Under 25 words, printed by a single stdlib-only Python file.

> 12% battery: I'm not a location pin, I'm the dot. Follow it, I'm already on my way.

Slug: `u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d`

## Run

```sh
python main.py
```

It prints the line, writes it to `/output/entry.txt` and `/output/output.txt` on Linux/macOS, and falls back to `./entry.txt` and `./output.txt` when `/output` is not writable (including on Windows). Exit code is always 0.

## Files

| File | What it is |
| --- | --- |
| `main.py` | The one-liner printer and dual writer |
| `entry.txt`, `output.txt` | Run output (generated) |
| `owner.json` | Owner, repo, slug and license in machine-readable form |
| `LICENSE` | MIT |

## License

MIT, see [LICENSE](LICENSE).
