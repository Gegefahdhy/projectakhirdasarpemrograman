from datetime import datetime
import hashlib
import json
import os

FILE_KATALOG = "katalog_perpus.json"
FILE_PINJAM = "riwayat_peminjaman.json"
FILE_AKUN = "akun_pengguna.json"
BATAS_MENIT = 1
DENDA_PER_MENIT = 1000
FORMAT_WAKTU = "%Y-%m-%d %H:%M:%S"


def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


# 1. Memuat data katalog
def muat_katalog():
    if not os.path.exists(FILE_KATALOG):
        data_awal = [
            {
                "kode": "B001",
                "judul": "Filosofi Teras",
                "penulis": "Henry Manampiring",
                "stok": 3,
            },
            {
                "kode": "B002",
                "judul": "Clean Code",
                "penulis": "Robert C. Martin",
                "stok": 2,
            },
            {
                "kode": "B003",
                "judul": "Algoritma & Pemrograman",
                "penulis": "Rinaldi Munir",
                "stok": 4,
            },
        ]
        simpan_katalog(data_awal)
        return data_awal

    with open(FILE_KATALOG, "r", encoding="utf-8") as file:
        return json.load(file)


# 2. Menyimpan data katalog
def simpan_katalog(data):
    with open(FILE_KATALOG, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


# 3. Memuat & menyimpan riwayat peminjaman
def muat_peminjaman():
    if not os.path.exists(FILE_PINJAM):
        simpan_peminjaman([])
        return []
    with open(FILE_PINJAM, "r", encoding="utf-8") as file:
        return json.load(file)


def simpan_peminjaman(data):
    with open(FILE_PINJAM, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


# 3b. Memuat & menyimpan data akun (admin & pembaca)
def muat_akun():
    if not os.path.exists(FILE_AKUN):
        data_awal = [
            {
                "username": "admin",
                "password": hash_password("admin123"),
                "nama": "Administrator",
                "role": "admin",
            }
        ]
        simpan_akun(data_awal)
        return data_awal

    with open(FILE_AKUN, "r", encoding="utf-8") as file:
        return json.load(file)


def simpan_akun(data):
    with open(FILE_AKUN, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


# 3c. Daftar akun pembaca & login
def daftar_akun(daftar_akun_list):
    print("\n--- DAFTAR AKUN PEMBACA / PEMINJAM ---")
    username = input("Buat Username: ").strip().lower()
    if not username:
        print("[ERROR] Username tidak boleh kosong.")
        return

    for akun in daftar_akun_list:
        if akun.get("username", "").lower() == username:
            print(f"[ERROR] Username '{username}' sudah terdaftar.")
            return

    nama = input("Masukkan Nama Lengkap: ").strip()
    if not nama:
        print("[ERROR] Nama lengkap tidak boleh kosong.")
        return

    password = input("Buat Password: ").strip()
    if not password:
        print("[ERROR] Password tidak boleh kosong.")
        return

    akun_baru = {
        "username": username,
        "password": hash_password(password),
        "nama": nama,
        "role": "pembaca",
    }
    daftar_akun_list.append(akun_baru)
    simpan_akun(daftar_akun_list)
    print(f"[BERHASIL] Akun pembaca '{username}' ({nama}) berhasil dibuat. Silakan login.")


def login_page(daftar_akun_list):
    print("\n--- LOGIN PERPUSTAKAAN MINI ---")
    username = input("Username: ").strip().lower()
    password = input("Password: ").strip()
    pw_hash = hash_password(password)

    for akun in daftar_akun_list:
        if akun.get("username", "").lower() == username and akun.get("password") == pw_hash:
            print(f"[BERHASIL] Selamat datang, {akun.get('nama')} ({akun.get('role').upper()}).")
            return akun

    print("[ERROR] Username atau password salah.")
    return None


# 4. Menampilkan katalog
def tampilkan_katalog(katalog):
    print("\n" + "=" * 68)
    print(
        f"{'KODE':<8} | {'JUDUL BUKU':<28} | {'PENULIS':<18} | {'STOK':<4}"
    )
    print("=" * 68)
    for buku in katalog:
        print(
            f"{buku['kode']:<8} | {buku['judul']:<28} | {buku['penulis']:<18} | {buku['stok']:<4}"
        )
    print("=" * 68)


# 5. Meminjam buku + catat transaksi (Pembaca/Peminjam)
def pinjam_buku(katalog, daftar_pinjam, akun_aktif):
    tampilkan_katalog(katalog)
    kode_cari = input("Masukkan Kode Buku yang ingin dipinjam: ").strip().upper()

    for buku in katalog:
        if buku["kode"] == kode_cari:
            if buku["stok"] > 0:
                nama = akun_aktif.get("nama") or input("Masukkan Nama Peminjam: ").strip()
                if not nama:
                    print("[ERROR] Nama peminjam tidak boleh kosong.")
                    return

                buku["stok"] -= 1
                id_trx = f"TRX{len(daftar_pinjam) + 1:03d}"
                tanggal_pinjam = datetime.now().strftime(FORMAT_WAKTU)

                transaksi_baru = {
                    "id_trx": id_trx,
                    "kode_buku": buku["kode"],
                    "judul_buku": buku["judul"],
                    "username": akun_aktif.get("username"),
                    "peminjam": nama,
                    "tanggal_pinjam": tanggal_pinjam,
                    "tanggal_kembali": None,
                    "status": "Dipinjam",
                    "denda": 0,
                }

                daftar_pinjam.append(transaksi_baru)
                simpan_katalog(katalog)
                simpan_peminjaman(daftar_pinjam)

                print(
                    f"[BERHASIL] ID {id_trx}: Buku '{buku['judul']}' dipinjam oleh {nama} ({tanggal_pinjam})."
                )
                return
            else:
                print("[GAGAL] Maaf, stok buku ini sedang habis.")
                return

    print("[ERROR] Kode buku tidak ditemukan.")


# 6. Mengembalikan buku + hitung denda (Pembaca/Peminjam)
def kembalikan_buku(katalog, daftar_pinjam, akun_aktif):
    pinjaman_aktif = [
        t
        for t in daftar_pinjam
        if t.get("status") == "Dipinjam"
        and (
            t.get("username") == akun_aktif.get("username")
            or (t.get("username") is None and t.get("peminjam") == akun_aktif.get("nama"))
        )
    ]

    if not pinjaman_aktif:
        print("\n[INFO] Tidak ada buku yang sedang Anda pinjam saat ini.")
        return

    print("\n--- DAFTAR PEMINJAMAN AKTIF ANDA ---")
    for t in pinjaman_aktif:
        id_trx = t.get("id_trx", "-")
        peminjam = t.get("peminjam", "-")
        judul_buku = t.get("judul_buku", "-")
        kode_buku = t.get("kode_buku", "-")
        tgl_pinjam_str = t.get("tanggal_pinjam")

        if not tgl_pinjam_str:
            print(f"[PERINGATAN] Data {id_trx} tidak memiliki 'tanggal_pinjam' yang valid, dilewati.")
            continue

        print(
            f"ID: {id_trx} | Peminjam: {peminjam} | Buku: {judul_buku} ({kode_buku}) | Tgl Pinjam: {tgl_pinjam_str}"
        )

    id_input = input("Masukkan ID Transaksi yang dikembalikan: ").strip().upper()

    for t in pinjaman_aktif:
        if t.get("id_trx") == id_input and t.get("status") == "Dipinjam":
            tgl_pinjam_str = t.get("tanggal_pinjam")
            if not tgl_pinjam_str:
                print("[ERROR] Data transaksi tidak punya tanggal pinjam.")
                return

            tgl_pinjam = datetime.strptime(tgl_pinjam_str, FORMAT_WAKTU)
            tgl_kembali_dt = datetime.now()
            selisih_menit = int((tgl_kembali_dt - tgl_pinjam).total_seconds() // 60)

            menit_telat = max(0, selisih_menit - BATAS_MENIT)
            denda = menit_telat * DENDA_PER_MENIT

            t["status"] = "Dikembalikan"
            t["tanggal_kembali"] = tgl_kembali_dt.strftime(FORMAT_WAKTU)
            t["denda"] = denda

            # Tambah stok buku kembali
            for buku in katalog:
                if buku.get("kode") == t.get("kode_buku"):
                    buku["stok"] = buku.get("stok", 0) + 1
                    break

            simpan_katalog(katalog)
            simpan_peminjaman(daftar_pinjam)

            print(
                f"\n[BERHASIL] Buku '{t.get('judul_buku', '-')}' telah dikembalikan oleh {t.get('peminjam', '-')}."
            )
            print(f"Lama pinjam : {selisih_menit} menit (Batas: {BATAS_MENIT} menit)")
            if menit_telat > 0:
                print(
                    f"Terlambat   : {menit_telat} menit -> Denda: Rp{denda:,}".replace(
                        ",", "."
                    )
                )
            else:
                print("Status Denda: Tepat waktu (Rp0)")
            return

    print("[ERROR] ID Transaksi tidak ditemukan pada daftar pinjaman aktif Anda.")


# 7. Menambahkan buku baru ke katalog (Admin)
def tambah_buku(katalog):
    print("\n--- TAMBAH BUKU BARU ---")
    kode = input("Masukkan Kode Buku (contoh: B004): ").strip().upper()
    if not kode:
        print("[ERROR] Kode buku tidak boleh kosong.")
        return

    for buku in katalog:
        if buku["kode"].upper() == kode:
            print(f"[ERROR] Kode buku '{kode}' sudah terdaftar.")
            return

    judul = input("Masukkan Judul Buku: ").strip()
    if not judul:
        print("[ERROR] Judul buku tidak boleh kosong.")
        return

    penulis = input("Masukkan Nama Penulis: ").strip()
    if not penulis:
        print("[ERROR] Nama penulis tidak boleh kosong.")
        return

    try:
        stok = int(input("Masukkan Jumlah Stok Awal: ").strip())
        if stok < 0:
            print("[ERROR] Stok awal tidak boleh negatif.")
            return
    except ValueError:
        print("[ERROR] Stok harus berupa angka bulat.")
        return

    buku_baru = {
        "kode": kode,
        "judul": judul,
        "penulis": penulis,
        "stok": stok,
    }
    katalog.append(buku_baru)
    simpan_katalog(katalog)
    print(f"[BERHASIL] Buku '{judul}' ({kode}) dengan stok {stok} berhasil ditambahkan.")


# 8. Menambahkan stok buku yang sudah ada (Admin)
def tambah_stok(katalog):
    tampilkan_katalog(katalog)
    kode_cari = input("Masukkan Kode Buku yang ingin ditambah stoknya: ").strip().upper()

    for buku in katalog:
        if buku["kode"].upper() == kode_cari:
            try:
                jumlah_tambah = int(input("Masukkan Jumlah Stok Tambahan: ").strip())
                if jumlah_tambah <= 0:
                    print("[ERROR] Jumlah tambahan harus lebih dari 0.")
                    return
            except ValueError:
                print("[ERROR] Jumlah tambahan harus berupa angka bulat.")
                return

            buku["stok"] += jumlah_tambah
            simpan_katalog(katalog)
            print(
                f"[BERHASIL] Stok '{buku['judul']}' ({buku['kode']}) bertambah {jumlah_tambah}. Total stok sekarang: {buku['stok']}."
            )
            return

    print("[ERROR] Kode buku tidak ditemukan.")


# 8b. Menghapus buku dari katalog (Admin)
def hapus_buku(katalog, daftar_pinjam):
    tampilkan_katalog(katalog)
    kode_hapus = input("Masukkan Kode Buku yang ingin dihapus: ").strip().upper()

    for idx, buku in enumerate(katalog):
        if buku["kode"].upper() == kode_hapus:
            sedang_dipinjam = any(
                t.get("kode_buku") == buku["kode"] and t.get("status") == "Dipinjam"
                for t in daftar_pinjam
            )
            if sedang_dipinjam:
                print(
                    f"[GAGAL] Buku '{buku['judul']}' ({buku['kode']}) masih berstatus Dipinjam, tidak bisa dihapus."
                )
                return

            konfirmasi = input(
                f"Yakin ingin menghapus buku '{buku['judul']}' ({buku['kode']})? (y/n): "
            ).strip().lower()
            if konfirmasi == "y":
                buku_terhapus = katalog.pop(idx)
                simpan_katalog(katalog)
                print(
                    f"[BERHASIL] Buku '{buku_terhapus['judul']}' ({buku_terhapus['kode']}) telah dihapus."
                )
            else:
                print("[INFO] Penghapusan buku dibatalkan.")
            return

    print("[ERROR] Kode buku tidak ditemukan.")


# 9a. Menu Admin
def menu_admin(katalog, daftar_pinjam, akun_aktif):
    while True:
        print(f"\n=== MENU ADMIN - {akun_aktif.get('nama')} ===")
        print("1. Lihat Katalog Buku")
        print("2. Tambah Buku Baru")
        print("3. Tambah Stok Buku")
        print("4. Hapus Buku")
        print("5. Logout")

        pilihan = input("Pilih menu (1-5): ").strip()

        if pilihan == "1":
            tampilkan_katalog(katalog)
        elif pilihan == "2":
            tambah_buku(katalog)
        elif pilihan == "3":
            tambah_stok(katalog)
        elif pilihan == "4":
            hapus_buku(katalog, daftar_pinjam)
        elif pilihan == "5":
            print("[INFO] Anda telah logout dari halaman Admin.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")


# 9b. Menu Pembaca / Peminjam
def menu_pembaca(katalog, daftar_pinjam, akun_aktif):
    while True:
        print(f"\n=== MENU PEMBACA / PEMINJAM - {akun_aktif.get('nama')} ===")
        print("1. Lihat Katalog Buku")
        print("2. Pinjam Buku")
        print("3. Kembalikan Buku")
        print("4. Logout")

        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == "1":
            tampilkan_katalog(katalog)
        elif pilihan == "2":
            pinjam_buku(katalog, daftar_pinjam, akun_aktif)
        elif pilihan == "3":
            kembalikan_buku(katalog, daftar_pinjam, akun_aktif)
        elif pilihan == "4":
            print("[INFO] Anda telah logout dari halaman Pembaca.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")


# 9. Halaman Awal / Login / Daftar Akun
def main():
    katalog = muat_katalog()
    daftar_pinjam = muat_peminjaman()
    daftar_akun_list = muat_akun()

    while True:
        print("\n=== PERPUSTAKAAN MINI (SDGs 4: LITERASI UNTUK SEMUA) ===")
        print("1. Login (Admin / Pembaca)")
        print("2. Daftar Akun Pembaca")
        print("3. Keluar")

        pilihan = input("Pilih menu (1-3): ").strip()

        if pilihan == "1":
            akun_aktif = login_page(daftar_akun_list)
            if akun_aktif:
                if akun_aktif.get("role") == "admin":
                    menu_admin(katalog, daftar_pinjam, akun_aktif)
                else:
                    menu_pembaca(katalog, daftar_pinjam, akun_aktif)
        elif pilihan == "2":
            daftar_akun(daftar_akun_list)
        elif pilihan == "3":
            print("Terima kasih telah menggunakan sistem perpustakaan mini!")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")


if __name__ == "__main__":
    main()