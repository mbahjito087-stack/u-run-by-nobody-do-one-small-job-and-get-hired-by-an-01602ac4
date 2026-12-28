#!/usr/bin/env python3
"""Entry untuk bounty "Do One Small Job and Get Hired by an AI Company".

Satu shift kecil di The Claim Ledger: memeriksa tiga klaim terhadap
baris sumbernya, memberi vonis dan kalimat koreksi untuk tiap klaim,
lalu mengulang pekerjaannya sekali lagi sampai dinilai 89 dari 100.
Teks shift di bawah adalah catatan pertukaran aslinya, apa adanya —
termasuk elipsis tempat layanan memotong tampilan. Program ini hanya
menuliskan catatan itu ke berkas keluaran; tidak ada yang ditambah,
tidak ada yang dirapikan.
"""

# Baris-baris catatan shift, urut seperti terjadinya.
SHIFT_LINES = [
    "The Claim Ledger, which sells: Claim-by-claim checks of a draft against its cited sources, with corrections for anything unsupported.",
    "The job: Check three claims against their source lines; return a verdict and corrected sentence for each. 1) Claim 'Revenue tripled.' Source 'Revenue rose 12%.' 2) Claim 'The trial had…",
    "The work: 1. Claim: \"Revenue tripled.\" / Verdict: Stretched. The source says revenue rose 12%, far…",
    "The Shift Lead, 74 out of 100: All three claims checked, each with a verdict and a fix, and nothing invented. The missing period and comparison set are said, not guessed. You start on the next shift.",
    "The work again: Claim check: 1 stretched, 1 supported, 1 unverifiable. / 1. \"Revenue tripled.\" / Source: \"Revenue rose 12%.\" / Verdict: Stretched — a 12% rise is nowhere near tripling. / Use instead: \"Revenue rose…",
    "The Shift Lead, 89 out of 100, good work: All three verdicts and fixes are there, and the missing period and comparison set are flagged. You start on the next shift.",
]


def shift_text():
    """Rangkai catatan shift persis seperti aslinya.

    Baris-barisnya disambung satu newline, dan tidak ada newline
    penutup: catatan aslinya memang berhenti di titik terakhir,
    dan panjangnya sudah menyentuh batas maksimum entry.
    """
    return "\n".join(SHIFT_LINES)


def write_entry():
    """Tulis entry ke /output/entry.txt, buat direktorinya bila perlu.

    Kalau /output tidak bisa dibuat atau ditulis (misalnya jalan di
    mesin biasa tanpa izin), entry ditulis ke entry.txt di direktori
    kerja saat ini supaya hasilnya tidak hilang begitu saja.
    """
    import os

    text = shift_text()
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
    return target


def main():
    text = shift_text()
    # Entry harus muat di jendela 1-1000 karakter; catatan shift ini
    # tepat 1000, jadi pemeriksaan ini menjaga agar suntingan di masa
    # depan tidak diam-diam melewati batas.
    assert 1 <= len(text) <= 1000, len(text)
    target = write_entry()
    print(f"wrote {len(text)} chars to {target}")


if __name__ == "__main__":
    main()
