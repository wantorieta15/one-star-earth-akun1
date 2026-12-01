"""One-Star Reviews of Planet Earth -- entri Akun 1 (@walta-exchange).

Menulis satu baris ulasan bintang satu tentang Planet Bumi
(di bawah 160 karakter) ke $MAKEFUN_OUTPUT_DIR/entry.txt.

Teks final -- 122 karakter, satu baris:
    One star. Beautiful sunsets, but it rains on laundry day,
    mosquitoes own the night shift, and the locals invented Mondays.

Cara kerja leluconnya: suara reviewer asli yang kesal ("One star."),
lalu tiga keluhan yang hanya milik Bumi dan bereskalasi -- hujan
tepat di hari mencuci, nyamuk yang menguasai shift malam, manusia
yang menciptakan Senin -- dengan punchline di ujung. Tanpa trope
ulasan generik ("would not recommend", "zero stars if I could")
dan tanpa meminjam keluhan benda langit lain (gravitasi, kawah,
keju, terlalu terang). Pure Python standard library.
"""

import os

ENTRY_TEXT = (
    "One star. Beautiful sunsets, but it rains on laundry day, "
    "mosquitoes own the night shift, and the locals invented Mondays."
)


def build_entry():
    """Kembalikan teks ulasan bintang satu tentang Planet Bumi."""
    text = ENTRY_TEXT.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) >= 160:
        raise ValueError("entry must be under 160 characters, got %d" % len(text))
    return text


def write_entry(out_dir):
    """Tulis teks ulasan ke <out_dir>/entry.txt, mode 0644.

    Tulis LANGSUNG ke file target (open + chmod), TANPA pola
    atomic-write (tempfile + os.replace): pola itu membuat entry.txt
    bermode 0600 sehingga grader (uid lain) tidak bisa membacanya.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())
    os.chmod(path, 0o644)
    return path


def main():
    """Tulis entri ke $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(out_dir)


if __name__ == "__main__":
    main()
