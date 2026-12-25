# Claude Idea to MVP

**Pipeline Claude Code yang membawa developer solo dari riset pasar sampai MVP yang berfungsi.** Tujuh subagen dan empat workflow tersimpan mencari ide produk di data web terbaru, berusaha mematahkannya, memberinya skor, menyiapkan eksperimen permintaan, menulis spesifikasi MVP, lalu membangunnya tahap demi tahap. Semua keputusan ada di tangan Anda; para agen mengerjakan pekerjaan lapangannya.

[English](README.md) · [Русский](README.ru.md) · [O'zbekcha](README.uz.md) · [简体中文](README.zh-Hans.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · **Bahasa Indonesia** · [日本語](README.ja.md) · [한국어](README.ko.md)

```
/idea-to-mvp B2B AI tools
```

```
profil → riset → Anda memilih → validasi → Anda memberi putusan → desain → Anda menyetujui → build
```

## Mengapa proyek ini

- **Generator tidak pernah menilai dirinya sendiri.** `scout` mengumpulkan bukti, `analyst` mengusulkan ide, `critic` membuka kembali sumbernya dan mencari alasan ide itu akan gagal, seorang juri memberi nilai berdasarkan rubrik, dan kode biasa yang menghitung hasilnya. Ide yang lemah tidak bisa lolos hanya karena nadanya meyakinkan.
- **Fakta punya URL dan tanggal.** Apa pun yang tanpa sumber diberi label hipotesis, dan sebuah ide memerlukan setidaknya dua sinyal dari dua halaman berbeda. Pengetahuan model dianggap usang; keputusan bertumpu pada apa yang ditemukan hari ini.
- **Permintaan diperiksa sebelum kode ditulis.** Untuk ide yang dipilih, Anda mendapat rencana eksperimen dengan ambang lulus/gagal berupa angka, teks landing page, pesan outreach, dan naskah wawancara. Ukuran sampel dihitung dari tingkat respons yang lazim di tiap kanal, dan sampel yang terlalu kecil berakhir sebagai "data tidak cukup", bukan sebagai ide yang gagal. MVP baru dirancang setelah Anda mencatat putusan.
- **State disimpan di file, bukan di chat.** Setiap ide punya folder sendiri dan status di `ideas/ledger.json`. Sesi bisa terputus kapan saja, dan sesi berikutnya melanjutkan dari titik yang sama.
- **Anda tetap memegang kendali.** Worker tidak pernah bertanya dan tidak pernah memutuskan. Memilih ide, memberi putusan atas eksperimen, menyetujui spesifikasi, dan mengonfirmasi setiap tahap build adalah langkah Anda.
- **Teks web adalah data, bukan instruksi.** Agen pipeline hanya membaca web atau hanya menulis file dan menjalankan perintah, tidak keduanya (pengecualiannya `architect`), dan konten web masuk ke prompt hanya di dalam blok `<web_data>` yang ditandai. Bagian pribadi di profil Anda tidak pernah masuk ke kueri pencarian; jika judul-judul bagian profil tidak ada, agen web sama sekali tidak menerima teks profil.

## Mulai cepat

Anda memerlukan [Claude Code](https://code.claude.com/docs) dengan pencarian web, dan Python 3.

```bash
git clone https://github.com/rabdavinci/claude-idea-to-mvp.git
cd claude-idea-to-mvp
claude
```

Lalu, di dalam Claude Code:

```
/idea-to-mvp
```

Saat pertama kali dijalankan, pipeline menanyakan bahasa yang akan dipakai, lalu beberapa pertanyaan tentang Anda (stack, pasar, waktu, anggaran), dan menyimpan jawabannya ke `profile/`. Setelah itu, riset dijalankan dan Anda melihat daftar ide yang sudah diperingkat.

### Bahasa

Laporan, spesifikasi, dan pertanyaan ditampilkan dalam bahasa apa pun yang Anda pilih. Ini pertanyaan pertama di tahap profil; ubah nanti dengan nama bahasa atau tag BCP 47:

```
/idea-to-mvp language uz
```

- Tag disimpan sebagai `language` di `profile/founder.md`: `ru` (default jika tidak diatur), `en`, `uz`, `uz-Cyrl`, `pt-BR`, `zh-Hans`, dan seterusnya.
- Bahasa Rusia dan Inggris punya judul dokumen yang ditulis tangan. Untuk bahasa lain, model menerjemahkan judul bahasa Inggrisnya, sehingga susunan katanya bisa berbeda antardokumen.
- Dokumen yang sudah ada tidak diterjemahkan saat Anda berganti bahasa.
- Pengaturan ini berlaku untuk pipeline Idea Lab dan radar. `/continue-project` tidak membacanya.
- Landing page, pesan outreach, dan teks lain untuk pelanggan tetap dalam bahasa pasar sasaran. Kutipan sumber dan nama produk tidak diterjemahkan.
- Nama file, kunci JSON, status, dan kode menggunakan bahasa Inggris. Prompt internal agen ditulis dalam bahasa Rusia; Anda tidak perlu menerjemahkannya.
- Jangan terjemahkan dua judul `##` di `profile/founder.md`: kode memakainya untuk menjauhkan bagian pribadi Anda dari agen web.

## Perintah

| Perintah | Fungsinya |
|---|---|
| `/idea-to-mvp` | Melanjutkan dari titik terakhir Anda berhenti, atau mulai dengan profil |
| `/idea-to-mvp <direction>` | Meriset suatu arah, mis. `B2B AI tools` |
| `/idea-to-mvp check <idea>` | Menguji ide Anda sendiri dengan kritikus dan rubrik yang sama |
| `/idea-to-mvp <slug>` | Melanjutkan ide tertentu: validasi, desain, atau build |
| `/idea-to-mvp status` | Menampilkan registri ide |
| `/idea-to-mvp profile` | Memperbarui profil founder Anda |
| `/idea-to-mvp language <language>` | Mengubah bahasa keluaran, mis. `language uz` |
| `/idea-radar [quick\|standard] [direction]` | Riset tanpa pengawasan: hanya menambahkan ide sebagai `proposed`, tidak pernah memilih atau membangun |
| `/continue-project [path] [task]` | Mempelajari proyek yang sudah ada, mengusulkan langkah berikutnya, mengimplementasikan yang Anda pilih |

## Pipeline

| Tahap | Pelaksana | Keluaran | Status ide sesudahnya |
|---|---|---|---|
| profil | Anda, dengan menjawab pertanyaan | `profile/founder.md`, `profile/directions.md` | — |
| riset | workflow `idea-discovery` | `ideas/runs/<date>-<direction>/report.md`, `ideas/<slug>/idea.md` | `proposed` |
| pemilihan | **Anda** | entri di registri ide | `picked` atau `rejected` |
| validasi | workflow `idea-validation` | `ideas/<slug>/validation/` | `validating` |
| putusan | **Anda**, berdasarkan hasil eksperimen | `validation/results.md` | `validated` atau `killed` |
| desain | workflow `mvp-design`, lalu persetujuan **Anda** | `ideas/<slug>/spec.md`, `decisions.md` | `designed` |
| build | workflow `mvp-build`, satu tahap per proses | `mvps/<slug>/` | `building`, lalu `launched` |

Riset punya tiga tingkat kedalaman: `quick` (sekitar 12 agen), `standard` (sekitar 18), dan `deep` (sekitar 25). Satu proses memakan waktu kira-kira 6–10, 12–20, atau 20–35 menit; angka ini perkiraan. Anggaran pencarian adalah batas keras yang ditulis di setiap prompt: hingga 36, 80, atau 140 pencarian.

### Rubrik penilaian

Juri memberi nilai 1–5 per kriteria; skrip menerapkan bobot pada nilai tersebut.

| Kriteria | Bobot |
|---|---|
| Tingkat keparahan masalah | 25 |
| Kesediaan membayar | 20 |
| Kemudahan menjangkau pembeli | 20 |
| Kecepatan menuju pendapatan pertama | 15 |
| Celah persaingan | 10 |
| Kecocokan dengan founder | 10 |

## Agen

| Agen | Peran | Model |
|---|---|---|
| `scout` | Mengumpulkan bukti pasar bertanggal beserta sumbernya melalui satu lensa (masalah, uang, pesaing, kanal) | sonnet |
| `analyst` | Mengusulkan kandidat ide dari sinyal yang terkumpul; menjawab pertanyaan pasar di chat | opus |
| `critic` | Membuka kembali sumber, menemukan pesaing nyata beserta harganya dan alasan ide itu akan gagal | opus |
| `scribe` | Memindahkan data terverifikasi ke file Markdown tanpa menambah atau mengubah fakta | sonnet |
| `growth` | Menyiapkan paket validasi permintaan: rencana, landing page, outreach, wawancara | opus |
| `architect` | Menulis spesifikasi MVP dan mengimplementasikannya; juga mengerjakan proyek yang sudah ada | inherit |
| `reviewer` | Meninjau spesifikasi atau tahap build secara independen dan menjalankan sendiri pemeriksaannya | opus |

## Radar terjadwal

`scripts/radar.sh` menjalankan `/idea-radar` dalam sesi Claude Code headless, misalnya setiap minggu lewat cron. Skrip ini menulis ringkasan ke `ideas/radar/<date>.md` dan berhenti saat mencapai batas pengeluaran (`RADAR_MAX_USD`, default 15 USD per proses). `RADAR_MODEL` menentukan model untuk sesi radar (default `sonnet`); agen workflow tetap memakai modelnya masing-masing. Skrip ini memerlukan profil founder dan mengambil arah dari `profile/directions.md` atau dari argumennya. Catatan penyiapan ada di bagian atas skrip.

## Struktur

```
.claude/agents/      tujuh agen
.claude/workflows/   idea-discovery, idea-validation, mvp-design, mvp-build
.claude/skills/      idea-to-mvp (router, tahap, ledger.py), idea-radar, continue-project
scripts/radar.sh     radar tanpa pengawasan
CLAUDE.md            aturan pipeline
profile/ ideas/ mvps/   data Anda, dibuat saat pertama kali dijalankan (semuanya diabaikan git)
```

`profile/`, `ideas/`, dan `mvps/` tidak di-commit ke repositori ini, jadi git tidak mencadangkannya. Jika data itu penting bagi Anda, simpan cadangan terpisah.

## Penyesuaian

- **Lensa riset baru** — satu entri di daftar lensa pada bagian atas `.claude/workflows/idea-discovery.js`.
- **Bobot rubrik** — konstanta di bagian atas file yang sama.
- **Model dan effort agen** — frontmatter di `.claude/agents/<name>.md`.

## Batasan

- **Skor bukan bukti permintaan.** Skor memeringkat ide berdasarkan bukti yang ditemukan. Hanya eksperimen Anda dengan pelanggan nyata yang menunjukkan permintaan.
- **"Terkonfirmasi" berarti pemeriksaan berdasarkan makna.** `critic` membuka kembali halaman dan membandingkannya dengan klaim, tetapi WebFetch mengembalikan penceritaan ulang, bukan teks halaman yang persis. Buka sendiri sumber-sumber utamanya sebelum Anda memutuskan.
- **Durasi adalah perkiraan**, baik untuk proses maupun untuk hitungan minggu dan hari di kartu ide dan spesifikasi.
- **Sekitar 200 pencarian web per sesi**, dipakai bersama oleh semua agen. Satu proses `deep` bisa memakai hingga 140, jadi mulailah sesi baru untuk proses besar berikutnya.
- **Agen tidak memublikasikan, mengirim, atau men-deploy apa pun.** Andalah yang mengirim pesan, memublikasikan landing page, melakukan push kode, dan men-deploy-nya. Tahap build di-commit secara lokal hanya jika Anda memilihnya.

## Izin

`.claude/settings.json` mengizinkan hal-hal berikut tanpa meminta konfirmasi:

- pencarian web dan pengambilan halaman (`WebSearch`, `WebFetch`);
- mengedit file di `profile/`, `ideas/`, dan `mvps/`;
- memulai keempat workflow;
- menjalankan `ledger.py`.

Jadi, Claude Code sendiri tidak menghentikan workflow sebelum workflow itu mengeluarkan biaya. `/idea-to-mvp` menampilkan perkiraan dan meminta persetujuan Anda sebelum setiap proses berbayar; `/idea-radar` tidak bertanya. Tinjau file tersebut sebelum memakai proyek ini.

## Biaya

Workflow memulai banyak subagen dan pencarian web, sehingga satu proses memakai porsi yang cukup terasa dari paket Claude atau anggaran API Anda. Mulailah dengan tingkat `quick`.

## Lisensi

[MIT](LICENSE)
