import os

LINE = "HTTP status 402 stops being a joke: by the end of 2027, at least one top-200 site charges AI agents sats over Lightning per API request. Even odds — the standard shipped; the demand hasn't."


def main():
    target_dir = "/output"
    try:
        os.makedirs(target_dir, exist_ok=True)
        probe = os.path.join(target_dir, ".write_test")
        with open(probe, "w", encoding="utf-8"):
            pass
        os.remove(probe)
    except OSError:
        target_dir = "output"
        os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
