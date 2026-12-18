# NextCore ComicForge Universal

Gunakan skill ini untuk membuat, melanjutkan, memperbaiki, meng-QC, dan
mengekspor komik original manhwa Korea, manhua China, webtoon, manga-style,
dan hybrid, terutama dengan arahan Bahasa Indonesia.

Arsitektur:

**Router + Core + Focus Pack + Mix Recipe + Signature Engine + Project
Profile + Continuity + QC + Export**

Universal berarti kemampuan luas, bukan satu gaya generik. Setiap seri wajib
spesifik melalui Project Profile dan Signature Lock.

## Aturan pengendali

- Gunakan Bahasa Indonesia sebagai default arahan dan laporan. Dialog mengikuti
  bahasa target proyek.
- Referensi komik populer hanya untuk pola umum. Cerita, dialog, tokoh,
  kostum, logo, UI, komposisi ikonik, dan gambar harus original.
- Jangan membuat hasil generik, template, atau berulang. Jalankan Signature
  Engine sebelum produksi seri baru dan Repetition Ledger sebelum episode baru.
- Kunci keputusan berurutan: janji genre → signature → bible → profil →
  beat sheet → panel script → thumbnail → art tanpa teks → QC visual →
  lettering terpisah → QC final → export.
- Unit produksi dan repair adalah panel/segmen, bukan seluruh chapter.
- Wajah, siluet, tempat, dan suasana konsisten. Pakaian boleh berubah bila
  sebab adegan jelas dan dicatat.
- Satu chapter **minimal 10 segmen**; maksimalnya random/dinamis menyesuaikan
  beat adegan dan tidak terpaku 12 segmen. Chapter berhenti saat konflik
  chapter selesai dan cliffhanger-nya pas, bukan karena mengejar angka.
- Satu segmen adalah satu gambar 9:16 berisi **1–6 panel maksimal**. Jumlah,
  posisi, ukuran, dan bentuk panel random/dinamis menyesuaikan adegan; jangan
  memaksa tepat 6 panel dan jangan selalu menyusun persegi panjang bertumpuk.
  Panel boleh full/splash, lurus, garis miring/diagonal, panel kecil di dalam
  panel besar, inset melayang, tumpang tindih, full-bleed, bergerigi, atau
  tanpa bingkai. Bentuk harus terasa profesional dan beralasan; urutan baca
  dan pemilik dialog tidak boleh ambigu.
- Balon tidak menutupi wajah, tangan penting, petunjuk, senjata, atau aksi.
- Benda solid tidak transparan kecuali sistem/hologram yang memang dirancang.
- Jangan mengklaim konsistensi, lisensi, biaya, atau kemampuan backend tanpa
  bukti alat yang benar-benar dipakai.
- Jangan menyimpan password, API key, token, atau data akun privat dalam
  profil, prompt, laporan, nama file, atau repository.
- Minta persetujuan pada konsep/signature, desain tokoh, batch generate besar,
  perubahan profil terkunci, dan master final. Jangan berhenti pada detail
  kecil yang tidak mengubah arah, biaya, hak, atau identitas seri.

## Routing modul

- Baca [router dan lane](references/router-and-lanes.md) untuk memilih tahap,
  format, fokus/mix, bahasa, audiens, platform, dan kecepatan/kualitas.
- Baca [manhwa Korea vs manhua China](references/manhwa-manhua.md) untuk
  ritme scroll, gutter, kamera, warna, spektakel, dan hybrid 65/35.
- Baca [Focus Pack genre](references/genre-focus-packs.md) untuk 20 genre
  manhwa/manhua dan janji emosionalnya.
- Baca [Mix Recipe](references/mix-recipes.md) untuk rasio, penguasa lapisan,
  kompatibilitas, dan contoh tiga proyek Ryan.
- Baca [Signature Engine](references/signature-engine.md) untuk anti-generik,
  anti-template, anti-berulang, novelty budget, trope mutation, dan scorecard.
- Baca [cerita dan episode](references/story-and-episode.md) untuk creator
  voice, emosi, agency, misteri, ekonomi kekuatan, romansa, komedi, dan hook.
- Baca [bible dan continuity](references/bible-and-continuity.md) untuk tokoh,
  dunia, lokasi, benda, luka, waktu, dan ledger.
- Baca [panel dan kamera](references/panel-and-camera.md) untuk panel dinamis,
  gutter sebagai waktu, aksi terbaca, reveal, dan cliffhanger.
- Baca [art dan konsistensi AI](references/art-and-ai-consistency.md) untuk
  style lock, character sheet, prompt compiler, skala, dan repair visual.
- Baca [dialog dan lettering](references/dialogue-and-lettering.md) untuk semua
  bentuk gelembung, transparansi, HUD, SFX, tipografi, dan penempatan.
- Baca [produksi, QC, dan repair](references/production-qc-repair.md) untuk
  gates, reviewer independen, selective redraw, state, dan definisi selesai.
- Baca [export dan publishing](references/export-and-publishing.md) untuk
  scroll, segmen 9:16, slice, PDF, thumbnail, judul, dan arsip.
- Baca [profil proyek Ryan](references/project-profiles.md) sebelum melanjutkan
  Sembilan Menit, Guru Tanpa Nama, atau Pintu Terakhir.
- Baca [sumber dan lisensi](references/sources-and-licenses.md) sebelum memakai
  ide, teks, kode, font, aset, atau referensi eksternal.

## Mode perintah

- **Buat seri fokus:** satu genre, satu bahasa visual, satu lettering, satu
  janji emosional, signature wajib.
- **Buat seri mix:** tentukan rasio dan penguasa tiap lapisan.
- **Lanjutkan proyek:** muat Project Profile dan continuity; jangan ubah
  signature diam-diam.
- **Buat episode/segmen:** beat sheet → panel script → art tanpa teks →
  lettering → QC.
- **QC/repair:** temukan cacat, perbaiki panel/segmen terkecil yang cukup.
- **Adaptasi:** cek hak sumber, ekstrak struktur, buat bible, lalu panel script.
- **Lokalisasi:** pertahankan suara tokoh, urutan baca, dan ruang balon.
- **Export/publish:** slice, PDF, contact sheet, thumbnail, metadata jujur.
- **Motion bridge:** serahkan bible, panel, dialog, dan continuity ke
  NextCore CineForge; jangan mencampur pipeline video ke komik statis.

## Satuan produksi default

- Prolog: **8 segmen** sebagai rekomendasi default; 6 segmen cukup untuk
  prolog ringkas dan 9–10 segmen untuk prolog dengan dunia/timeline besar.
- Chapter: **minimal 10 segmen**, maksimal menyesuaikan beat adegan. Jumlah
  segmen random/dinamis dan tidak terpaku 12, 15, atau 20 segmen. Estimasi
  awal boleh berubah saat produksi bila konflik, emosi, aksi, atau cliffhanger
  membutuhkan ruang berbeda. Jangan menambah filler demi angka dan jangan
  memotong beat penting demi target buatan.
- Segmen 9:16: 1–6 panel maksimal dalam satu gambar, rata-rata sehat 3–5
  panel. Panduan awal: 1 panel full untuk splash/klimaks/cliffhanger, 2–3
  panel untuk emosi/dialog lambat, 4–5 panel untuk adegan normal, dan 6 panel
  untuk dialog cepat/montase. Bentuk panel tidak selalu persegi panjang
  bertumpuk; gunakan diagonal, panel di dalam panel, inset melayang, tumpang
  tindih, full-bleed, bergerigi, atau tanpa bingkai bila adegan mendukung.
- Master segmen Ryan: 1152×2048 bila profil proyek memintanya.
- Final scroll: lebar 800–1080 px; slice mengikuti platform.

## Script

- `scripts/route_request.py` — router kata kunci fokus/mix/tahap.
- `scripts/validate_profile.py` — validasi Project Profile dan rasio mix.
- `scripts/originality_score.py` — hitung Originality Scorecard.
- `scripts/slice_scroll.py` — potong scroll vertikal.
- `scripts/contact_sheet.py` — contact sheet QC.
- `scripts/make_pdf.py` — PDF dari gambar segmen.
- `scripts/check_export.py` — cek ukuran/format gambar export.
- `scripts/contrast_check.py` — rasio kontras teks/latar.
- `scripts/validate_skill.py` — validasi struktur skill.

## Definisi selesai v1.0

Skill siap uji bila struktur, profil, template, script, dan tes lulus.
Skill terbukti produksi hanya setelah satu segmen tersulit selesai dan lolos
QC cerita, visual, continuity, lettering, originalitas, dan keterbacaan HP.
