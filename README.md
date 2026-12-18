# NextCore ComicForge Universal

Skill Bahasa Indonesia untuk membuat komik original manhwa, manhua, webtoon,
manga-style, dan hybrid.

Arsitektur: Router + Core + Focus Pack + Mix Recipe + Signature Engine +
Project Profile + Continuity + QC + Export.

## Contoh perintah

- “Buat komik hunter fokus, episode 30 panel.”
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

v1.0.0 adalah sintesis orisinal dari analisis manhwa/manhua, genre, panel,
lettering, fokus/mix, anti-generik, pengalaman proyek Ryan, dan pola produksi
skill eksternal yang diaudit. Lihat `NOTICE.md` dan
`references/sources-and-licenses.md`.
