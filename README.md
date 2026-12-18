# NextCore ComicForge Universal

Skill Bahasa Indonesia untuk membuat komik original manhwa, manhua, webtoon,
manga-style, dan hybrid.

Arsitektur: Router + Core + Focus Pack + Mix Recipe + Signature Engine +
Project Profile + Continuity + QC + Export.

Satu segmen adalah satu gambar 9:16 berisi **1–6 panel maksimal**. Jumlah,
posisi, ukuran, dan bentuk panel random/dinamis menyesuaikan adegan, termasuk
kemungkinan satu panel full; tidak selalu tepat enam panel.

Rekomendasi panjang: prolog **8 segmen**, chapter standar **12 segmen**,
chapter besar **15 segmen**, dan chapter klimaks/final arc **16–20 segmen**
dengan batas maksimal 20.

## Contoh perintah

- “Buat komik hunter fokus, chapter standar 12 segmen.”
- “Buat mix cultivation 40%, system 30%, komedi 20%, misteri 10%.”
- “Lanjutkan Sembilan Menit segmen 4 dengan profil terkunci.”
- “QC segmen ini: wajah, balon, label, cincin, urutan baca.”
- “Export episode ini untuk scroll dan PDF.”

## Tes

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_skill.py .
```

## Status

v1.2.0 adalah sintesis orisinal dari analisis manhwa/manhua, genre, panel,
lettering, fokus/mix, anti-generik, pengalaman proyek Ryan, dan pola produksi
skill eksternal yang diaudit. Lihat `NOTICE.md` dan
`references/sources-and-licenses.md`.
