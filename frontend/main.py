from PyQt6.QtWidgets import QTableWidgetItem, QWidget

from database import get_db
from forms.main import Ui_Form
from frontend.order_card import OrderCard
from frontend.order_create import CreateOrderWindow


class MainWindow(QWidget, Ui_Form):
    def __init__(self, user_role):
        super().__init__()
        self.setupUi(self)
        if user_role == "admin":
            self.add_order_btn.setEnabled(True)
            self.add_order_btn.clicked.connect(self.create_order)
        self.ordersrefresh.clicked.connect(self.refresh_order)
        self.pushButton.clicked.connect(self.return_to_login)
        self.role_label.setText(user_role)

        self.tableWidget.cellClicked.connect(self.open_card)

        self.refresh_order()

    def refresh_order(self):
        with get_db().cursor() as cursor:
            cursor.execute("SELECT * FROM orders")
            self.orders = cursor.fetchall()

        self.tableWidget.setColumnCount(3)
        self.tableWidget.setHorizontalHeaderLabels(["ID", "Название", "Цена"])
        self.tableWidget.setRowCount(len(self.orders))
        for row, order in enumerate(self.orders):
            self.tableWidget.setItem(row, 0, QTableWidgetItem(str(order["id"])))
            self.tableWidget.setItem(row, 1, QTableWidgetItem(order["name"]))
            self.tableWidget.setItem(row, 2, QTableWidgetItem(str(order["price"])))

    def open_card(self, row, col):
        self.card = OrderCard(self.orders[row])
        self.card.show()

    def return_to_login(self):
        from frontend.login import LoginWindow

        self.login_wind = LoginWindow()
        self.login_wind.show()
        self.close()

    def create_order(self):
        self.wnd = CreateOrderWindow()
        self.wnd.show()
