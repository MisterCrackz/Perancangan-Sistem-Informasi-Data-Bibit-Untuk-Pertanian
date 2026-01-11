import sqlite3
import os

print("--- MEMULAI PENGISIAN DATABASE ---")

# ==========================================
# 1. ISI DATA BIBIT (DARI PERTANIAN.SQL ANDA)
# ==========================================
print("1. Mengisi Data Bibit (Sesuai SQL Anda)...")
conn = sqlite3.connect("database_bibit.db") # Asumsi nama DB untuk bibit
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS bibit (
        kode_bibit TEXT PRIMARY KEY,
        nama_bibit TEXT,
        satuan TEXT,
        masuk INTEGER,
        keluar INTEGER,
        stok INTEGER
    )
""")
# Data diambil persis dari file pertanian.sql yang anda upload
data_bibit_asli = [
    ('B001', 'Bibit Padi Ciherang', 'Kg', 100, 20, 80),
    ('B002', 'Bibit Jagung Manis', 'Kg', 150, 30, 120),
    ('B003', 'Bibit Kedelai Unggul', 'Kg', 200, 50, 150),
    ('B004', 'Bibit Cabai Merah', 'Kg', 90, 10, 80),
    ('B005', 'Bibit Tomat Lokal', 'Kg', 120, 25, 95)
]
for d in data_bibit_asli:
    try:
        cursor.execute("INSERT INTO bibit (kode_bibit, nama_bibit, satuan, masuk, keluar, stok) VALUES (?,?,?,?,?,?)", d)
    except sqlite3.IntegrityError:
        pass # Skip jika data sudah ada
conn.commit()
conn.close()


# ==========================================
# 2. ISI DATA KELOMPOK (BARU)
# ==========================================
print("2. Mengisi Data Kelompok...")
conn = sqlite3.connect("database_kelompok.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS data_kelompok (
        no_kelompok TEXT PRIMARY KEY,
        nama_kelompok TEXT,
        kel_desa TEXT,
        tahun_bentuk TEXT,
        jumlah_anggota INTEGER,
        luas_lahan TEXT,
        ketua_kelompok TEXT
    )
""")
data_kelompok = [
    ("K001", "Tani Makmur", "Desa Sukamaju", "2018", 25, "10 Ha", "Budi Santoso"),
    ("K002", "Sawah Hijau", "Kelurahan Baru", "2020", 30, "15 Ha", "Ahmad Yani"),
    ("K003", "Harapan Jaya", "Desa Mekar", "2019", 20, "8 Ha", "Siti Aminah")
]
for d in data_kelompok:
    try:
        cursor.execute("INSERT INTO data_kelompok VALUES (?,?,?,?,?,?,?)", d)
    except sqlite3.IntegrityError:
        pass
conn.commit()
conn.close()


# ==========================================
# 3. ISI DATA DESA (BARU)
# ==========================================
print("3. Mengisi Data Desa...")
conn = sqlite3.connect("database_desa.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS data_desa (
        kode_wilayah TEXT PRIMARY KEY,
        nama_desa TEXT,
        kepala_wilayah TEXT
    )
""")
data_desa = [
    ("3301", "Desa Sukamaju", "Kepala Desa Rahmat"),
    ("3302", "Kelurahan Baru", "Lurah Hartono"),
    ("3303", "Desa Mekar", "Kepala Desa Yudi")
]
for d in data_desa:
    try:
        cursor.execute("INSERT INTO data_desa VALUES (?,?,?)", d)
    except sqlite3.IntegrityError:
        pass
conn.commit()
conn.close()


# ==========================================
# 4. ISI DATA JENIS PROPOSAL (BARU)
# ==========================================
print("4. Mengisi Data Jenis Proposal...")
conn = sqlite3.connect("database_jenis_proposal.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS data_jenis_proposal (
        kd_proposal TEXT PRIMARY KEY,
        jenis_proposal TEXT
    )
""")
data_prop = [
    ("P001", "Pengadaan Pupuk"),
    ("P002", "Bantuan Bibit"),
    ("P003", "Alat Mesin Pertanian")
]
for d in data_prop:
    try:
        cursor.execute("INSERT INTO data_jenis_proposal VALUES (?,?)", d)
    except sqlite3.IntegrityError:
        pass
conn.commit()
conn.close()


# ==========================================
# 5. ISI DATA STAFF (BARU)
# ==========================================
print("5. Mengisi Data Staf...")
conn = sqlite3.connect("database_staff.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS data_staff (
        nip TEXT PRIMARY KEY,
        nama_staf TEXT,
        jabatan TEXT,
        status_pegawai TEXT,
        golongan TEXT
    )
""")
data_staff = [
    ("19850101", "Dr. Irwan Suherman", "Penyuluh Pertanian", "PNS", "IV/a"),
    ("19900202", "Sari Indah, S.P.", "Staf Administrasi", "Honorer", "-"),
    ("19880505", "Joko Widodo, S.Tr", "Teknisi Lapangan", "PNS", "III/c")
]
for d in data_staff:
    try:
        cursor.execute("INSERT INTO data_staff VALUES (?,?,?,?,?)", d)
    except sqlite3.IntegrityError:
        pass
conn.commit()
conn.close()


# ==========================================
# 6. ISI DATA BIBIT MASUK (FORM BARU)
# ==========================================
print("6. Mengisi Data Proses Bibit Masuk...")
conn = sqlite3.connect("database_bibit_masuk.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS bibit_masuk (
        no_bibit_masuk TEXT PRIMARY KEY,
        tanggal TEXT,
        bibit_dari TEXT,
        kode_bibit TEXT,
        jumlah_bibit INTEGER
    )
""")
data_bm = [
    ("BM-001", "01/01/2026", "Dinas Pertanian Pusat", "B001", 500),
    ("BM-002", "05/01/2026", "PT. Benih Unggul", "B002", 300)
]
for d in data_bm:
    try:
        cursor.execute("INSERT INTO bibit_masuk VALUES (?,?,?,?,?)", d)
    except sqlite3.IntegrityError:
        pass
conn.commit()
conn.close()


# ==========================================
# 7. ISI DATA TRANSAKSI (FORM BARU)
# ==========================================
print("7. Mengisi Data Transaksi...")
conn = sqlite3.connect("database_transaksi.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS data_transaksi (
        no_transaksi TEXT PRIMARY KEY,
        tanggal TEXT,
        jenis_prop_1 TEXT,
        jenis_prop_2 TEXT,
        no_kelompok TEXT,
        kode_bibit TEXT,
        jumlah_bibit INTEGER,
        staf_ppl_1 TEXT,
        staf_ppl_2 TEXT
    )
""")
data_trx = [
    ("TRX-001", "10/01/2026", "P002", "Bantuan Bibit", "K001", "B001", 100, "19850101", "Dr. Irwan"),
    ("TRX-002", "11/01/2026", "P001", "Pengadaan Pupuk", "K002", "P001", 50, "19880505", "Joko")
]
for d in data_trx:
    try:
        cursor.execute("INSERT INTO data_transaksi VALUES (?,?,?,?,?,?,?,?,?)", d)
    except sqlite3.IntegrityError:
        pass
conn.commit()
conn.close()

print("\n--- SELESAI! SEMUA DATABASE SUDAH TERISI ---")
print("Silakan jalankan main.py sekarang.")# This Python file uses the following encoding: utf-8

# if __name__ == "__main__":
#     pass
