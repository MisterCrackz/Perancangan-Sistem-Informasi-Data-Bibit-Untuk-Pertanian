# This Python file uses the following encoding: utf-8
import sys
import sqlite3
from PySide6.QtWidgets import QApplication, QWidget, QTableWidgetItem, QMessageBox, QHeaderView
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, QIODevice

class ProposalApp(QWidget):
    def __init__(self):
        super().__init__()
        self.load_ui()
        self.init_db()
        self.setup_connections()
        self.load_data()  # Muat data saat aplikasi dibuka

    def load_ui(self):
        """Memuat file UI dan konfigurasi tabel"""
        loader = QUiLoader()
        path = "data_jenis_proposal.ui"
        ui_file = QFile(path)

        if not ui_file.open(QIODevice.ReadOnly):
            print(f"Cannot open {path}: {ui_file.errorString()}")
            sys.exit(-1)

        self.ui = loader.load(ui_file, self)
        ui_file.close()

        # Set layout agar UI menempel penuh di window
        self.setLayout(self.ui.layout())
        self.setWindowTitle(self.ui.windowTitle())

        # Konfigurasi Header Tabel (2 Kolom)
        self.ui.tableWidget.setColumnCount(2)
        self.ui.tableWidget.setHorizontalHeaderLabels([
            "Kd Proposal", "Jenis Proposal"
        ])

        # Agar kolom tabel menyesuaikan lebar window
        header = self.ui.tableWidget.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)

    def init_db(self):
        """Membuat database dan tabel jika belum ada"""
        self.conn = sqlite3.connect("database_jenis_proposal.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS data_jenis_proposal (
                kd_proposal TEXT PRIMARY KEY,
                jenis_proposal TEXT
            )
        """)
        self.conn.commit()

    def setup_connections(self):
        """Menghubungkan tombol UI dengan fungsi Python"""
        # Tombol Bagian Atas (Form Input)
        self.ui.btnNew.clicked.connect(self.clear_inputs)
        self.ui.btnSave.clicked.connect(self.save_data)
        self.ui.btnView.clicked.connect(self.load_data)
        self.ui.btnBackTop.clicked.connect(self.close)

        # Tombol Bagian Bawah (View Informasi)
        self.ui.btnEdit.clicked.connect(self.update_data)
        self.ui.btnDel.clicked.connect(self.delete_data)
        self.ui.btnBackBot.clicked.connect(self.close)

        # Interaksi Tabel & Pencarian
        self.ui.tableWidget.cellClicked.connect(self.on_table_click)
        self.ui.lineEditSearch.textChanged.connect(self.search_data)

    # --- FUNGSI LOGIKA (CRUD) ---

    def clear_inputs(self):
        """Membersihkan form input"""
        self.ui.lineEditKdProposal.clear()
        self.ui.lineEditJenisProposal.clear()

        # Pastikan Kode Proposal bisa diedit kembali (jika sebelumnya terkunci mode edit)
        self.ui.lineEditKdProposal.setReadOnly(False)
        self.ui.lineEditKdProposal.setFocus()

    def save_data(self):
        """Menyimpan data baru"""
        kode = self.ui.lineEditKdProposal.text()
        jenis = self.ui.lineEditJenisProposal.text()

        if not kode or not jenis:
            QMessageBox.warning(self, "Peringatan", "Kd Proposal dan Jenis Proposal wajib diisi!")
            return

        try:
            self.cursor.execute("""
                INSERT INTO data_jenis_proposal (kd_proposal, jenis_proposal)
                VALUES (?, ?)
            """, (kode, jenis))
            self.conn.commit()
            QMessageBox.information(self, "Sukses", "Data berhasil disimpan!")
            self.clear_inputs()
            self.load_data()
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Error", "Kode Proposal sudah ada! Gunakan kode lain.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Terjadi kesalahan: {e}")

    def load_data(self):
        """Menampilkan data dari database ke tabel"""
        self.ui.tableWidget.setRowCount(0) # Reset tabel
        self.cursor.execute("SELECT * FROM data_jenis_proposal")
        data = self.cursor.fetchall()

        for row_idx, row_data in enumerate(data):
            self.ui.tableWidget.insertRow(row_idx)
            for col_idx, col_data in enumerate(row_data):
                self.ui.tableWidget.setItem(row_idx, col_idx, QTableWidgetItem(str(col_data)))

    def on_table_click(self, row, column):
        """Saat baris diklik, data masuk ke form input untuk persiapan Edit"""
        self.ui.lineEditKdProposal.setText(self.ui.tableWidget.item(row, 0).text())
        self.ui.lineEditJenisProposal.setText(self.ui.tableWidget.item(row, 1).text())

        # Kunci Kode Proposal agar Primary Key tidak diubah sembarangan saat edit
        self.ui.lineEditKdProposal.setReadOnly(True)

    def update_data(self):
        """Mengupdate data berdasarkan Kd Proposal"""
        kode = self.ui.lineEditKdProposal.text()
        jenis = self.ui.lineEditJenisProposal.text()

        if not kode:
            QMessageBox.warning(self, "Peringatan", "Pilih data dari tabel terlebih dahulu!")
            return

        try:
            self.cursor.execute("""
                UPDATE data_jenis_proposal SET
                jenis_proposal=?
                WHERE kd_proposal=?
            """, (jenis, kode))
            self.conn.commit()
            QMessageBox.information(self, "Sukses", "Data berhasil diperbarui!")
            self.clear_inputs()
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal update: {e}")

    def delete_data(self):
        """Menghapus data"""
        kode = self.ui.lineEditKdProposal.text()

        if not kode:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang ingin dihapus!")
            return

        confirm = QMessageBox.question(self, "Konfirmasi",
                                       f"Yakin ingin menghapus kode: {kode}?",
                                       QMessageBox.Yes | QMessageBox.No)

        if confirm == QMessageBox.Yes:
            try:
                self.cursor.execute("DELETE FROM data_jenis_proposal WHERE kd_proposal=?", (kode,))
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

        # Mencari di kedua kolom (Kode atau Jenis)
        query = "SELECT * FROM data_jenis_proposal WHERE kd_proposal LIKE ? OR jenis_proposal LIKE ?"
        self.cursor.execute(query, (f'%{keyword}%', f'%{keyword}%'))
        data = self.cursor.fetchall()

        for row_idx, row_data in enumerate(data):
            self.ui.tableWidget.insertRow(row_idx)
            for col_idx, col_data in enumerate(row_data):
                self.ui.tableWidget.setItem(row_idx, col_idx, QTableWidgetItem(str(col_data)))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ProposalApp()
    window.show()
    sys.exit(app.exec())
