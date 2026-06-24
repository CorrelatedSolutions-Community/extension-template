"""Build the .zve package.

Uses Python's zipfile (NOT Unix zip) so VIC's Qt zip reader accepts it. Files
go at the archive root with forward-slash names. Run with: py package.py
"""

import pathlib
import zipfile

# Files that belong inside the .zve, at the archive root.
PACKAGE_FILES = ["config.json", "extension.py", "help.html", "requirements.txt"]

OUTPUT = "extension.zve"


def main() -> None:
    root = pathlib.Path(__file__).parent
    with zipfile.ZipFile(root / OUTPUT, "w", zipfile.ZIP_DEFLATED) as z:
        for name in PACKAGE_FILES:
            f = root / name
            if f.exists():
                z.write(f, f.name)  # arcname = bare filename => archive root
            else:
                print(f"  skip (missing): {name}")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
