# This Python file uses the following encoding: utf-8
import sys
import sqlite3
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox, QHeaderView
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, QIODevice

class KelompokApp(QWidget):
    def __init__(self):
        super().__init__()
        self.load_ui()
        self.init_db()
        self.setup_connections()
        self.load_data() # Muat data saat aplikasi dibuka

    def load_ui(self):
        loader = QUiLoader()
        path = "data_kelompok.ui"
        ui_file = QFile(path)

        if not ui_file.open(QIODevice.ReadOnly):
            print(f"Cannot open {path}: {ui_file.errorString()}")
            sys.exit(-1)

        self.ui = loader.load(ui_file, self)
        ui_file.close()

        # Atur layout agar UI menempel pada window utama
        self.setLayout(self.ui.layout())
        self.setWindowTitle(self.ui.windowTitle())

        # Konfigurasi Tabel
        self.ui.tableWidget.setColumnCount(7)
        self.ui.tableWidget.setHorizontalHeaderLabels([
            "No Kelompok", "Nama Kelompok", "Kel/Desa",
            "Tahun", "Jml Anggota", "Luas Lahan", "Ketua"
        ])
        # Agar kolom menyesuaikan lebar
        header = self.ui.tableWidget.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)

    def init_db(self):
        """Membuat database SQLite jika belum ada"""
        self.conn = sqlite3.connect("database_kelompok.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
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
        self.conn.commit()

    def setup_connections(self):
        """Menghubungkan tombol dengan fungsi logika"""
        # Tombol Bagian Atas
        self.ui.btnNew.clicked.connect(self.clear_inputs)
        self.ui.btnSave.clicked.connect(self.save_data)
        self.ui.btnView.clicked.connect(self.load_data)
        self.ui.btnBackTop.clicked.connect(self.close) # Menutup aplikasi

        # Tombol Bagian Bawah
        self.ui.btnEdit.clicked.connect(self.update_data)
        self.ui.btnDel.clicked.connect(self.delete_data)
        self.ui.btnBackBot.clicked.connect(self.close) # Menutup aplikasi

        # Fitur Tambahan
        self.ui.tableWidget.cellClicked.connect(self.on_table_click) # Klik tabel -> isi form
        self.ui.lineEditSearch.textChanged.connect(self.search_data) # Live search

    # --- FUNGSI LOGIKA (CRUD) ---

    def clear_inputs(self):
        """Membersihkan semua kolom input"""
        self.ui.lineEditNoKelompok.clear()
        self.ui.lineEditNamaKelompok.clear()
        self.ui.lineEditKelDesa.clear()
        self.ui.lineEditTahunBentuk.clear()
        self.ui.lineEditJumlahAnggota.clear()
        self.ui.lineEditLuasLahan.clear()
        self.ui.lineEditKetuaKelompok.clear()
        self.ui.lineEditNoKelompok.setFocus() # Fokus kembali ke No Kelompok

    def save_data(self):
        """Menyimpan data baru ke database"""
        no = self.ui.lineEditNoKelompok.text()
        nama = self.ui.lineEditNamaKelompok.text()
        desa = self.ui.lineEditKelDesa.text()
        tahun = self.ui.lineEditTahunBentuk.text()
        jml = self.ui.lineEditJumlahAnggota.text()
        luas = self.ui.lineEditLuasLahan.text()
        ketua = self.ui.lineEditKetuaKelompok.text()

        if not no or not nama:
            QMessageBox.warning(self, "Peringatan", "No Kelompok dan Nama Kelompok wajib diisi!")
            return

        try:
            self.cursor.execute("""
                INSERT INTO data_kelompok (no_kelompok, nama_kelompok, kel_desa, tahun_bentuk, jumlah_anggota, luas_lahan, ketua_kelompok)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (no, nama, desa, tahun, jml, luas, ketua))
            self.conn.commit()
            QMessageBox.information(self, "Sukses", "Data berhasil disimpan!")
            self.clear_inputs()
            self.load_data()
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Error", "No Kelompok sudah ada! Gunakan nomor lain.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Terjadi kesalahan: {e}")

    def load_data(self):
        """Menampilkan semua data ke tabel"""
        self.ui.tableWidget.setRowCount(0) # Reset tabel
        self.cursor.execute("SELECT * FROM data_kelompok")
        data = self.cursor.fetchall()

        for row_idx, row_data in enumerate(data):
            self.ui.tableWidget.insertRow(row_idx)
            for col_idx, col_data in enumerate(row_data):
                self.ui.tableWidget.setItem(row_idx, col_idx, QTableWidgetItem(str(col_data)))

    def on_table_click(self, row, column):
        """Saat baris tabel diklik, isi form input (untuk persiapan Edit)"""
        self.ui.lineEditNoKelompok.setText(self.ui.tableWidget.item(row, 0).text())
        self.ui.lineEditNamaKelompok.setText(self.ui.tableWidget.item(row, 1).text())
        self.ui.lineEditKelDesa.setText(self.ui.tableWidget.item(row, 2).text())
        self.ui.lineEditTahunBentuk.setText(self.ui.tableWidget.item(row, 3).text())
        self.ui.lineEditJumlahAnggota.setText(self.ui.tableWidget.item(row, 4).text())
        self.ui.lineEditLuasLahan.setText(self.ui.tableWidget.item(row, 5).text())
        self.ui.lineEditKetuaKelompok.setText(self.ui.tableWidget.item(row, 6).text())

        # Disable No Kelompok agar primary key tidak diubah sembarangan saat edit
        self.ui.lineEditNoKelompok.setReadOnly(True)

    def update_data(self):
        """Mengupdate data berdasarkan No Kelompok"""
        no = self.ui.lineEditNoKelompok.text()
        nama = self.ui.lineEditNamaKelompok.text()
        desa = self.ui.lineEditKelDesa.text()
        tahun = self.ui.lineEditTahunBentuk.text()
        jml = self.ui.lineEditJumlahAnggota.text()
        luas = self.ui.lineEditLuasLahan.text()
        ketua = self.ui.lineEditKetuaKelompok.text()

        if not no:
            QMessageBox.warning(self, "Peringatan", "Pilih data dari tabel terlebih dahulu!")
            return

        try:
            self.cursor.execute("""
                UPDATE data_kelompok SET
                nama_kelompok=?, kel_desa=?, tahun_bentuk=?, jumlah_anggota=?, luas_lahan=?, ketua_kelompok=?
                WHERE no_kelompok=?
            """, (nama, desa, tahun, jml, luas, ketua, no))
            self.conn.commit()
            QMessageBox.information(self, "Sukses", "Data berhasil diupdate!")
            self.clear_inputs()
            self.ui.lineEditNoKelompok.setReadOnly(False) # Kembalikan status normal
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal update: {e}")

    def delete_data(self):
        """Menghapus data yang dipilih"""
        no = self.ui.lineEditNoKelompok.text()

        if not no:
            QMessageBox.warning(self, "Peringatan", "Pilih data dari tabel terlebih dahulu untuk dihapus!")
            return

        confirm = QMessageBox.question(self, "Konfirmasi", "Yakin ingin menghapus data ini?",
                                       QMessageBox.Yes | QMessageBox.No)

        if confirm == QMessageBox.Yes:
            try:
                self.cursor.execute("DELETE FROM data_kelompok WHERE no_kelompok=?", (no,))
                self.conn.commit()
                QMessageBox.information(self, "Sukses", "Data berhasil dihapus.")
                self.clear_inputs()
                self.ui.lineEditNoKelompok.setReadOnly(False)
                self.load_data()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Gagal hapus: {e}")

    def search_data(self):
        """Mencari data berdasarkan input di kolom search"""
        keyword = self.ui.lineEditSearch.text()
        self.ui.tableWidget.setRowCount(0)

        query = "SELECT * FROM data_kelompok WHERE nama_kelompok LIKE ? OR kel_desa LIKE ?"
        self.cursor.execute(query, (f'%{keyword}%', f'%{keyword}%'))
        data = self.cursor.fetchall()

        for row_idx, row_data in enumerate(data):
            self.ui.tableWidget.insertRow(row_idx)
            for col_idx, col_data in enumerate(row_data):
                self.ui.tableWidget.setItem(row_idx, col_idx, QTableWidgetItem(str(col_data)))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = KelompokApp()
    window.show()
    sys.exit(app.exec())
