import os

LINE = "12%, two-minute warning: not a location pin, just the dot, already on my way."

for d in ("/output", "output") if os.name == "posix" else ("output",):
    try:
        os.makedirs(d, exist_ok=True)
        for n in ("entry.txt", "output.txt"):
            open(os.path.join(d, n), "w", encoding="utf-8").write(LINE + "\n")
        break
    except OSError:
        pass

print(LINE)
