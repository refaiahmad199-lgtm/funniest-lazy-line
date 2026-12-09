import os

# A lazy one-liner with a concrete, visual twist: the robot vacuum bought
# to avoid cleaning turns its owner into the machine's unpaid butler.
ENTRY = (
    "I bought a robot vacuum so I'd never clean again, and now I shuffle "
    "ahead of it moving chairs, lifting cables, and apologizing when it "
    "bumps the wall, like its unpaid butler."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
