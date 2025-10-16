from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QTabWidget, QWidget, QVBoxLayout, QHBoxLayout,
    QTableWidget, QTableWidgetItem, QPushButton, QDialog, QFormLayout,
    QLineEdit, QTextEdit, QDialogButtonBox, QMenuBar, QStatusBar, QAction, QStyle
)
from PyQt5.QtCore import Qt, QPropertyAnimation, QEasingCurve
from PyQt5.QtGui import QIcon
import db

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Medical Management System")
        self.setGeometry(100, 100, 1200, 800)
        self.dark_mode = True
        self.initUI()

    def initUI(self):
        self.create_menu()
        self.status_bar = self.statusBar()
        self.status_bar.showMessage("Ready")

        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        self.patient_tab = self.create_patient_tab()
        self.doctor_tab = self.create_doctor_tab()
        self.appointment_tab = self.create_appointment_tab()
        self.billing_tab = self.create_billing_tab()
        self.inventory_tab = self.create_inventory_tab()

        self.tabs.addTab(self.patient_tab, "Patient Management")
        self.tabs.addTab(self.doctor_tab, "Doctor Management")
        self.tabs.addTab(self.appointment_tab, "Appointments")
        self.tabs.addTab(self.billing_tab, "Billing")
        self.tabs.addTab(self.inventory_tab, "Inventory")

        self.tabs.currentChanged.connect(self.animate_tab)

        self.apply_stylesheet()
        self.load_data()

    def create_patient_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        self.patient_table = QTableWidget()
        self.patient_table.setColumnCount(4)
        self.patient_table.setHorizontalHeaderLabels(["ID", "Name", "Contact", "Medical History"])
        layout.addWidget(self.patient_table)
        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)
        add_btn = QPushButton("Add Patient")
        add_btn.setIcon(self.style().standardIcon(QStyle.SP_FileDialogNewFolder))
        add_btn.clicked.connect(self.add_patient)
        edit_btn = QPushButton("Edit Patient")
        edit_btn.setIcon(self.style().standardIcon(QStyle.SP_FileDialogContentsView))
        edit_btn.clicked.connect(self.edit_patient)
        delete_btn = QPushButton("Delete Patient")
        delete_btn.setIcon(self.style().standardIcon(QStyle.SP_TrashIcon))
        delete_btn.clicked.connect(self.delete_patient)
        button_layout.addWidget(add_btn)
        button_layout.addWidget(edit_btn)
        button_layout.addWidget(delete_btn)
        layout.addLayout(button_layout)
        tab.setLayout(layout)
        return tab

    def create_doctor_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        self.doctor_table = QTableWidget()
        self.doctor_table.setColumnCount(4)
        self.doctor_table.setHorizontalHeaderLabels(["ID", "Name", "Specialty", "Schedule"])
        layout.addWidget(self.doctor_table)
        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)
        add_btn = QPushButton("Add Doctor")
        add_btn.setIcon(self.style().standardIcon(QStyle.SP_FileDialogNewFolder))
        add_btn.clicked.connect(self.add_doctor)
        edit_btn = QPushButton("Edit Doctor")
        edit_btn.setIcon(self.style().standardIcon(QStyle.SP_FileDialogContentsView))
        edit_btn.clicked.connect(self.edit_doctor)
        delete_btn = QPushButton("Delete Doctor")
        delete_btn.setIcon(self.style().standardIcon(QStyle.SP_TrashIcon))
        delete_btn.clicked.connect(self.delete_doctor)
        button_layout.addWidget(add_btn)
        button_layout.addWidget(edit_btn)
        button_layout.addWidget(delete_btn)
        layout.addLayout(button_layout)
        tab.setLayout(layout)
        return tab

    def create_appointment_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        self.appointment_table = QTableWidget()
        self.appointment_table.setColumnCount(4)
        self.appointment_table.setHorizontalHeaderLabels(["ID", "Patient", "Doctor", "Date/Time"])
        layout.addWidget(self.appointment_table)
        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)
        add_btn = QPushButton("Schedule Appointment")
        add_btn.setIcon(self.style().standardIcon(QStyle.SP_FileDialogNewFolder))
        add_btn.clicked.connect(self.add_appointment)
        edit_btn = QPushButton("Reschedule")
        edit_btn.setIcon(self.style().standardIcon(QStyle.SP_FileDialogContentsView))
        edit_btn.clicked.connect(self.edit_appointment)
        delete_btn = QPushButton("Cancel Appointment")
        delete_btn.setIcon(self.style().standardIcon(QStyle.SP_TrashIcon))
        delete_btn.clicked.connect(self.delete_appointment)
        button_layout.addWidget(add_btn)
        button_layout.addWidget(edit_btn)
        button_layout.addWidget(delete_btn)
        layout.addLayout(button_layout)
        tab.setLayout(layout)
        return tab

    def create_billing_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        self.billing_table = QTableWidget()
        self.billing_table.setColumnCount(4)
        self.billing_table.setHorizontalHeaderLabels(["ID", "Patient", "Amount", "Status"])
        layout.addWidget(self.billing_table)
        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)
        add_btn = QPushButton("Add Bill")
        add_btn.setIcon(self.style().standardIcon(QStyle.SP_FileDialogNewFolder))
        add_btn.clicked.connect(self.add_bill)
        edit_btn = QPushButton("Edit Bill")
        edit_btn.setIcon(self.style().standardIcon(QStyle.SP_FileDialogContentsView))
        edit_btn.clicked.connect(self.edit_bill)
        delete_btn = QPushButton("Delete Bill")
        delete_btn.setIcon(self.style().standardIcon(QStyle.SP_TrashIcon))
        delete_btn.clicked.connect(self.delete_bill)
        button_layout.addWidget(add_btn)
        button_layout.addWidget(edit_btn)
        button_layout.addWidget(delete_btn)
        layout.addLayout(button_layout)
        tab.setLayout(layout)
        return tab

    def create_inventory_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        self.inventory_table = QTableWidget()
        self.inventory_table.setColumnCount(4)
        self.inventory_table.setHorizontalHeaderLabels(["ID", "Item", "Quantity", "Supplier"])
        layout.addWidget(self.inventory_table)
        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)
        add_btn = QPushButton("Add Item")
        add_btn.setIcon(self.style().standardIcon(QStyle.SP_FileDialogNewFolder))
        add_btn.clicked.connect(self.add_item)
        edit_btn = QPushButton("Edit Item")
        edit_btn.setIcon(self.style().standardIcon(QStyle.SP_FileDialogContentsView))
        edit_btn.clicked.connect(self.edit_item)
        delete_btn = QPushButton("Delete Item")
        delete_btn.setIcon(self.style().standardIcon(QStyle.SP_TrashIcon))
        delete_btn.clicked.connect(self.delete_item)
        button_layout.addWidget(add_btn)
        button_layout.addWidget(edit_btn)
        button_layout.addWidget(delete_btn)
        layout.addLayout(button_layout)
        tab.setLayout(layout)
        return tab

    class PatientDialog(QDialog):
        def __init__(self, parent=None, data=None):
            super().__init__(parent)
            self.setWindowTitle("Patient Details")
            layout = QFormLayout()
            layout.setContentsMargins(10, 10, 10, 10)
            self.name_edit = QLineEdit(data[1] if data else "")
            self.contact_edit = QLineEdit(data[2] if data else "")
            self.history_edit = QTextEdit(data[3] if data else "")
            layout.addRow("Name:", self.name_edit)
            layout.addRow("Contact:", self.contact_edit)
            layout.addRow("Medical History:", self.history_edit)
            buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
            buttons.accepted.connect(self.accept)
            buttons.rejected.connect(self.reject)
            layout.addWidget(buttons)
            self.setLayout(layout)

    class DoctorDialog(QDialog):
        def __init__(self, parent=None, data=None):
            super().__init__(parent)
            self.setWindowTitle("Doctor Details")
            layout = QFormLayout()
            layout.setContentsMargins(10, 10, 10, 10)
            self.name_edit = QLineEdit(data[1] if data else "")
            self.specialty_edit = QLineEdit(data[2] if data else "")
            self.schedule_edit = QLineEdit(data[3] if data else "")
            layout.addRow("Name:", self.name_edit)
            layout.addRow("Specialty:", self.specialty_edit)
            layout.addRow("Schedule:", self.schedule_edit)
            buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
            buttons.accepted.connect(self.accept)
            buttons.rejected.connect(self.reject)
            layout.addWidget(buttons)
            self.setLayout(layout)

    class AppointmentDialog(QDialog):
        def __init__(self, parent=None, data=None):
            super().__init__(parent)
            self.setWindowTitle("Appointment Details")
            layout = QFormLayout()
            layout.setContentsMargins(10, 10, 10, 10)
            self.patient_edit = QLineEdit(data[1] if data else "")
            self.doctor_edit = QLineEdit(data[2] if data else "")
            self.datetime_edit = QLineEdit(data[3] if data else "")
            layout.addRow("Patient:", self.patient_edit)
            layout.addRow("Doctor:", self.doctor_edit)
            layout.addRow("Date/Time:", self.datetime_edit)
            buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
            buttons.accepted.connect(self.accept)
            buttons.rejected.connect(self.reject)
            layout.addWidget(buttons)
            self.setLayout(layout)

    class BillingDialog(QDialog):
        def __init__(self, parent=None, data=None):
            super().__init__(parent)
            self.setWindowTitle("Billing Details")
            layout = QFormLayout()
            layout.setContentsMargins(10, 10, 10, 10)
            self.patient_edit = QLineEdit(data[1] if data else "")
            self.amount_edit = QLineEdit(data[2] if data else "")
            self.status_edit = QLineEdit(data[3] if data else "")
            layout.addRow("Patient:", self.patient_edit)
            layout.addRow("Amount:", self.amount_edit)
            layout.addRow("Status:", self.status_edit)
            buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
            buttons.accepted.connect(self.accept)
            buttons.rejected.connect(self.reject)
            layout.addWidget(buttons)
            self.setLayout(layout)

    class InventoryDialog(QDialog):
        def __init__(self, parent=None, data=None):
            super().__init__(parent)
            self.setWindowTitle("Inventory Item Details")
            layout = QFormLayout()
            layout.setContentsMargins(10, 10, 10, 10)
            self.item_edit = QLineEdit(data[1] if data else "")
            self.quantity_edit = QLineEdit(data[2] if data else "")
            self.supplier_edit = QLineEdit(data[3] if data else "")
            layout.addRow("Item:", self.item_edit)
            layout.addRow("Quantity:", self.quantity_edit)
            layout.addRow("Supplier:", self.supplier_edit)
            buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
            buttons.accepted.connect(self.accept)
            buttons.rejected.connect(self.reject)
            layout.addWidget(buttons)
            self.setLayout(layout)

    def add_patient(self):
        dialog = self.PatientDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            db.add_patient(dialog.name_edit.text(), dialog.contact_edit.text(), dialog.history_edit.toPlainText())
            self.load_data()

    def edit_patient(self):
        current_row = self.patient_table.currentRow()
        if current_row >= 0:
            data = [self.patient_table.item(current_row, i).text() for i in range(4)]
            dialog = self.PatientDialog(self, data)
            if dialog.exec_() == QDialog.Accepted:
                db.update_patient(int(data[0]), dialog.name_edit.text(), dialog.contact_edit.text(), dialog.history_edit.toPlainText())
                self.load_data()

    def delete_patient(self):
        current_row = self.patient_table.currentRow()
        if current_row >= 0:
            data = [self.patient_table.item(current_row, i).text() for i in range(4)]
            db.delete_patient(int(data[0]))
            self.load_data()

    def add_doctor(self):
        dialog = self.DoctorDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            db.add_doctor(dialog.name_edit.text(), dialog.specialty_edit.text(), dialog.schedule_edit.text())
            self.load_data()

    def edit_doctor(self):
        current_row = self.doctor_table.currentRow()
        if current_row >= 0:
            data = [self.doctor_table.item(current_row, i).text() for i in range(4)]
            dialog = self.DoctorDialog(self, data)
            if dialog.exec_() == QDialog.Accepted:
                db.update_doctor(int(data[0]), dialog.name_edit.text(), dialog.specialty_edit.text(), dialog.schedule_edit.text())
                self.load_data()

    def delete_doctor(self):
        current_row = self.doctor_table.currentRow()
        if current_row >= 0:
            data = [self.doctor_table.item(current_row, i).text() for i in range(4)]
            db.delete_doctor(int(data[0]))
            self.load_data()

    def add_appointment(self):
        dialog = self.AppointmentDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            db.add_appointment(dialog.patient_edit.text(), dialog.doctor_edit.text(), dialog.datetime_edit.text())
            self.load_data()

    def edit_appointment(self):
        current_row = self.appointment_table.currentRow()
        if current_row >= 0:
            data = [self.appointment_table.item(current_row, i).text() for i in range(4)]
            dialog = self.AppointmentDialog(self, data)
            if dialog.exec_() == QDialog.Accepted:
                db.update_appointment(int(data[0]), dialog.patient_edit.text(), dialog.doctor_edit.text(), dialog.datetime_edit.text())
                self.load_data()

    def delete_appointment(self):
        current_row = self.appointment_table.currentRow()
        if current_row >= 0:
            data = [self.appointment_table.item(current_row, i).text() for i in range(4)]
            db.delete_appointment(int(data[0]))
            self.load_data()

    def add_bill(self):
        dialog = self.BillingDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            row = self.billing_table.rowCount()
            self.billing_table.insertRow(row)
            self.billing_table.setItem(row, 0, QTableWidgetItem(str(row + 1)))
            self.billing_table.setItem(row, 1, QTableWidgetItem(dialog.patient_edit.text()))
            self.billing_table.setItem(row, 2, QTableWidgetItem(dialog.amount_edit.text()))
            self.billing_table.setItem(row, 3, QTableWidgetItem(dialog.status_edit.text()))

    def edit_bill(self):
        current_row = self.billing_table.currentRow()
        if current_row >= 0:
            data = [self.billing_table.item(current_row, i).text() for i in range(4)]
            dialog = self.BillingDialog(self, data)
            if dialog.exec_() == QDialog.Accepted:
                self.billing_table.setItem(current_row, 1, QTableWidgetItem(dialog.patient_edit.text()))
                self.billing_table.setItem(current_row, 2, QTableWidgetItem(dialog.amount_edit.text()))
                self.billing_table.setItem(current_row, 3, QTableWidgetItem(dialog.status_edit.text()))

    def delete_bill(self):
        current_row = self.billing_table.currentRow()
        if current_row >= 0:
            self.billing_table.removeRow(current_row)

    def add_item(self):
        dialog = self.InventoryDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            row = self.inventory_table.rowCount()
            self.inventory_table.insertRow(row)
            self.inventory_table.setItem(row, 0, QTableWidgetItem(str(row + 1)))
            self.inventory_table.setItem(row, 1, QTableWidgetItem(dialog.item_edit.text()))
            self.inventory_table.setItem(row, 2, QTableWidgetItem(dialog.quantity_edit.text()))
            self.inventory_table.setItem(row, 3, QTableWidgetItem(dialog.supplier_edit.text()))

    def edit_item(self):
        current_row = self.inventory_table.currentRow()
        if current_row >= 0:
            data = [self.inventory_table.item(current_row, i).text() for i in range(4)]
            dialog = self.InventoryDialog(self, data)
            if dialog.exec_() == QDialog.Accepted:
                self.inventory_table.setItem(current_row, 1, QTableWidgetItem(dialog.item_edit.text()))
                self.inventory_table.setItem(current_row, 2, QTableWidgetItem(dialog.quantity_edit.text()))
                self.inventory_table.setItem(current_row, 3, QTableWidgetItem(dialog.supplier_edit.text()))

    def delete_item(self):
        current_row = self.inventory_table.currentRow()
        if current_row >= 0:
            self.inventory_table.removeRow(current_row)

    def create_menu(self):
        menubar = self.menuBar()
        view_menu = menubar.addMenu('View')
        self.theme_action = QAction('Toggle Dark/Light Mode', self)
        self.theme_action.triggered.connect(self.toggle_theme)
        view_menu.addAction(self.theme_action)

    def toggle_theme(self):
        self.dark_mode = not self.dark_mode
        self.apply_stylesheet()

    def apply_stylesheet(self):
        if self.dark_mode:
            self.setStyleSheet("""
QMainWindow {
    background-color: #2b2b2b;
    color: #ffffff;
}
QTabWidget::pane {
    border: 1px solid #444;
    background: #3c3c3c;
}
QTabBar::tab {
    background: #555;
    color: #fff;
    padding: 10px;
    border: 1px solid #444;
}
QTabBar::tab:selected {
    background: #666;
}
QTableWidget {
    background-color: #3c3c3c;
    color: #fff;
    gridline-color: #555;
}
QPushButton {
    background-color: #555;
    color: #fff;
    border: 1px solid #777;
    padding: 5px;
}
QPushButton:hover {
    background-color: #666;
}
QDialog {
    background-color: #2b2b2b;
    color: #fff;
}
QLineEdit, QTextEdit {
    background-color: #444;
    color: #fff;
    border: 1px solid #666;
}
""")
        else:
            self.setStyleSheet("""
QMainWindow {
    background-color: #f0f0f0;
    color: #000000;
}
QTabWidget::pane {
    border: 1px solid #ccc;
    background: #ffffff;
}
QTabBar::tab {
    background: #e0e0e0;
    color: #000;
    padding: 10px;
    border: 1px solid #ccc;
}
QTabBar::tab:selected {
    background: #ffffff;
}
QTableWidget {
    background-color: #ffffff;
    color: #000;
    gridline-color: #ccc;
}
QPushButton {
    background-color: #e0e0e0;
    color: #000;
    border: 1px solid #aaa;
    padding: 5px;
}
QPushButton:hover {
    background-color: #f0f0f0;
}
QDialog {
    background-color: #f0f0f0;
    color: #000;
}
QLineEdit, QTextEdit {
    background-color: #ffffff;
    color: #000;
    border: 1px solid #ccc;
}
""")

    def load_data(self):
        # Load patients
        patients = db.get_patients()
        self.patient_table.setRowCount(0)
        for patient in patients:
            row = self.patient_table.rowCount()
            self.patient_table.insertRow(row)
            self.patient_table.setItem(row, 0, QTableWidgetItem(str(patient['id'])))
            self.patient_table.setItem(row, 1, QTableWidgetItem(patient['name']))
            self.patient_table.setItem(row, 2, QTableWidgetItem(patient['contact']))
            self.patient_table.setItem(row, 3, QTableWidgetItem(patient['history']))

        # Load doctors
        doctors = db.get_doctors()
        self.doctor_table.setRowCount(0)
        for doctor in doctors:
            row = self.doctor_table.rowCount()
            self.doctor_table.insertRow(row)
            self.doctor_table.setItem(row, 0, QTableWidgetItem(str(doctor['id'])))
            self.doctor_table.setItem(row, 1, QTableWidgetItem(doctor['name']))
            self.doctor_table.setItem(row, 2, QTableWidgetItem(doctor['specialty']))
            self.doctor_table.setItem(row, 3, QTableWidgetItem(doctor['schedule']))

        # Load appointments
        appointments = db.get_appointments()
        self.appointment_table.setRowCount(0)
        for appointment in appointments:
            row = self.appointment_table.rowCount()
            self.appointment_table.insertRow(row)
            self.appointment_table.setItem(row, 0, QTableWidgetItem(str(appointment['id'])))
            self.appointment_table.setItem(row, 1, QTableWidgetItem(appointment['patient']))
            self.appointment_table.setItem(row, 2, QTableWidgetItem(appointment['doctor']))
            self.appointment_table.setItem(row, 3, QTableWidgetItem(appointment['datetime']))

        # Load bills
        bills = db.get_bills()
        self.billing_table.setRowCount(0)
        for bill in bills:
            row = self.billing_table.rowCount()
            self.billing_table.insertRow(row)
            self.billing_table.setItem(row, 0, QTableWidgetItem(str(bill['id'])))
            self.billing_table.setItem(row, 1, QTableWidgetItem(bill['patient']))
            self.billing_table.setItem(row, 2, QTableWidgetItem(str(bill['amount'])))
            self.billing_table.setItem(row, 3, QTableWidgetItem(bill['status']))

        # Load inventory
        inventory = db.get_inventory()
        self.inventory_table.setRowCount(0)
        for item in inventory:
            row = self.inventory_table.rowCount()
            self.inventory_table.insertRow(row)
            self.inventory_table.setItem(row, 0, QTableWidgetItem(str(item['id'])))
            self.inventory_table.setItem(row, 1, QTableWidgetItem(item['item']))
            self.inventory_table.setItem(row, 2, QTableWidgetItem(str(item['quantity'])))
            self.inventory_table.setItem(row, 3, QTableWidgetItem(item['supplier']))

    def animate_tab(self, index):
        from PyQt5.QtWidgets import QGraphicsOpacityEffect
        effect = QGraphicsOpacityEffect(self.tabs)
        self.tabs.setGraphicsEffect(effect)
        animation = QPropertyAnimation(effect, b"opacity")
        animation.setDuration(300)
        animation.setStartValue(0.7)
        animation.setEndValue(1.0)
        animation.setEasingCurve(QEasingCurve.InOutQuad)
        animation.start()
