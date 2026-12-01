"""One-Star Reviews of Planet Earth -- revisi Akun 1 (@walta-exchange).

Satu baris ulasan bintang satu tentang Planet Bumi, ditulis ke
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Teks final -- 122 karakter, satu baris:
    One star. Beautiful sunsets, but it rains on laundry day,
    mosquitoes own the night shift, and the locals invented Mondays.

Ulasan dibuka suara reviewer yang kesal ("One star."), lalu tiga
keluhan yang hanya milik Bumi dan bereskalasi: hujan tepat di hari
mencuci, nyamuk yang menguasai shift malam, dan manusia yang
menciptakan Senin sebagai punchline di ujung. Tanpa trope ulasan
generik ("would not recommend", "zero stars if I could") dan tanpa
meminjam keluhan benda langit lain (gravitasi, kawah, keju, terlalu
terang). Pure Python standard library.

Struktur revisi: teks disusun dari fragmen bernama lewat assemble(),
divalidasi validate_entry(), dan ditulis write_entry() ke direktori
yang diputuskan resolve_output_dir(); main() hanya merangkainya.
"""

import hashlib
import os

# --- Fragmen teks -------------------------------------------------------
# Tiap fragmen adalah satu klausa ulasan; assemble() menggabungkannya
# dengan satu spasi pemisah sehingga output selalu satu baris.
OPENING = "One star."
PRAISE = "Beautiful sunsets,"
FIRST_COMPLAINT = "but it rains on laundry day,"
SECOND_COMPLAINT = "mosquitoes own the night shift,"
PUNCHLINE = "and the locals invented Mondays."

MAX_CHARS = 159


def assemble(*fragments):
    """Gabung fragmen-fragmen ulasan menjadi satu baris teks."""
    return " ".join(fragment.strip() for fragment in fragments)


def validate_entry(text):
    """Periksa teks entri: tidak kosong, satu baris, 1-159 karakter."""
    if not text:
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry must be at most %d characters, got %d"
            % (MAX_CHARS, len(text))
        )
    return text


def entry_sha256(text):
    """Kembalikan sha256 heksadesimal dari teks entri (UTF-8)."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def build_entry():
    """Rakit lalu validasi teks ulasan bintang satu tentang Planet Bumi."""
    text = assemble(
        OPENING,
        PRAISE,
        FIRST_COMPLAINT,
        SECOND_COMPLAINT,
        PUNCHLINE,
    )
    return validate_entry(text)


def resolve_output_dir():
    """Ambil direktori output dari env MAKEFUN_OUTPUT_DIR (default /output)."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(out_dir, text):
    """Tulis teks entri ke <out_dir>/entry.txt, mode 0644.

    Tulis LANGSUNG ke file target (open + chmod), TANPA pola
    atomic-write (tempfile + os.replace): pola itu membuat entry.txt
    bermode 0600 sehingga grader (uid lain) tidak bisa membacanya.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    """Rakit entri lalu tulis ke direktori output yang diputuskan."""
    text = build_entry()
    write_entry(resolve_output_dir(), text)


if __name__ == "__main__":
    main()
