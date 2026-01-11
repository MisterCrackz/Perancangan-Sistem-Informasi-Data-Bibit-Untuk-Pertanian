# This Python file uses the following encoding: utf-8
import sys
import sqlite3
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox, QHeaderView
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, QIODevice

class StaffApp(QWidget):
    def __init__(self):
        super().__init__()
        self.load_ui()
        self.init_db()
        self.setup_connections()
        self.load_data()  # Muat data saat aplikasi pertama kali dibuka

    def load_ui(self):
        """Memuat file UI dan konfigurasi tabel"""
        loader = QUiLoader()
        path = "data_staff.ui"
        ui_file = QFile(path)

        if not ui_file.open(QIODevice.ReadOnly):
            print(f"Cannot open {path}: {ui_file.errorString()}")
            sys.exit(-1)

        self.ui = loader.load(ui_file, self)
        ui_file.close()

        # Set layout utama
        self.setLayout(self.ui.layout())
        self.setWindowTitle(self.ui.windowTitle())

        # Konfigurasi Header Tabel (5 Kolom sesuai gambar)
        self.ui.tableWidget.setColumnCount(5)
        self.ui.tableWidget.setHorizontalHeaderLabels([
            "NIP", "Nama Staf", "Jabatan", "Status Pegawai", "Golongan"
        ])

        # Agar kolom tabel menyesuaikan lebar window
        header = self.ui.tableWidget.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)

    def init_db(self):
        """Membuat database dan tabel jika belum ada"""
        self.conn = sqlite3.connect("database_staff.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS data_staff (
                nip TEXT PRIMARY KEY,
                nama_staf TEXT,
                jabatan TEXT,
                status_pegawai TEXT,
                golongan TEXT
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
        self.ui.lineEditNIP.clear()
        self.ui.lineEditNamaStaf.clear()
        self.ui.lineEditJabatan.clear()
        self.ui.lineEditStatus.clear()
        self.ui.lineEditGolongan.clear()

        # Pastikan NIP bisa diedit kembali (jika sebelumnya mode edit)
        self.ui.lineEditNIP.setReadOnly(False)
        self.ui.lineEditNIP.setFocus()

    def save_data(self):
        """Menyimpan data baru"""
        nip = self.ui.lineEditNIP.text()
        nama = self.ui.lineEditNamaStaf.text()
        jabatan = self.ui.lineEditJabatan.text()
        status = self.ui.lineEditStatus.text()
        golongan = self.ui.lineEditGolongan.text()

        if not nip or not nama:
            QMessageBox.warning(self, "Peringatan", "NIP dan Nama Staf wajib diisi!")
            return

        try:
            self.cursor.execute("""
                INSERT INTO data_staff (nip, nama_staf, jabatan, status_pegawai, golongan)
                VALUES (?, ?, ?, ?, ?)
            """, (nip, nama, jabatan, status, golongan))
            self.conn.commit()
            QMessageBox.information(self, "Sukses", "Data Staf berhasil disimpan!")
            self.clear_inputs()
            self.load_data()
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Error", "NIP sudah terdaftar! Gunakan NIP lain.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Terjadi kesalahan: {e}")

    def load_data(self):
        """Menampilkan data ke tabel"""
        self.ui.tableWidget.setRowCount(0) # Kosongkan tabel dulu
        self.cursor.execute("SELECT * FROM data_staff")
        data = self.cursor.fetchall()

        for row_idx, row_data in enumerate(data):
            self.ui.tableWidget.insertRow(row_idx)
            for col_idx, col_data in enumerate(row_data):
                self.ui.tableWidget.setItem(row_idx, col_idx, QTableWidgetItem(str(col_data)))

    def on_table_click(self, row, column):
        """Saat baris diklik, data masuk ke form input untuk diedit"""
        self.ui.lineEditNIP.setText(self.ui.tableWidget.item(row, 0).text())
        self.ui.lineEditNamaStaf.setText(self.ui.tableWidget.item(row, 1).text())
        self.ui.lineEditJabatan.setText(self.ui.tableWidget.item(row, 2).text())
        self.ui.lineEditStatus.setText(self.ui.tableWidget.item(row, 3).text())
        self.ui.lineEditGolongan.setText(self.ui.tableWidget.item(row, 4).text())

        # Kunci NIP agar Primary Key tidak diubah sembarangan saat edit
        self.ui.lineEditNIP.setReadOnly(True)

    def update_data(self):
        """Mengupdate data berdasarkan NIP"""
        nip = self.ui.lineEditNIP.text()
        nama = self.ui.lineEditNamaStaf.text()
        jabatan = self.ui.lineEditJabatan.text()
        status = self.ui.lineEditStatus.text()
        golongan = self.ui.lineEditGolongan.text()

        if not nip:
            QMessageBox.warning(self, "Peringatan", "Pilih data dari tabel terlebih dahulu!")
            return

        try:
            self.cursor.execute("""
                UPDATE data_staff SET
                nama_staf=?, jabatan=?, status_pegawai=?, golongan=?
                WHERE nip=?
            """, (nama, jabatan, status, golongan, nip))
            self.conn.commit()
            QMessageBox.information(self, "Sukses", "Data berhasil diperbarui!")
            self.clear_inputs() # Form bersih & NIP aktif lagi
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal update: {e}")

    def delete_data(self):
        """Menghapus data"""
        nip = self.ui.lineEditNIP.text()

        if not nip:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang ingin dihapus!")
            return

        confirm = QMessageBox.question(self, "Konfirmasi",
                                       f"Yakin ingin menghapus data staf NIP: {nip}?",
                                       QMessageBox.Yes | QMessageBox.No)

        if confirm == QMessageBox.Yes:
            try:
                self.cursor.execute("DELETE FROM data_staff WHERE nip=?", (nip,))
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

        # Mencari berdasarkan Nama Staf ATAU NIP
        query = "SELECT * FROM data_staff WHERE nama_staf LIKE ? OR nip LIKE ?"
        self.cursor.execute(query, (f'%{keyword}%', f'%{keyword}%'))
        data = self.cursor.fetchall()

        for row_idx, row_data in enumerate(data):
            self.ui.tableWidget.insertRow(row_idx)
            for col_idx, col_data in enumerate(row_data):
                self.ui.tableWidget.setItem(row_idx, col_idx, QTableWidgetItem(str(col_data)))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = StaffApp()
    window.show()
    sys.exit(app.exec())
