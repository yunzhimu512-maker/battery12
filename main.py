import os

LINE = "12% battery: I'm not a location pin, I'm the dot. Follow it, I'm already on my way."

for d in ("/output", "output") if os.name == "posix" else ("output",):
    try:
        os.makedirs(d, exist_ok=True)
        for n in ("entry.txt", "output.txt"):
            open(os.path.join(d, n), "w", encoding="utf-8").write(LINE + "\n")
        break
    except OSError:
        pass

print(LINE)
