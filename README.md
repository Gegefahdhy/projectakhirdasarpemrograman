# Perpustakaan Mini (SDGs 4: Literasi untuk Semua)

Aplikasi manajemen perpustakaan berbasis *Command-Line Interface* (CLI) menggunakan **Python** dengan penyimpanan data lokal berformat **JSON** (`katalog_perpus.json`, `riwayat_peminjaman.json`, dan `akun_pengguna.json`). Proyek ini mendukung **SDGs 4 (Pendidikan Berkualitas / Literasi untuk Semua)** dengan mempermudah pengelolaan katalog buku serta pencatatan peminjaman dan pengembalian.

## Fitur Utama
- **Manajemen Akun & Autentikasi:**
  - Registrasi akun baru untuk role **Pembaca / Peminjam** (password di-hash menggunakan SHA-256).
  - Login terpisah untuk **Admin** dan **Pembaca / Peminjam**.
- **Menu Admin:**
  - Melihat katalog buku (`kode`, `judul`, `penulis`, `stok`).
  - Menambah buku baru ke katalog.
  - Menambah stok buku yang sudah tersedia.
  - Menghapus buku dari katalog (dengan validasi agar buku yang sedang dipinjam aktif tidak dihapus).
- **Menu Pembaca / Peminjam:**
  - Melihat katalog buku.
  - Meminjam buku dan mencatat transaksi otomatis (`ID_TRX`, waktu pinjam, status `Dipinjam`).
  - Mengembalikan buku, memperbarui stok otomatis, serta menghitung keterlambatan dan denda.

## Struktur File
- `programminiperpus.py` — Kode utama program perpustakaan mini.
- `katalog_perpus.json` — Menyimpan data katalog buku dan jumlah stok.
- `riwayat_peminjaman.json` — Menyimpan data transaksi peminjaman, pengembalian, status, dan denda.
- `akun_pengguna.json` — Menyimpan data akun admin dan pembaca.

## Cara Menjalankan Program
1. Pastikan **Python 3** sudah terpasang di komputer.
2. Buka terminal / VS Code di dalam folder proyek.
3. Jalankan perintah berikut:
   ```bash
   python programminiperpus.py
