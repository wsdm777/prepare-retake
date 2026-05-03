from PyQt6.QtWidgets import QMessageBox, QWidget

from database import get_db
from forms.login import Ui_Form as LoginForm
from frontend.main import MainWindow


class LoginWindow(QWidget, LoginForm):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.loginbutton.clicked.connect(self.login)
        self.guestbutton.clicked.connect(self.guest_login)

    def login(self):
        login = self.loginline.text()
        pwd = self.pwdline.text()

        if not all([login, pwd]):
            QMessageBox.warning(self, "Ошибка", "Введите логин и пароль")
            return

        with get_db().cursor() as cursor:
            cursor.execute(
                "SELECT * FROM users WHERE login = %s and password = %s", (login, pwd)
            )
            user = cursor.fetchone()

        if not user:
            QMessageBox.warning(self, "Ошибка", "Пользователь не найден")
            return
        with get_db().cursor() as cursor:
            cursor.execute("SELECT * FROM roles WHERE id = %s", (user["role_id"]))
            role = cursor.fetchone()
        self.main_wind = MainWindow(role["role_name"])
        self.main_wind.show()
        self.close()

    def guest_login(self):
        self.main_wind = MainWindow("Гость")
        self.main_wind.show()
        self.close()
