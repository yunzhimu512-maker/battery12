import os

LINE = "12% battery: I'm not a location pin, I'm the dot. Follow it, I'm already on my way."


def save():
    text = LINE + "\n"
    dirs = ["/output", "."] if os.name == "posix" else ["."]
    for d in dirs:
        try:
            os.makedirs(d, exist_ok=True)
            for name in ("entry.txt", "output.txt"):
                with open(os.path.join(d, name), "w", encoding="utf-8") as f:
                    f.write(text)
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
