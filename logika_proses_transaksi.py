# This Python file uses the following encoding: utf-8
import sys
import sqlite3
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox, QHeaderView
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, QIODevice

class TransaksiApp(QWidget):
    def __init__(self):
        super().__init__()
        self.load_ui()
        self.init_db()
        self.setup_connections()
        self.load_data()  # Muat data saat aplikasi dibuka

    def load_ui(self):
        """Memuat file UI dan konfigurasi tabel"""
        loader = QUiLoader()
        path = "proses_transaksi.ui"
        ui_file = QFile(path)

        if not ui_file.open(QIODevice.ReadOnly):
            print(f"Cannot open {path}: {ui_file.errorString()}")
            sys.exit(-1)

        self.ui = loader.load(ui_file, self)
        ui_file.close()

        self.setLayout(self.ui.layout())
        self.setWindowTitle(self.ui.windowTitle())

        # --- 1. Konfigurasi Tabel Utama (View Informasi - Bawah) ---
        self.ui.tableWidgetMain.setColumnCount(7)
        self.ui.tableWidgetMain.setHorizontalHeaderLabels([
            "No Transaksi", "Tanggal", "Jns Proposal", "Kelompok", "Kode Bibit", "Jumlah", "Staf PPL"
        ])
        self.ui.tableWidgetMain.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        # --- 2. Konfigurasi Tabel Detail Kelompok (Tabel Kecil 1) ---
        self.ui.tableDetailKelompok.setColumnCount(2)
        self.ui.tableDetailKelompok.setHorizontalHeaderLabels(["Nama Kelompok", "Jml Anggota"])
        self.ui.tableDetailKelompok.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.ui.tableDetailKelompok.verticalHeader().setVisible(False) # Sembunyikan nomor baris agar rapi

        # --- 3. Konfigurasi Tabel Detail Bibit (Tabel Kecil 2) ---
        self.ui.tableDetailBibit.setColumnCount(3)
        self.ui.tableDetailBibit.setHorizontalHeaderLabels(["Nama Bibit", "Bibit Keluar", "Stok Bibit"])
        self.ui.tableDetailBibit.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.ui.tableDetailBibit.verticalHeader().setVisible(False)

    def init_db(self):
        """Membuat database dan tabel transaksi"""
        self.conn = sqlite3.connect("database_transaksi.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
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
        self.conn.commit()

    def setup_connections(self):
        """Menghubungkan interaksi UI"""
        # Tombol Atas
        self.ui.btnNew.clicked.connect(self.clear_inputs)
        self.ui.btnSave.clicked.connect(self.save_data)
        self.ui.btnView.clicked.connect(self.load_data)
        self.ui.btnBackTop.clicked.connect(self.close)

        # Tombol Bawah
        self.ui.btnEdit.clicked.connect(self.update_data)
        self.ui.btnDel.clicked.connect(self.delete_data)
        self.ui.btnBackBot.clicked.connect(self.close)

        # Interaksi Tabel & Search
        self.ui.tableWidgetMain.cellClicked.connect(self.on_table_click)
        self.ui.lineEditSearch.textChanged.connect(self.search_data)

        # --- FITUR SIMULASI DETAIL (Live Preview) ---
        # Saat user mengetik No Kelompok atau Kode Bibit, tabel kecil akan terisi otomatis
        self.ui.lineEditNoKelompok.textChanged.connect(self.preview_kelompok)
        self.ui.lineEditKodeBibit.textChanged.connect(self.preview_bibit)
        self.ui.lineEditJumlahBibit.textChanged.connect(self.preview_bibit) # Update stok bibit keluar

    # --- FUNGSI PREVIEW / DETAIL (Simulasi Data Master) ---
    def preview_kelompok(self):
        """Menampilkan info kelompok di tabel kecil saat No Kelompok diisi"""
        if self.ui.lineEditNoKelompok.text():
            self.ui.tableDetailKelompok.setRowCount(1)
            # Data Dummy (Nantinya bisa ambil dari database Master Kelompok)
            self.ui.tableDetailKelompok.setItem(0, 0, QTableWidgetItem("Tani Makmur Jaya"))
            self.ui.tableDetailKelompok.setItem(0, 1, QTableWidgetItem("25 Orang"))
        else:
            self.ui.tableDetailKelompok.setRowCount(0)

    def preview_bibit(self):
        """Menampilkan info bibit di tabel kecil saat Kode Bibit/Jumlah diisi"""
        kode = self.ui.lineEditKodeBibit.text()
        jml = self.ui.lineEditJumlahBibit.text()

        if kode:
            self.ui.tableDetailBibit.setRowCount(1)
            # Data Dummy
            self.ui.tableDetailBibit.setItem(0, 0, QTableWidgetItem("Bibit Durian"))
            self.ui.tableDetailBibit.setItem(0, 1, QTableWidgetItem(jml if jml else "0"))
            self.ui.tableDetailBibit.setItem(0, 2, QTableWidgetItem("500")) # Stok Awal
        else:
            self.ui.tableDetailBibit.setRowCount(0)

    # --- FUNGSI CRUD ---

    def clear_inputs(self):
        """Reset form"""
        self.ui.lineEditNoTransaksi.clear()
        self.ui.lineEditTanggal.clear()
        self.ui.lineEditJenisProp1.clear()
        self.ui.lineEditJenisProp2.clear()
        self.ui.lineEditNoKelompok.clear()
        self.ui.lineEditKodeBibit.clear()
        self.ui.lineEditJumlahBibit.clear()
        self.ui.lineEditStaf1.clear()
        self.ui.lineEditStaf2.clear()

        # Reset tabel detail
        self.ui.tableDetailKelompok.setRowCount(0)
        self.ui.tableDetailBibit.setRowCount(0)

        self.ui.lineEditNoTransaksi.setReadOnly(False)
        self.ui.lineEditNoTransaksi.setFocus()

    def save_data(self):
        """Menyimpan data"""
        no_trans = self.ui.lineEditNoTransaksi.text()
        tgl = self.ui.lineEditTanggal.text()
        # Mengambil data dari 2 kolom input (kiri & kanan)
        prop1 = self.ui.lineEditJenisProp1.text()
        prop2 = self.ui.lineEditJenisProp2.text()
        no_kel = self.ui.lineEditNoKelompok.text()
        kode_bibit = self.ui.lineEditKodeBibit.text()
        jml = self.ui.lineEditJumlahBibit.text()
        staf1 = self.ui.lineEditStaf1.text()
        staf2 = self.ui.lineEditStaf2.text()

        if not no_trans or not no_kel:
            QMessageBox.warning(self, "Peringatan", "No Transaksi dan Kelompok wajib diisi!")
            return

        try:
            self.cursor.execute("""
                INSERT INTO data_transaksi
                (no_transaksi, tanggal, jenis_prop_1, jenis_prop_2, no_kelompok, kode_bibit, jumlah_bibit, staf_ppl_1, staf_ppl_2)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (no_trans, tgl, prop1, prop2, no_kel, kode_bibit, jml, staf1, staf2))
            self.conn.commit()
            QMessageBox.information(self, "Sukses", "Transaksi berhasil disimpan!")
            self.clear_inputs()
            self.load_data()
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Error", "No Transaksi sudah ada!")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error: {e}")

    def load_data(self):
        """Menampilkan data ke tabel utama"""
        self.ui.tableWidgetMain.setRowCount(0)
        self.cursor.execute("SELECT * FROM data_transaksi")
        data = self.cursor.fetchall()

        for row_idx, row_data in enumerate(data):
            self.ui.tableWidgetMain.insertRow(row_idx)

            # Mapping data kolom ke tabel
            # row_data: (no_trans, tgl, prop1, prop2, no_kel, kode_bibit, jml, staf1, staf2)

            # Kolom 1: No Transaksi
            self.ui.tableWidgetMain.setItem(row_idx, 0, QTableWidgetItem(str(row_data[0])))
            # Kolom 2: Tanggal
            self.ui.tableWidgetMain.setItem(row_idx, 1, QTableWidgetItem(str(row_data[1])))
            # Kolom 3: Jenis Proposal (Gabungan prop1 + prop2)
            self.ui.tableWidgetMain.setItem(row_idx, 2, QTableWidgetItem(f"{row_data[2]} - {row_data[3]}"))
            # Kolom 4: Kelompok
            self.ui.tableWidgetMain.setItem(row_idx, 3, QTableWidgetItem(str(row_data[4])))
            # Kolom 5: Kode Bibit
            self.ui.tableWidgetMain.setItem(row_idx, 4, QTableWidgetItem(str(row_data[5])))
            # Kolom 6: Jumlah
            self.ui.tableWidgetMain.setItem(row_idx, 5, QTableWidgetItem(str(row_data[6])))
            # Kolom 7: Staf (Gabungan staf1 + staf2)
            self.ui.tableWidgetMain.setItem(row_idx, 6, QTableWidgetItem(f"{row_data[7]} - {row_data[8]}"))

    def on_table_click(self, row, column):
        """Load data ke form edit"""
        no_trans = self.ui.tableWidgetMain.item(row, 0).text()

        # Ambil data lengkap dari DB berdasarkan PK (karena di tabel ada yang digabung)
        self.cursor.execute("SELECT * FROM data_transaksi WHERE no_transaksi=?", (no_trans,))
        res = self.cursor.fetchone()

        if res:
            self.ui.lineEditNoTransaksi.setText(res[0])
            self.ui.lineEditTanggal.setText(res[1])
            self.ui.lineEditJenisProp1.setText(res[2])
            self.ui.lineEditJenisProp2.setText(res[3])
            self.ui.lineEditNoKelompok.setText(res[4])
            self.ui.lineEditKodeBibit.setText(res[5])
            self.ui.lineEditJumlahBibit.setText(str(res[6]))
            self.ui.lineEditStaf1.setText(res[7])
            self.ui.lineEditStaf2.setText(res[8])

            self.ui.lineEditNoTransaksi.setReadOnly(True)
            self.preview_kelompok() # Refresh tabel kecil
            self.preview_bibit() # Refresh tabel kecil

    def update_data(self):
        """Update data"""
        no_trans = self.ui.lineEditNoTransaksi.text()

        if not no_trans:
            return

        try:
            self.cursor.execute("""
                UPDATE data_transaksi SET
                tanggal=?, jenis_prop_1=?, jenis_prop_2=?, no_kelompok=?,
                kode_bibit=?, jumlah_bibit=?, staf_ppl_1=?, staf_ppl_2=?
                WHERE no_transaksi=?
            """, (
                self.ui.lineEditTanggal.text(),
                self.ui.lineEditJenisProp1.text(),
                self.ui.lineEditJenisProp2.text(),
                self.ui.lineEditNoKelompok.text(),
                self.ui.lineEditKodeBibit.text(),
                self.ui.lineEditJumlahBibit.text(),
                self.ui.lineEditStaf1.text(),
                self.ui.lineEditStaf2.text(),
                no_trans
            ))
            self.conn.commit()
            QMessageBox.information(self, "Sukses", "Data berhasil diupdate!")
            self.clear_inputs()
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def delete_data(self):
        """Hapus data"""
        no_trans = self.ui.lineEditNoTransaksi.text()
        if not no_trans:
            QMessageBox.warning(self, "Info", "Pilih data dulu!")
            return

        if QMessageBox.question(self, "Hapus", "Yakin hapus data ini?") == QMessageBox.Yes:
            self.cursor.execute("DELETE FROM data_transaksi WHERE no_transaksi=?", (no_trans,))
            self.conn.commit()
            self.clear_inputs()
            self.load_data()

    def search_data(self):
        """Search Data"""
        key = self.ui.lineEditSearch.text()
        self.ui.tableWidgetMain.setRowCount(0)

        self.cursor.execute("""
            SELECT * FROM data_transaksi
            WHERE no_transaksi LIKE ? OR no_kelompok LIKE ?
        """, (f"%{key}%", f"%{key}%"))

        data = self.cursor.fetchall()
        for row_idx, row_data in enumerate(data):
            self.ui.tableWidgetMain.insertRow(row_idx)
            self.ui.tableWidgetMain.setItem(row_idx, 0, QTableWidgetItem(str(row_data[0])))
            self.ui.tableWidgetMain.setItem(row_idx, 1, QTableWidgetItem(str(row_data[1])))
            self.ui.tableWidgetMain.setItem(row_idx, 2, QTableWidgetItem(f"{row_data[2]} - {row_data[3]}"))
            self.ui.tableWidgetMain.setItem(row_idx, 3, QTableWidgetItem(str(row_data[4])))
            self.ui.tableWidgetMain.setItem(row_idx, 4, QTableWidgetItem(str(row_data[5])))
            self.ui.tableWidgetMain.setItem(row_idx, 5, QTableWidgetItem(str(row_data[6])))
            self.ui.tableWidgetMain.setItem(row_idx, 6, QTableWidgetItem(f"{row_data[7]} - {row_data[8]}"))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TransaksiApp()
    window.show()
    sys.exit(app.exec())
