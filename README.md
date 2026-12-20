# Anime List — Dashboard Jelajah Anime

Dashboard interaktif berbasis Python, Streamlit, dan Plotly dengan tampilan katalog yang terinspirasi dari tata letak MyAnimeList.

## Isi folder

- `app.py` — kode utama dashboard.
- `anime.csv` — dataset anime yang digunakan.
- `requirements.txt` — library Python yang dibutuhkan.

## Menjalankan di komputer

Pastikan Python sudah terpasang. Buka terminal pada folder ini, lalu jalankan:

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy ke Streamlit Community Cloud

1. Unggah `app.py`, `anime.csv`, `requirements.txt`, dan folder `.streamlit/config.toml` ke repository GitHub.
2. Buka https://share.streamlit.io/ dan masuk menggunakan GitHub.
3. Pilih repository, branch `main`, dan main file path `app.py`.
4. Klik Deploy.

## Fitur dashboard

- Identitas pembuat ditampilkan tetap dan tidak dapat diedit melalui dashboard.
- Pencarian berdasarkan nama romaji, nama Inggris, atau nama Jepang.
- Filter tipe, genre, skor minimum, dan tahun premiere.
- Daftar anime dengan pengurutan dan tautan ke halaman MyAnimeList.
- Lima grafik dengan interpretasi, ringkasan, dan kesimpulan.
- Kategori dewasa (Hentai) disembunyikan secara default dan hanya muncul jika opsi di sidebar diaktifkan.

## Sumber dataset

Hernan4444. *Anime Recommendation Database 2020*. Kaggle:
https://www.kaggle.com/hernan4444/anime-recommendation-database-2020

Repositori dan keterangan dataset:
https://github.com/Hernan4444/MyAnimeList-Database

Data ini bersumber dari MyAnimeList dan dihimpun pada 2020. Dataset mencakup kategori dewasa; karena itu kategori Hentai disembunyikan secara default.

## Identitas

- Nama: Ismail Nur Hidayatulloh
- NIM: 23090250006
- Kelas: 3A Sains Data
- Program Studi: Sains Data
- Mata Kuliah: Visualisasi Data
- Perguruan Tinggi: UIN Salatiga

Catatan: dashboard ini merupakan proyek akademik dan tidak berafiliasi dengan MyAnimeList.


Pengaturan tema dasar Streamlit berada di `.streamlit/config.toml`. Sertakan folder `.streamlit` saat deploy. Gradasi utama, panel, dan warna grafik diatur dari CSS dan Plotly pada `app.py`.


## Tema visual
Dashboard memakai gradasi biru laut di bagian atas menuju ungu lembut dan merah muda di bagian bawah, dengan aksen judul merah muda, label kuning lembut, serta grafik coral/peach. Palet ini mengikuti gambar referensi yang diberikan.
