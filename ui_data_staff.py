# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'data_staff.ui'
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
        Form.resize(600, 600)
        self.verticalLayout = QVBoxLayout(Form)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.frameInput = QFrame(Form)
        self.frameInput.setObjectName(u"frameInput")
        self.frameInput.setFrameShape(QFrame.Shape.Box)
        self.frameInput.setFrameShadow(QFrame.Shadow.Plain)
        self.frameInput.setLineWidth(1)
        self.verticalLayout_2 = QVBoxLayout(self.frameInput)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.labelTitleInput = QLabel(self.frameInput)
        self.labelTitleInput.setObjectName(u"labelTitleInput")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.labelTitleInput.setFont(font)
        self.labelTitleInput.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.labelTitleInput)

        self.gridLayout = QGridLayout()
        self.gridLayout.setSpacing(10)
        self.gridLayout.setObjectName(u"gridLayout")
        self.label_1 = QLabel(self.frameInput)
        self.label_1.setObjectName(u"label_1")

        self.gridLayout.addWidget(self.label_1, 0, 0, 1, 1)

        self.label_sep1 = QLabel(self.frameInput)
        self.label_sep1.setObjectName(u"label_sep1")

        self.gridLayout.addWidget(self.label_sep1, 0, 1, 1, 1)

        self.lineEditNIP = QLineEdit(self.frameInput)
        self.lineEditNIP.setObjectName(u"lineEditNIP")

        self.gridLayout.addWidget(self.lineEditNIP, 0, 2, 1, 1)

        self.label_2 = QLabel(self.frameInput)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 1, 0, 1, 1)

        self.label_sep2 = QLabel(self.frameInput)
        self.label_sep2.setObjectName(u"label_sep2")

        self.gridLayout.addWidget(self.label_sep2, 1, 1, 1, 1)

        self.lineEditNamaStaf = QLineEdit(self.frameInput)
        self.lineEditNamaStaf.setObjectName(u"lineEditNamaStaf")

        self.gridLayout.addWidget(self.lineEditNamaStaf, 1, 2, 1, 1)

        self.label_3 = QLabel(self.frameInput)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 2, 0, 1, 1)

        self.label_sep3 = QLabel(self.frameInput)
        self.label_sep3.setObjectName(u"label_sep3")

        self.gridLayout.addWidget(self.label_sep3, 2, 1, 1, 1)

        self.lineEditJabatan = QLineEdit(self.frameInput)
        self.lineEditJabatan.setObjectName(u"lineEditJabatan")

        self.gridLayout.addWidget(self.lineEditJabatan, 2, 2, 1, 1)

        self.label_4 = QLabel(self.frameInput)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 3, 0, 1, 1)

        self.label_sep4 = QLabel(self.frameInput)
        self.label_sep4.setObjectName(u"label_sep4")

        self.gridLayout.addWidget(self.label_sep4, 3, 1, 1, 1)

        self.lineEditStatus = QLineEdit(self.frameInput)
        self.lineEditStatus.setObjectName(u"lineEditStatus")

        self.gridLayout.addWidget(self.lineEditStatus, 3, 2, 1, 1)

        self.label_5 = QLabel(self.frameInput)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout.addWidget(self.label_5, 4, 0, 1, 1)

        self.label_sep5 = QLabel(self.frameInput)
        self.label_sep5.setObjectName(u"label_sep5")

        self.gridLayout.addWidget(self.label_sep5, 4, 1, 1, 1)

        self.lineEditGolongan = QLineEdit(self.frameInput)
        self.lineEditGolongan.setObjectName(u"lineEditGolongan")

        self.gridLayout.addWidget(self.lineEditGolongan, 4, 2, 1, 1)


        self.verticalLayout_2.addLayout(self.gridLayout)

        self.horizontalLayout_TopBtns = QHBoxLayout()
        self.horizontalLayout_TopBtns.setSpacing(0)
        self.horizontalLayout_TopBtns.setObjectName(u"horizontalLayout_TopBtns")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_TopBtns.addItem(self.horizontalSpacer)

        self.btnNew = QPushButton(self.frameInput)
        self.btnNew.setObjectName(u"btnNew")
        self.btnNew.setMinimumSize(QSize(80, 30))
        font1 = QFont()
        font1.setBold(True)
        self.btnNew.setFont(font1)

        self.horizontalLayout_TopBtns.addWidget(self.btnNew)

        self.btnSave = QPushButton(self.frameInput)
        self.btnSave.setObjectName(u"btnSave")
        self.btnSave.setMinimumSize(QSize(80, 30))
        self.btnSave.setFont(font1)

        self.horizontalLayout_TopBtns.addWidget(self.btnSave)

        self.btnView = QPushButton(self.frameInput)
        self.btnView.setObjectName(u"btnView")
        self.btnView.setMinimumSize(QSize(80, 30))
        self.btnView.setFont(font1)

        self.horizontalLayout_TopBtns.addWidget(self.btnView)

        self.btnBackTop = QPushButton(self.frameInput)
        self.btnBackTop.setObjectName(u"btnBackTop")
        self.btnBackTop.setMinimumSize(QSize(80, 30))
        self.btnBackTop.setFont(font1)

        self.horizontalLayout_TopBtns.addWidget(self.btnBackTop)


        self.verticalLayout_2.addLayout(self.horizontalLayout_TopBtns)


        self.verticalLayout.addWidget(self.frameInput)

        self.frameView = QFrame(Form)
        self.frameView.setObjectName(u"frameView")
        self.frameView.setFrameShape(QFrame.Shape.Box)
        self.frameView.setFrameShadow(QFrame.Shadow.Plain)
        self.verticalLayout_3 = QVBoxLayout(self.frameView)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.labelTitleView = QLabel(self.frameView)
        self.labelTitleView.setObjectName(u"labelTitleView")
        font2 = QFont()
        font2.setPointSize(11)
        font2.setBold(True)
        self.labelTitleView.setFont(font2)
        self.labelTitleView.setFrameShape(QFrame.Shape.Box)
        self.labelTitleView.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.labelTitleView.setMargin(5)

        self.verticalLayout_3.addWidget(self.labelTitleView)

        self.horizontalLayout_Controls = QHBoxLayout()
        self.horizontalLayout_Controls.setObjectName(u"horizontalLayout_Controls")
        self.lineEditSearch = QLineEdit(self.frameView)
        self.lineEditSearch.setObjectName(u"lineEditSearch")

        self.horizontalLayout_Controls.addWidget(self.lineEditSearch)

        self.btnEdit = QPushButton(self.frameView)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setMinimumSize(QSize(70, 30))
        self.btnEdit.setFont(font1)

        self.horizontalLayout_Controls.addWidget(self.btnEdit)

        self.btnDel = QPushButton(self.frameView)
        self.btnDel.setObjectName(u"btnDel")
        self.btnDel.setMinimumSize(QSize(70, 30))
        self.btnDel.setFont(font1)

        self.horizontalLayout_Controls.addWidget(self.btnDel)

        self.btnBackBot = QPushButton(self.frameView)
        self.btnBackBot.setObjectName(u"btnBackBot")
        self.btnBackBot.setMinimumSize(QSize(70, 30))
        self.btnBackBot.setFont(font1)

        self.horizontalLayout_Controls.addWidget(self.btnBackBot)


        self.verticalLayout_3.addLayout(self.horizontalLayout_Controls)

        self.tableWidget = QTableWidget(self.frameView)
        if (self.tableWidget.columnCount() < 5):
            self.tableWidget.setColumnCount(5)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setColumnCount(5)

        self.verticalLayout_3.addWidget(self.tableWidget)


        self.verticalLayout.addWidget(self.frameView)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form Data Staf", None))
        self.labelTitleInput.setText(QCoreApplication.translate("Form", u"FORM INPUT STAF", None))
        self.label_1.setText(QCoreApplication.translate("Form", u"NIP", None))
        self.label_sep1.setText(QCoreApplication.translate("Form", u":", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"NAMA STAFF", None))
        self.label_sep2.setText(QCoreApplication.translate("Form", u":", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"JABATAN", None))
        self.label_sep3.setText(QCoreApplication.translate("Form", u":", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"STATUS PEGAWAI", None))
        self.label_sep4.setText(QCoreApplication.translate("Form", u":", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"GOLONGAN", None))
        self.label_sep5.setText(QCoreApplication.translate("Form", u":", None))
        self.btnNew.setText(QCoreApplication.translate("Form", u"NEW", None))
        self.btnSave.setText(QCoreApplication.translate("Form", u"SAVE", None))
        self.btnView.setText(QCoreApplication.translate("Form", u"VIEW", None))
        self.btnBackTop.setText(QCoreApplication.translate("Form", u"BACK", None))
        self.labelTitleView.setText(QCoreApplication.translate("Form", u"VIEW INFORMASI STAFF", None))
        self.lineEditSearch.setPlaceholderText("")
        self.btnEdit.setText(QCoreApplication.translate("Form", u"EDIT", None))
        self.btnDel.setText(QCoreApplication.translate("Form", u"DEL", None))
        self.btnBackBot.setText(QCoreApplication.translate("Form", u"BACK", None))
    # retranslateUi

