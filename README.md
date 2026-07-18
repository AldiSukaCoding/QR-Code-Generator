# # QR Code Generator Pro
  Aplikasi desktop berbasis GUI (Antarmuka Grafis) yang ringan dan modern untuk membuat kode QR secara instan dari teks, link, atau data apa pun. Aplikasi ini dibangun menggunakan **Python** dengan antarmuka **CustomTkinter**, serta ditenagai oleh pustaka **qrcode** untuk enkoding data dan **Pillow (PIL)** untuk manipulasi gambar.

---

## Fitur Utama
- **Antarmuka Modern:** Menggunakan tema bawaan CustomTkinter yang mendukung otomatisasi Mode Gelap/Terang (System Theme).
- **Generator Instan:** Masukkan teks atau tautan apa pun, dan kode QR akan muncul dalam hitungan milidetik.
- **Ekspor Gambar:** Fitur untuk menyimpan hasil kode QR yang telah dibuat ke dalam berkas format `.png` ke direktori pilihan Anda.
- **Bebas Hang/Freeze:** Proses pembuatan gambar QR berjalan di latar belakang menggunakan teknik *Asynchronous Threading*, sehingga aplikasi tetap responsif selama proses berlangsung.
- **Display Interaktif:** Area tampilan pratinjau yang bersih dan terintegrasi langsung di dalam jendela aplikasi.

---

## Prasyarat & Dependensi
Sebelum menjalankan aplikasi ini, pastikan komputer Anda sudah terinstal pustaka dan komponen berikut:
### 1. Python
Pastikan Python versi 3.8 atau yang lebih baru sudah terpasang di sistem Anda.
### 2. Pustaka Python (Pip)
Instal pustaka yang dibutuhkan dengan menjalankan perintah berikut di terminal/command prompt:
```bash
pip install customtkinter qrcode[pil] Pillow
