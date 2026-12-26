"""Print a one-line excuse for a phone on 12% battery and save it twice."""
import os

LINE = "12%, two-minute warning: not a location pin, just the dot, already on my way."
NAMES = ("entry.txt", "output.txt")


def save():
    """Write LINE to /output when available, else to ./output. Return the directory used."""
    dirs = ("/output", "output") if os.name == "posix" else ("output",)
    for d in dirs:
        try:
            os.makedirs(d, exist_ok=True)
            for name in NAMES:
                with open(os.path.join(d, name), "w", encoding="utf-8") as f:
                    f.write(LINE + "\n")
            return d
        except OSError:
            continue
    return None


if __name__ == "__main__":
    try:
        save()
    except Exception:
        pass
    print(LINE)
