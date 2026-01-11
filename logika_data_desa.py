# This Python file uses the following encoding: utf-8
import sys
import sqlite3
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox, QHeaderView
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, QIODevice

class DesaApp(QWidget):
    def __init__(self):
        super().__init__()
        self.load_ui()
        self.init_db()
        self.setup_connections()
        self.load_data()  # Muat data saat aplikasi pertama kali dibuka

    def load_ui(self):
        """Memuat file UI dan konfigurasi awal tabel"""
        loader = QUiLoader()
        path = "data_desa.ui"
        ui_file = QFile(path)

        if not ui_file.open(QIODevice.ReadOnly):
            print(f"Cannot open {path}: {ui_file.errorString()}")
            sys.exit(-1)

        self.ui = loader.load(ui_file, self)
        ui_file.close()

        # Set layout utama
        self.setLayout(self.ui.layout())
        self.setWindowTitle(self.ui.windowTitle())

        # Konfigurasi Header Tabel (3 Kolom sesuai gambar)
        self.ui.tableWidget.setColumnCount(3)
        self.ui.tableWidget.setHorizontalHeaderLabels([
            "Kode Wilayah", "Nama Kel/Desa", "Kepala Wilayah"
        ])

        # Agar kolom tabel menyesuaikan lebar window
        header = self.ui.tableWidget.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)

    def init_db(self):
        """Membuat database dan tabel jika belum ada"""
        self.conn = sqlite3.connect("database_desa.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS data_desa (
                kode_wilayah TEXT PRIMARY KEY,
                nama_desa TEXT,
                kepala_wilayah TEXT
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

        # Interaksi Tabel & Pencarian
        self.ui.tableWidget.cellClicked.connect(self.on_table_click)
        self.ui.lineEditSearch.textChanged.connect(self.search_data)

    # --- FUNGSI LOGIKA (CRUD) ---

    def clear_inputs(self):
        """Membersihkan form input"""
        self.ui.lineEditKodeWilayah.clear()
        self.ui.lineEditNamaDesa.clear()
        self.ui.lineEditKepalaWilayah.clear()

        # Pastikan Kode Wilayah bisa diedit kembali (jika sebelumnya mode edit)
        self.ui.lineEditKodeWilayah.setReadOnly(False)
        self.ui.lineEditKodeWilayah.setFocus()

    def save_data(self):
        """Menyimpan data baru"""
        kode = self.ui.lineEditKodeWilayah.text()
        nama = self.ui.lineEditNamaDesa.text()
        kepala = self.ui.lineEditKepalaWilayah.text()

        if not kode or not nama:
            QMessageBox.warning(self, "Peringatan", "Kode Wilayah dan Nama Desa wajib diisi!")
            return

        try:
            self.cursor.execute("""
                INSERT INTO data_desa (kode_wilayah, nama_desa, kepala_wilayah)
                VALUES (?, ?, ?)
            """, (kode, nama, kepala))
            self.conn.commit()
            QMessageBox.information(self, "Sukses", "Data Desa berhasil disimpan!")
            self.clear_inputs()
            self.load_data()
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Error", "Kode Wilayah sudah ada! Gunakan kode lain.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Terjadi kesalahan: {e}")

    def load_data(self):
        """Menampilkan data ke tabel"""
        self.ui.tableWidget.setRowCount(0) # Kosongkan tabel dulu
        self.cursor.execute("SELECT * FROM data_desa")
        data = self.cursor.fetchall()

        for row_idx, row_data in enumerate(data):
            self.ui.tableWidget.insertRow(row_idx)
            for col_idx, col_data in enumerate(row_data):
                self.ui.tableWidget.setItem(row_idx, col_idx, QTableWidgetItem(str(col_data)))

    def on_table_click(self, row, column):
        """Saat baris diklik, data masuk ke form input untuk diedit"""
        self.ui.lineEditKodeWilayah.setText(self.ui.tableWidget.item(row, 0).text())
        self.ui.lineEditNamaDesa.setText(self.ui.tableWidget.item(row, 1).text())
        self.ui.lineEditKepalaWilayah.setText(self.ui.tableWidget.item(row, 2).text())

        # Kunci Kode Wilayah agar Primary Key tidak diubah sembarangan
        self.ui.lineEditKodeWilayah.setReadOnly(True)

    def update_data(self):
        """Mengupdate data berdasarkan Kode Wilayah"""
        kode = self.ui.lineEditKodeWilayah.text()
        nama = self.ui.lineEditNamaDesa.text()
        kepala = self.ui.lineEditKepalaWilayah.text()

        if not kode:
            QMessageBox.warning(self, "Peringatan", "Pilih data dari tabel terlebih dahulu!")
            return

        try:
            self.cursor.execute("""
                UPDATE data_desa SET
                nama_desa=?, kepala_wilayah=?
                WHERE kode_wilayah=?
            """, (nama, kepala, kode))
            self.conn.commit()
            QMessageBox.information(self, "Sukses", "Data berhasil diperbarui!")
            self.clear_inputs() # Form bersih & Kode Wilayah aktif lagi
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal update: {e}")

    def delete_data(self):
        """Menghapus data"""
        kode = self.ui.lineEditKodeWilayah.text()

        if not kode:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang ingin dihapus!")
            return

        confirm = QMessageBox.question(self, "Konfirmasi",
                                       f"Yakin ingin menghapus data wilayah {kode}?",
                                       QMessageBox.Yes | QMessageBox.No)

        if confirm == QMessageBox.Yes:
            try:
                self.cursor.execute("DELETE FROM data_desa WHERE kode_wilayah=?", (kode,))
                self.conn.commit()
                QMessageBox.information(self, "Sukses", "Data berhasil dihapus.")
                self.clear_inputs()
                self.load_data()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Gagal hapus: {e}")

    def search_data(self):
        """Pencarian data (Live Search)"""
        keyword = self.ui.lineEditSearch.text()
        self.ui.tableWidget.setRowCount(0)

        query = "SELECT * FROM data_desa WHERE nama_desa LIKE ? OR kode_wilayah LIKE ?"
        self.cursor.execute(query, (f'%{keyword}%', f'%{keyword}%'))
        data = self.cursor.fetchall()

        for row_idx, row_data in enumerate(data):
            self.ui.tableWidget.insertRow(row_idx)
            for col_idx, col_data in enumerate(row_data):
                self.ui.tableWidget.setItem(row_idx, col_idx, QTableWidgetItem(str(col_data)))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DesaApp()
    window.show()
    sys.exit(app.exec())
