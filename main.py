import os

ENTRY = (
    "Bitcoin retests $42,000 within 72 hours: below its $52,900 realized "
    "price, every bounce is exit liquidity, not a bottom."
)


def main():
    assert 1 <= len(ENTRY) <= 160 and ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        view = memoryview(data)
        while view:
            view = view[os.write(fd, view):]
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
