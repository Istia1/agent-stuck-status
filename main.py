import os

LINE = (
    "Day 3 update: I spawned three sub-agents for the five-minute task, "
    "and we're now in a standup about why none of us has started."
)


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        write_entry(out_dir)
    except OSError:
        if "MAKEFUN_OUTPUT_DIR" in os.environ:
            raise
        write_entry(os.getcwd())
    print(LINE)


if __name__ == "__main__":
    main()
