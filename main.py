# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from ui_form import Ui_main  # File hasil convert dari form.ui

# --- IMPORT SEMUA FILE LOGIKA ---
try:
    from logika_bibit import BibitWindow             # Logika Bibit (yang sudah ada)
    from logika_data_kelompok import KelompokApp     # Logika Kelompok
    from logika_data_desa import DesaApp             # Logika Desa
    from logika_data_jenis_proposal import ProposalApp # Logika Proposal
    from logika_data_staff import StaffApp           # Logika Staf
    from logika_proses_bibit_masuk import BibitMasukApp # Logika Bibit Masuk
    from logika_proses_transaksi import TransaksiApp    # Logika Transaksi
except ImportError as e:
    print(f"Error Import: {e}")
    print("Pastikan semua file logika_*.py ada di folder yang sama!")

class Main(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_main()
        self.ui.setupUi(self)

        # --- KONEKSI MENU KE FUNGSI ---
        # Pastikan objectName di Qt Creator sudah diubah jadi:
        # actionBibit, actionKelompok, actionDesa, actionProposal,
        # actionStaff, actionBibitMasuk, actionTransaksi

        # 1. Menu Data Master
        self.ui.actionBibit.triggered.connect(self.open_bibit_window)
        self.ui.actionKelompok.triggered.connect(self.open_kelompok_window)
        self.ui.actionDesa.triggered.connect(self.open_desa_window)
        self.ui.actionProposal.triggered.connect(self.open_proposal_window)
        self.ui.actionStaff.triggered.connect(self.open_staff_window)

        # 2. Menu Proses
        self.ui.actionBibitMasuk.triggered.connect(self.open_bibit_masuk_window)
        self.ui.actionTransaksi.triggered.connect(self.open_transaksi_window)

    # --- FUNGSI MEMBUKA WINDOW ---

    def open_bibit_window(self):
        self.bibit_window = BibitWindow()
        self.bibit_window.show()

    def open_kelompok_window(self):
        self.kelompok_window = KelompokApp()
        self.kelompok_window.show()

    def open_desa_window(self):
        self.desa_window = DesaApp()
        self.desa_window.show()

    def open_proposal_window(self):
        self.proposal_window = ProposalApp()
        self.proposal_window.show()

    def open_staff_window(self):
        self.staff_window = StaffApp()
        self.staff_window.show()

    def open_bibit_masuk_window(self):
        self.bibit_masuk_window = BibitMasukApp()
        self.bibit_masuk_window.show()

    def open_transaksi_window(self):
        self.transaksi_window = TransaksiApp()
        self.transaksi_window.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Main()
    window.show()
    sys.exit(app.exec())
