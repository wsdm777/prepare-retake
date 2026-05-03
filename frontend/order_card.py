from PyQt6.QtWidgets import QWidget

from forms.order_card import Ui_Form


class OrderCard(QWidget, Ui_Form):
    def __init__(self, order):
        super().__init__()
        self.setupUi(self)
        self.order_id = order.get("id")

        self.name_label.setText(str(order.get("name", "N/A")))
        self.price_label.setText(f"₽{order.get('price', 0)}")
