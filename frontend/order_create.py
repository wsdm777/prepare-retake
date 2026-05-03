from PyQt6.QtWidgets import QMessageBox, QWidget

from database import get_db
from forms.order_create import Ui_Form as OrderForm


class CreateOrderWindow(QWidget, OrderForm):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.createbtn.clicked.connect(self.create_order)

    def create_order(self):
        name = self.name_edit.text()
        price = self.price_edit.text()

        if not all([name, price]):
            QMessageBox.warning(self, "Ошибка", "Введите название и цену")
            return

        with get_db().cursor() as cursor:
            cursor.execute(
                "INSERT INTO orders(name, price) VALUES (%s, %s)", (name, price)
            )
        self.close()
