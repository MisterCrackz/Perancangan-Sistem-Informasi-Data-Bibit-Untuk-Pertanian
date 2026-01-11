from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem
from ui_bibit import Ui_FormBibit
from database import DatabaseConnection


class BibitWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_FormBibit()
        self.ui.setupUi(self)
        self.setWindowTitle("Form Input Bibit")

        # Koneksi database (MySQL)
        self.db = DatabaseConnection()
        self.conn = self.db.get_connection()
        self.cursor = self.conn.cursor()

        # Tombol
        self.ui.btnNew.clicked.connect(self.new_data)
        self.ui.btnSave.clicked.connect(self.save_data)
        self.ui.btnView.clicked.connect(self.view_data)
        self.ui.btnEdit.clicked.connect(self.edit_data)
        self.ui.btnDel.clicked.connect(self.delete_data)
        self.ui.btnBack.clicked.connect(self.close)

        # Load awal
        self.view_data()

    # ===============================
    # FORM BARU
    # ===============================
    def new_data(self):
        self.ui.txtKode.clear()
        self.ui.txtNama.clear()
        self.ui.txtSatuan.clear()
        self.ui.txtMasuk.clear()
        self.ui.txtKeluar.clear()
        self.ui.txtStok.clear()

    # ===============================
    # AMBIL KODE TERPILIH
    # ===============================
    def get_selected_kode(self):
        row = self.ui.tableBibit.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Peringatan", "Pilih data pada tabel terlebih dahulu!")
            return None
        return self.ui.tableBibit.item(row, 0).text()

    # ===============================
    # SIMPAN DATA (SAVE)
    # ===============================
    def save_data(self):
        kode = self.ui.txtKode.text().strip()
        nama = self.ui.txtNama.text().strip()
        satuan = self.ui.txtSatuan.text().strip()
        masuk = int(self.ui.txtMasuk.text() or 0)
        keluar = int(self.ui.txtKeluar.text() or 0)

        if not kode or not nama or not satuan:
            QMessageBox.warning(self, "Peringatan", "Kode, Nama, dan Satuan wajib diisi!")
            return

        try:
            # Simpan / update master bibit
            self.cursor.execute("""
                INSERT INTO bibit (kode_bibit, nama_bibit, satuan)
                VALUES (%s, %s, %s)
                ON DUPLICATE KEY UPDATE
                    nama_bibit = VALUES(nama_bibit),
                    satuan = VALUES(satuan)
            """, (kode, nama, satuan))

            # Simpan transaksi masuk / keluar
            self.cursor.execute("""
                INSERT INTO transaksi_bibit (kode_bibit, masuk, keluar)
                VALUES (%s, %s, %s)
            """, (kode, masuk, keluar))

            self.conn.commit()

            QMessageBox.information(self, "Sukses", "Data berhasil disimpan.")
            self.new_data()
            self.view_data()

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    # ===============================
    # EDIT DATA (TRANSAKSI BARU)
    # ===============================
    def edit_data(self):
        kode = self.get_selected_kode()
        if not kode:
            return

        nama = self.ui.txtNama.text().strip()
        satuan = self.ui.txtSatuan.text().strip()
        masuk = int(self.ui.txtMasuk.text() or 0)
        keluar = int(self.ui.txtKeluar.text() or 0)

        if not nama or not satuan:
            QMessageBox.warning(self, "Peringatan", "Nama dan Satuan wajib diisi!")
            return

        try:
            # Update master bibit
            self.cursor.execute("""
                UPDATE bibit
                SET nama_bibit = %s, satuan = %s
                WHERE kode_bibit = %s
            """, (nama, satuan, kode))

            # Edit = transaksi baru (stok tetap akurat)
            self.cursor.execute("""
                INSERT INTO transaksi_bibit (kode_bibit, masuk, keluar)
                VALUES (%s, %s, %s)
            """, (kode, masuk, keluar))

            self.conn.commit()

            QMessageBox.information(self, "Sukses", "Data berhasil diubah.")
            self.new_data()
            self.view_data()

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    # ===============================
    # HAPUS DATA
    # ===============================
    def delete_data(self):
        kode = self.get_selected_kode()
        if not kode:
            return

        reply = QMessageBox.question(
            self,
            "Konfirmasi",
            f"Yakin ingin menghapus bibit {kode}?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.No:
            return

        try:
            # Hapus master bibit (transaksi ikut terhapus karena FK CASCADE)
            self.cursor.execute(
                "DELETE FROM bibit WHERE kode_bibit = %s",
                (kode,)
            )
            self.conn.commit()

            QMessageBox.information(self, "Sukses", "Data berhasil dihapus.")
            self.view_data()

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    # ===============================
    # TAMPILKAN DATA (VIEW)
    # ===============================
    def view_data(self):
        try:
            self.cursor.execute("""
                SELECT
                    b.kode_bibit,
                    b.nama_bibit,
                    b.satuan,
                    IFNULL(SUM(t.masuk), 0) AS masuk,
                    IFNULL(SUM(t.keluar), 0) AS keluar,
                    IFNULL(SUM(t.masuk), 0) - IFNULL(SUM(t.keluar), 0) AS stok
                FROM bibit b
                LEFT JOIN transaksi_bibit t
                    ON b.kode_bibit = t.kode_bibit
                GROUP BY b.kode_bibit
                ORDER BY b.kode_bibit
            """)
            results = self.cursor.fetchall()

            self.ui.tableBibit.setRowCount(0)

            for row_idx, row_data in enumerate(results):
                self.ui.tableBibit.insertRow(row_idx)
                for col_idx, value in enumerate(row_data):
                    self.ui.tableBibit.setItem(
                        row_idx, col_idx, QTableWidgetItem(str(value))
                    )

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    # ===============================
    # TUTUP FORM
    # ===============================
    def closeEvent(self, event):
        self.db.close_connection()
        event.accept()
