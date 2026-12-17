"""Robot ramah yang belajar memanggang roti.

Program menyalin gambar entry.png yang berdampingan dengan berkas
ini ke direktori keluaran yang ditentukan lingkungan.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    sumber = Path(__file__).resolve().parent / "entry.png"
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(sumber, folder / "entry.png")
    assert (folder / "entry.png").stat().st_size == sumber.stat().st_size > 0


if __name__ == "__main__":
    main()
