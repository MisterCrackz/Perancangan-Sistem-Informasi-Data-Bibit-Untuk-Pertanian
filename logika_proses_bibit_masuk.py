# This Python file uses the following encoding: utf-8
import sys
import sqlite3
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox, QHeaderView
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, QIODevice, QDate

class BibitMasukApp(QWidget):
    def __init__(self):
        super().__init__()
        self.load_ui()
        self.init_db()
        self.setup_connections()
        self.load_data()  # Muat data ke tabel view saat aplikasi dibuka

    def load_ui(self):
        """Memuat file UI dan konfigurasi tabel"""
        loader = QUiLoader()
        path = "proses_bibit_masuk.ui"
        ui_file = QFile(path)

        if not ui_file.open(QIODevice.ReadOnly):
            print(f"Cannot open {path}: {ui_file.errorString()}")
            sys.exit(-1)

        self.ui = loader.load(ui_file, self)
        ui_file.close()

        self.setLayout(self.ui.layout())
        self.setWindowTitle(self.ui.windowTitle())

        # --- Konfigurasi Tabel View (Tabel Besar di Bawah) ---
        self.ui.tableWidgetMain.setColumnCount(5)
        self.ui.tableWidgetMain.setHorizontalHeaderLabels([
            "No Bibit Masuk", "Tanggal", "Bibit Dari", "Kode Bibit", "Jumlah"
        ])
        header_main = self.ui.tableWidgetMain.horizontalHeader()
        header_main.setSectionResizeMode(QHeaderView.Stretch)

        # --- Konfigurasi Tabel Detail (Tabel Kecil di Form Input) ---
        # Tabel ini biasanya untuk preview data master, kita set kolomnya sesuai gambar
        self.ui.tableWidgetDetail.setColumnCount(3)
        self.ui.tableWidgetDetail.setHorizontalHeaderLabels([
            "Nama Bibit", "Bibit Masuk", "Stok Bibit"
        ])
        header_detail = self.ui.tableWidgetDetail.horizontalHeader()
        header_detail.setSectionResizeMode(QHeaderView.Stretch)
        # Set tinggi baris default agar terlihat rapi
        self.ui.tableWidgetDetail.verticalHeader().setDefaultSectionSize(30)

    def init_db(self):
        """Membuat database dan tabel transaksi jika belum ada"""
        self.conn = sqlite3.connect("database_bibit_masuk.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS bibit_masuk (
                no_bibit_masuk TEXT PRIMARY KEY,
                tanggal TEXT,
                bibit_dari TEXT,
                kode_bibit TEXT,
                jumlah_bibit INTEGER
            )
        """)
        self.conn.commit()

    def setup_connections(self):
        """Menghubungkan tombol UI dengan fungsi Python"""
        # Tombol Bagian Atas
        self.ui.btnNew.clicked.connect(self.clear_inputs)
        self.ui.btnSave.clicked.connect(self.save_data)
        self.ui.btnView.clicked.connect(self.load_data)
        self.ui.btnBackTop.clicked.connect(self.close)

        # Tombol Bagian Bawah
        self.ui.btnEdit.clicked.connect(self.update_data)
        self.ui.btnDel.clicked.connect(self.delete_data)
        self.ui.btnBackBot.clicked.connect(self.close)

        # Interaksi Tabel
        self.ui.tableWidgetMain.cellClicked.connect(self.on_table_click)
        self.ui.lineEditSearch.textChanged.connect(self.search_data)

        # Simulasi interaksi form (opsional): Saat mengisi jumlah, update tabel detail
        self.ui.lineEditJumlahBibit.textChanged.connect(self.update_preview_detail)

    # --- FUNGSI LOGIKA (CRUD) ---

    def clear_inputs(self):
        """Membersihkan form input"""
        self.ui.lineEditNoBibitMasuk.clear()
        self.ui.lineEditTanggal.clear()
        self.ui.lineEditBibitDari.clear()
        self.ui.lineEditKodeBibit.clear()
        self.ui.lineEditJumlahBibit.clear()

        # Reset tabel detail
        self.ui.tableWidgetDetail.setRowCount(0)

        # Reset mode readonly
        self.ui.lineEditNoBibitMasuk.setReadOnly(False)
        self.ui.lineEditNoBibitMasuk.setFocus()

    def update_preview_detail(self):
        """
        Fungsi tambahan untuk menampilkan data ke tabel kecil (preview)
        saat user mengetik jumlah bibit.
        """
        jumlah = self.ui.lineEditJumlahBibit.text()
        kode = self.ui.lineEditKodeBibit.text()

        # Karena kita belum punya database Master Bibit, kita simulasi saja
        # Di aplikasi nyata, ini akan mengambil Nama & Stok dari tabel Master Bibit
        if jumlah and kode:
            self.ui.tableWidgetDetail.setRowCount(1)
            self.ui.tableWidgetDetail.setItem(0, 0, QTableWidgetItem("Nama Bibit Demo")) # Dummy Name
            self.ui.tableWidgetDetail.setItem(0, 1, QTableWidgetItem(jumlah))
            self.ui.tableWidgetDetail.setItem(0, 2, QTableWidgetItem("100")) # Dummy Stok
        else:
            self.ui.tableWidgetDetail.setRowCount(0)

    def save_data(self):
        """Menyimpan data transaksi baru"""
        no = self.ui.lineEditNoBibitMasuk.text()
        tgl = self.ui.lineEditTanggal.text()
        dari = self.ui.lineEditBibitDari.text()
        kode = self.ui.lineEditKodeBibit.text()
        jml = self.ui.lineEditJumlahBibit.text()

        if not no or not kode or not jml:
            QMessageBox.warning(self, "Peringatan", "No Bibit, Kode Bibit, dan Jumlah wajib diisi!")
            return

        try:
            self.cursor.execute("""
                INSERT INTO bibit_masuk (no_bibit_masuk, tanggal, bibit_dari, kode_bibit, jumlah_bibit)
                VALUES (?, ?, ?, ?, ?)
            """, (no, tgl, dari, kode, jml))
            self.conn.commit()
            QMessageBox.information(self, "Sukses", "Data Transaksi berhasil disimpan!")
            self.clear_inputs()
            self.load_data()
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Error", "No Bibit Masuk sudah ada! Gunakan nomor lain.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Terjadi kesalahan: {e}")

    def load_data(self):
        """Menampilkan data ke tabel utama (View Informasi)"""
        self.ui.tableWidgetMain.setRowCount(0)
        self.cursor.execute("SELECT * FROM bibit_masuk")
        data = self.cursor.fetchall()

        for row_idx, row_data in enumerate(data):
            self.ui.tableWidgetMain.insertRow(row_idx)
            for col_idx, col_data in enumerate(row_data):
                self.ui.tableWidgetMain.setItem(row_idx, col_idx, QTableWidgetItem(str(col_data)))

    def on_table_click(self, row, column):
        """Saat baris tabel diklik, isi form input (Mode Edit)"""
        self.ui.lineEditNoBibitMasuk.setText(self.ui.tableWidgetMain.item(row, 0).text())
        self.ui.lineEditTanggal.setText(self.ui.tableWidgetMain.item(row, 1).text())
        self.ui.lineEditBibitDari.setText(self.ui.tableWidgetMain.item(row, 2).text())
        self.ui.lineEditKodeBibit.setText(self.ui.tableWidgetMain.item(row, 3).text())
        self.ui.lineEditJumlahBibit.setText(self.ui.tableWidgetMain.item(row, 4).text())

        # Trigger update tabel detail
        self.update_preview_detail()

        # Kunci Primary Key
        self.ui.lineEditNoBibitMasuk.setReadOnly(True)

    def update_data(self):
        """Mengupdate data berdasarkan No Bibit Masuk"""
        no = self.ui.lineEditNoBibitMasuk.text()
        tgl = self.ui.lineEditTanggal.text()
        dari = self.ui.lineEditBibitDari.text()
        kode = self.ui.lineEditKodeBibit.text()
        jml = self.ui.lineEditJumlahBibit.text()

        if not no:
            QMessageBox.warning(self, "Peringatan", "Pilih data dari tabel terlebih dahulu!")
            return

        try:
            self.cursor.execute("""
                UPDATE bibit_masuk SET
                tanggal=?, bibit_dari=?, kode_bibit=?, jumlah_bibit=?
                WHERE no_bibit_masuk=?
            """, (tgl, dari, kode, jml, no))
            self.conn.commit()
            QMessageBox.information(self, "Sukses", "Data berhasil diperbarui!")
            self.clear_inputs()
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal update: {e}")

    def delete_data(self):
        """Menghapus data"""
        no = self.ui.lineEditNoBibitMasuk.text()

        if not no:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang ingin dihapus!")
            return

        confirm = QMessageBox.question(self, "Konfirmasi",
                                       f"Yakin ingin menghapus No Transaksi: {no}?",
                                       QMessageBox.Yes | QMessageBox.No)

        if confirm == QMessageBox.Yes:
            try:
                self.cursor.execute("DELETE FROM bibit_masuk WHERE no_bibit_masuk=?", (no,))
                self.conn.commit()
                QMessageBox.information(self, "Sukses", "Data berhasil dihapus.")
                self.clear_inputs()
                self.load_data()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Gagal hapus: {e}")

    def search_data(self):
        """Pencarian data"""
        keyword = self.ui.lineEditSearch.text()
        self.ui.tableWidgetMain.setRowCount(0)

        query = "SELECT * FROM bibit_masuk WHERE no_bibit_masuk LIKE ? OR kode_bibit LIKE ?"
        self.cursor.execute(query, (f'%{keyword}%', f'%{keyword}%'))
        data = self.cursor.fetchall()

        for row_idx, row_data in enumerate(data):
            self.ui.tableWidgetMain.insertRow(row_idx)
            for col_idx, col_data in enumerate(row_data):
                self.ui.tableWidgetMain.setItem(row_idx, col_idx, QTableWidgetItem(str(col_data)))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BibitMasukApp()
    window.show()
    sys.exit(app.exec())
