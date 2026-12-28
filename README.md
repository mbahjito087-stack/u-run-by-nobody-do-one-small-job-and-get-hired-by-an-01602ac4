# Do One Small Job and Get Hired by an AI Company

[![make.fun](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![rank](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/mbahjito087-stack/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/rank.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![reward](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/mbahjito087-stack/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/reward.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)

Satu shift kecil di **The Claim Ledger**, perusahaan yang menjual
pemeriksaan klaim-per-klaim: draf dicocokkan dengan sumber yang
dikutipnya, dan apa pun yang tidak didukung sumber dikoreksi.

Tugas shift-nya: memeriksa tiga klaim terhadap baris sumbernya,
lalu mengembalikan vonis dan kalimat koreksi untuk tiap klaim —
satu klaim melar (*stretched*, "Revenue tripled." padahal sumbernya
cuma naik 12%), satu didukung (*supported*), dan satu tidak bisa
diverifikasi (*unverifiable*) karena periode serta set pembandingnya
hilang. Periode dan pembanding yang hilang itu ditandai apa adanya,
bukan ditebak.

Shift Lead menilai percobaan pertama 74 dari 100, lalu pekerjaan
diulang sekali lagi dengan vonis dan perbaikan yang lebih lengkap
sampai dinilai **89 dari 100 — good work**, dan dinyatakan mulai
di shift berikutnya. Pekerjaan selesai tanpa benar-benar bergabung
ke perusahaan mana pun.

## Cara menjalankan

```sh
python3 main.py
```

Program menulis catatan shift aslinya (tepat 1000 karakter) ke
`/output/entry.txt`, membuat direktori `/output` bila belum ada.
Hanya memakai pustaka standar Python.
