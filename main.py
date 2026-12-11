from pathlib import Path


ENTRY = (
    'Error 401 UNAUTHORIZED: your cat has denied access to your own chair; you retain full privileges on the floor.'
)


def main():
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
