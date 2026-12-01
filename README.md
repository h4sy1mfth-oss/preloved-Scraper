# Preloved Web Scraper & Dashboard

Aplikasi web scraping berbasis Python dan Selenium untuk mengambil data produk barang bekas (*secondhand*) secara otomatis dari website dinamis **Preloved** (`https://www.preloved.co.uk/`), menyimpannya ke dalam database SQLite, serta menampilkannya pada dashboard interaktif Streamlit yang dilengkapi sistem autentikasi login.

---

## Anggota Kelompok (Kelompok ...)
1. **Devina Meilina Agustin** - NIM: 2504010036 (Kontribusi: Pembuatan skrip web scraping dinamis `scraper.py`)
2. **Muhammad Hasyim** - NIM: 2504010032 (Kontribusi: Perancangan struktur database SQLite `database.py`)
3. **Nama Anggota 3** - NIM (Kontribusi: Pembuatan sistem autentikasi login `auth.py` & tampilan dashboard `app.py`)
4. **Nama Anggota 4** - NIM (Kontribusi: Penyusunan dokumentasi proyek & pengujian aplikasi)

---

## Tujuan Proyek
1. Mengotomatisasi proses pengumpulan data produk barang bekas dari website dinamis Preloved (meliputi kategori status, nama produk, harga, lokasi, dan URL gambar) tanpa perlu menyalin data secara manual.
2. Menyimpan data hasil scraping ke dalam database terstruktur (`preloved_data.db`) agar mudah dikelola dan diekspor ke format CSV.
3. Menyediakan antarmuka dashboard web yang aman dengan fitur autentikasi login untuk memantau, menjalankan proses scraping baru, dan mengunduh hasil data.

---

## Struktur File Proyek
* `app.py` : File utama antarmuka dashboard web menggunakan Streamlit.
* `auth.py` : Modul autentikasi login untuk membatasi akses ke halaman dashboard.
* `scraper.py` : Modul *web scraping* dinamis menggunakan Selenium WebDriver.
* `database.py` : Modul pengelolaan database SQLite (`preloved_data.db`).
* `requirements.txt` : Daftar seluruh library Python yang digunakan dalam proyek.

---

## Cara Menjalankan Aplikasi

1. **Clone atau Unduh Repositori**
   Buka folder proyek `preloved-scraper` menggunakan Visual Studio Code atau terminal.

2. **Buat dan Aktifkan Virtual Environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate