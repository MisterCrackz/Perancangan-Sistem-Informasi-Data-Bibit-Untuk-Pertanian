# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QWidget)

class Ui_main(object):
    def setupUi(self, main):
        if not main.objectName():
            main.setObjectName(u"main")
        main.resize(800, 600)
        self.actionBibit = QAction(main)
        self.actionBibit.setObjectName(u"actionBibit")
        self.actionKelompok = QAction(main)
        self.actionKelompok.setObjectName(u"actionKelompok")
        self.actionDesa = QAction(main)
        self.actionDesa.setObjectName(u"actionDesa")
        self.actionProposal = QAction(main)
        self.actionProposal.setObjectName(u"actionProposal")
        self.actionStaff = QAction(main)
        self.actionStaff.setObjectName(u"actionStaff")
        self.actionBibitMasuk = QAction(main)
        self.actionBibitMasuk.setObjectName(u"actionBibitMasuk")
        self.actionTransaksi = QAction(main)
        self.actionTransaksi.setObjectName(u"actionTransaksi")
        self.centralwidget = QWidget(main)
        self.centralwidget.setObjectName(u"centralwidget")
        main.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(main)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 25))
        self.menuMenu_Aplikasi = QMenu(self.menubar)
        self.menuMenu_Aplikasi.setObjectName(u"menuMenu_Aplikasi")
        main.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(main)
        self.statusbar.setObjectName(u"statusbar")
        main.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuMenu_Aplikasi.menuAction())
        self.menuMenu_Aplikasi.addAction(self.actionBibit)
        self.menuMenu_Aplikasi.addAction(self.actionKelompok)
        self.menuMenu_Aplikasi.addAction(self.actionDesa)
        self.menuMenu_Aplikasi.addAction(self.actionProposal)
        self.menuMenu_Aplikasi.addAction(self.actionStaff)
        self.menuMenu_Aplikasi.addAction(self.actionBibitMasuk)
        self.menuMenu_Aplikasi.addAction(self.actionTransaksi)

        self.retranslateUi(main)

        QMetaObject.connectSlotsByName(main)
    # setupUi

    def retranslateUi(self, main):
        main.setWindowTitle(QCoreApplication.translate("main", u"main", None))
        self.actionBibit.setText(QCoreApplication.translate("main", u"Bibit", None))
        self.actionKelompok.setText(QCoreApplication.translate("main", u"Data Kelompok", None))
        self.actionDesa.setText(QCoreApplication.translate("main", u"Data Desa", None))
        self.actionProposal.setText(QCoreApplication.translate("main", u"Data Jenis Proposal", None))
        self.actionStaff.setText(QCoreApplication.translate("main", u"Data Staff", None))
        self.actionBibitMasuk.setText(QCoreApplication.translate("main", u"Proses Bibit Masuk", None))
        self.actionTransaksi.setText(QCoreApplication.translate("main", u"Proses Transaksi", None))
        self.menuMenu_Aplikasi.setTitle(QCoreApplication.translate("main", u"Menu Aplikasi", None))
    # retranslateUi

