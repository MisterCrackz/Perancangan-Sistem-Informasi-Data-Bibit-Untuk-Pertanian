# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'proses_transaksi.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QSpacerItem, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(700, 850)
        self.verticalLayout = QVBoxLayout(Form)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.frameInput = QFrame(Form)
        self.frameInput.setObjectName(u"frameInput")
        self.frameInput.setFrameShape(QFrame.Box)
        self.frameInput.setFrameShadow(QFrame.Plain)
        self.frameInput.setLineWidth(1)
        self.verticalLayout_2 = QVBoxLayout(self.frameInput)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.labelTitleInput = QLabel(self.frameInput)
        self.labelTitleInput.setObjectName(u"labelTitleInput")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.labelTitleInput.setFont(font)
        self.labelTitleInput.setAlignment(Qt.AlignCenter)

        self.verticalLayout_2.addWidget(self.labelTitleInput)

        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setHorizontalSpacing(10)
        self.gridLayout.setVerticalSpacing(8)
        self.label_1 = QLabel(self.frameInput)
        self.label_1.setObjectName(u"label_1")

        self.gridLayout.addWidget(self.label_1, 0, 0, 1, 1)

        self.label_sep1 = QLabel(self.frameInput)
        self.label_sep1.setObjectName(u"label_sep1")

        self.gridLayout.addWidget(self.label_sep1, 0, 1, 1, 1)

        self.lineEditNoTransaksi = QLineEdit(self.frameInput)
        self.lineEditNoTransaksi.setObjectName(u"lineEditNoTransaksi")

        self.gridLayout.addWidget(self.lineEditNoTransaksi, 0, 2, 1, 1)

        self.label_2 = QLabel(self.frameInput)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 1, 0, 1, 1)

        self.label_sep2 = QLabel(self.frameInput)
        self.label_sep2.setObjectName(u"label_sep2")

        self.gridLayout.addWidget(self.label_sep2, 1, 1, 1, 1)

        self.lineEditTanggal = QLineEdit(self.frameInput)
        self.lineEditTanggal.setObjectName(u"lineEditTanggal")

        self.gridLayout.addWidget(self.lineEditTanggal, 1, 2, 1, 1)

        self.label_3 = QLabel(self.frameInput)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 2, 0, 1, 1)

        self.label_sep3 = QLabel(self.frameInput)
        self.label_sep3.setObjectName(u"label_sep3")

        self.gridLayout.addWidget(self.label_sep3, 2, 1, 1, 1)

        self.horizontalLayout_Prop = QHBoxLayout()
        self.horizontalLayout_Prop.setSpacing(5)
        self.horizontalLayout_Prop.setObjectName(u"horizontalLayout_Prop")
        self.lineEditJenisProp1 = QLineEdit(self.frameInput)
        self.lineEditJenisProp1.setObjectName(u"lineEditJenisProp1")

        self.horizontalLayout_Prop.addWidget(self.lineEditJenisProp1)

        self.lineEditJenisProp2 = QLineEdit(self.frameInput)
        self.lineEditJenisProp2.setObjectName(u"lineEditJenisProp2")

        self.horizontalLayout_Prop.addWidget(self.lineEditJenisProp2)


        self.gridLayout.addLayout(self.horizontalLayout_Prop, 2, 2, 1, 1)

        self.label_4 = QLabel(self.frameInput)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 3, 0, 1, 1)

        self.label_sep4 = QLabel(self.frameInput)
        self.label_sep4.setObjectName(u"label_sep4")

        self.gridLayout.addWidget(self.label_sep4, 3, 1, 1, 1)

        self.lineEditNoKelompok = QLineEdit(self.frameInput)
        self.lineEditNoKelompok.setObjectName(u"lineEditNoKelompok")

        self.gridLayout.addWidget(self.lineEditNoKelompok, 3, 2, 1, 1)

        self.tableDetailKelompok = QTableWidget(self.frameInput)
        if (self.tableDetailKelompok.columnCount() < 2):
            self.tableDetailKelompok.setColumnCount(2)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableDetailKelompok.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableDetailKelompok.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        self.tableDetailKelompok.setObjectName(u"tableDetailKelompok")
        self.tableDetailKelompok.setMaximumSize(QSize(16777215, 80))
        self.tableDetailKelompok.setColumnCount(2)

        self.gridLayout.addWidget(self.tableDetailKelompok, 4, 2, 1, 1)

        self.label_5 = QLabel(self.frameInput)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout.addWidget(self.label_5, 5, 0, 1, 1)

        self.label_sep5 = QLabel(self.frameInput)
        self.label_sep5.setObjectName(u"label_sep5")

        self.gridLayout.addWidget(self.label_sep5, 5, 1, 1, 1)

        self.lineEditKodeBibit = QLineEdit(self.frameInput)
        self.lineEditKodeBibit.setObjectName(u"lineEditKodeBibit")

        self.gridLayout.addWidget(self.lineEditKodeBibit, 5, 2, 1, 1)

        self.tableDetailBibit = QTableWidget(self.frameInput)
        if (self.tableDetailBibit.columnCount() < 3):
            self.tableDetailBibit.setColumnCount(3)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableDetailBibit.setHorizontalHeaderItem(0, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableDetailBibit.setHorizontalHeaderItem(1, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableDetailBibit.setHorizontalHeaderItem(2, __qtablewidgetitem4)
        self.tableDetailBibit.setObjectName(u"tableDetailBibit")
        self.tableDetailBibit.setMaximumSize(QSize(16777215, 80))
        self.tableDetailBibit.setColumnCount(3)

        self.gridLayout.addWidget(self.tableDetailBibit, 6, 2, 1, 1)

        self.label_6 = QLabel(self.frameInput)
        self.label_6.setObjectName(u"label_6")

        self.gridLayout.addWidget(self.label_6, 7, 0, 1, 1)

        self.label_sep6 = QLabel(self.frameInput)
        self.label_sep6.setObjectName(u"label_sep6")

        self.gridLayout.addWidget(self.label_sep6, 7, 1, 1, 1)

        self.lineEditJumlahBibit = QLineEdit(self.frameInput)
        self.lineEditJumlahBibit.setObjectName(u"lineEditJumlahBibit")

        self.gridLayout.addWidget(self.lineEditJumlahBibit, 7, 2, 1, 1)

        self.label_7 = QLabel(self.frameInput)
        self.label_7.setObjectName(u"label_7")

        self.gridLayout.addWidget(self.label_7, 8, 0, 1, 1)

        self.label_sep7 = QLabel(self.frameInput)
        self.label_sep7.setObjectName(u"label_sep7")

        self.gridLayout.addWidget(self.label_sep7, 8, 1, 1, 1)

        self.horizontalLayout_Staf = QHBoxLayout()
        self.horizontalLayout_Staf.setSpacing(5)
        self.horizontalLayout_Staf.setObjectName(u"horizontalLayout_Staf")
        self.lineEditStaf1 = QLineEdit(self.frameInput)
        self.lineEditStaf1.setObjectName(u"lineEditStaf1")

        self.horizontalLayout_Staf.addWidget(self.lineEditStaf1)

        self.lineEditStaf2 = QLineEdit(self.frameInput)
        self.lineEditStaf2.setObjectName(u"lineEditStaf2")

        self.horizontalLayout_Staf.addWidget(self.lineEditStaf2)


        self.gridLayout.addLayout(self.horizontalLayout_Staf, 8, 2, 1, 1)


        self.verticalLayout_2.addLayout(self.gridLayout)

        self.horizontalLayout_TopBtns = QHBoxLayout()
        self.horizontalLayout_TopBtns.setSpacing(0)
        self.horizontalLayout_TopBtns.setObjectName(u"horizontalLayout_TopBtns")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_TopBtns.addItem(self.horizontalSpacer)

        self.btnNew = QPushButton(self.frameInput)
        self.btnNew.setObjectName(u"btnNew")
        font1 = QFont()
        font1.setBold(True)
        self.btnNew.setFont(font1)
        self.btnNew.setMinimumSize(QSize(80, 30))

        self.horizontalLayout_TopBtns.addWidget(self.btnNew)

        self.btnSave = QPushButton(self.frameInput)
        self.btnSave.setObjectName(u"btnSave")
        self.btnSave.setFont(font1)
        self.btnSave.setMinimumSize(QSize(80, 30))

        self.horizontalLayout_TopBtns.addWidget(self.btnSave)

        self.btnView = QPushButton(self.frameInput)
        self.btnView.setObjectName(u"btnView")
        self.btnView.setFont(font1)
        self.btnView.setMinimumSize(QSize(80, 30))

        self.horizontalLayout_TopBtns.addWidget(self.btnView)

        self.btnBackTop = QPushButton(self.frameInput)
        self.btnBackTop.setObjectName(u"btnBackTop")
        self.btnBackTop.setFont(font1)
        self.btnBackTop.setMinimumSize(QSize(80, 30))

        self.horizontalLayout_TopBtns.addWidget(self.btnBackTop)


        self.verticalLayout_2.addLayout(self.horizontalLayout_TopBtns)


        self.verticalLayout.addWidget(self.frameInput)

        self.frameView = QFrame(Form)
        self.frameView.setObjectName(u"frameView")
        self.frameView.setFrameShape(QFrame.Box)
        self.frameView.setFrameShadow(QFrame.Plain)
        self.verticalLayout_3 = QVBoxLayout(self.frameView)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.labelTitleView = QLabel(self.frameView)
        self.labelTitleView.setObjectName(u"labelTitleView")
        font2 = QFont()
        font2.setPointSize(11)
        font2.setBold(True)
        self.labelTitleView.setFont(font2)
        self.labelTitleView.setFrameShape(QFrame.Box)
        self.labelTitleView.setAlignment(Qt.AlignCenter)
        self.labelTitleView.setMargin(5)

        self.verticalLayout_3.addWidget(self.labelTitleView)

        self.horizontalLayout_Controls = QHBoxLayout()
        self.horizontalLayout_Controls.setObjectName(u"horizontalLayout_Controls")
        self.lineEditSearch = QLineEdit(self.frameView)
        self.lineEditSearch.setObjectName(u"lineEditSearch")

        self.horizontalLayout_Controls.addWidget(self.lineEditSearch)

        self.btnEdit = QPushButton(self.frameView)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setFont(font1)
        self.btnEdit.setMinimumSize(QSize(70, 30))

        self.horizontalLayout_Controls.addWidget(self.btnEdit)

        self.btnDel = QPushButton(self.frameView)
        self.btnDel.setObjectName(u"btnDel")
        self.btnDel.setFont(font1)
        self.btnDel.setMinimumSize(QSize(70, 30))

        self.horizontalLayout_Controls.addWidget(self.btnDel)

        self.btnBackBot = QPushButton(self.frameView)
        self.btnBackBot.setObjectName(u"btnBackBot")
        self.btnBackBot.setFont(font1)
        self.btnBackBot.setMinimumSize(QSize(70, 30))

        self.horizontalLayout_Controls.addWidget(self.btnBackBot)


        self.verticalLayout_3.addLayout(self.horizontalLayout_Controls)

        self.tableWidgetMain = QTableWidget(self.frameView)
        if (self.tableWidgetMain.columnCount() < 5):
            self.tableWidgetMain.setColumnCount(5)
        self.tableWidgetMain.setObjectName(u"tableWidgetMain")
        self.tableWidgetMain.setColumnCount(5)

        self.verticalLayout_3.addWidget(self.tableWidgetMain)


        self.verticalLayout.addWidget(self.frameView)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form Transaksi", None))
        self.labelTitleInput.setText(QCoreApplication.translate("Form", u"FORM TRANSAKSI", None))
        self.label_1.setText(QCoreApplication.translate("Form", u"NO TRANSAKSI", None))
        self.label_sep1.setText(QCoreApplication.translate("Form", u":", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"TANGGAL", None))
        self.label_sep2.setText(QCoreApplication.translate("Form", u":", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"JENIS PROPOSAL", None))
        self.label_sep3.setText(QCoreApplication.translate("Form", u":", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"NO. KELOMPOK TANI", None))
        self.label_sep4.setText(QCoreApplication.translate("Form", u":", None))
        ___qtablewidgetitem = self.tableDetailKelompok.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"Nama Kelompok", None));
        ___qtablewidgetitem1 = self.tableDetailKelompok.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Jumlah Anggota", None));
        self.label_5.setText(QCoreApplication.translate("Form", u"KODE BIBIT", None))
        self.label_sep5.setText(QCoreApplication.translate("Form", u":", None))
        ___qtablewidgetitem2 = self.tableDetailBibit.horizontalHeaderItem(0)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Nama Bibit", None));
        ___qtablewidgetitem3 = self.tableDetailBibit.horizontalHeaderItem(1)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Bibit Keluar", None));
        ___qtablewidgetitem4 = self.tableDetailBibit.horizontalHeaderItem(2)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"Stok Bibit", None));
        self.label_6.setText(QCoreApplication.translate("Form", u"JUMLAH BIBIT", None))
        self.label_sep6.setText(QCoreApplication.translate("Form", u":", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"STAF PPL", None))
        self.label_sep7.setText(QCoreApplication.translate("Form", u":", None))
        self.btnNew.setText(QCoreApplication.translate("Form", u"NEW", None))
        self.btnSave.setText(QCoreApplication.translate("Form", u"SAVE", None))
        self.btnView.setText(QCoreApplication.translate("Form", u"VIEW", None))
        self.btnBackTop.setText(QCoreApplication.translate("Form", u"BACK", None))
        self.labelTitleView.setText(QCoreApplication.translate("Form", u"VIEW INFORMASI TRANSAKSI", None))
        self.lineEditSearch.setPlaceholderText("")
        self.btnEdit.setText(QCoreApplication.translate("Form", u"EDIT", None))
        self.btnDel.setText(QCoreApplication.translate("Form", u"DEL", None))
        self.btnBackBot.setText(QCoreApplication.translate("Form", u"BACK", None))
    # retranslateUi

