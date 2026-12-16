import signal, sys
from pathlib import Path
import hashlib
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow
)
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import (
    QFile,
    Qt
)
from PySide6.QtGui import QGuiApplication

# Custom ui loader class and function to make the code cleaner
class UiLoader(QUiLoader):
    def __init__(self, baseinstance):
        super().__init__()
        self.baseinstance = baseinstance

    def createWidget(self, class_name, parent=None, name=""):
        if parent is None and self.baseinstance:
            return self.baseinstance
        return super().createWidget(class_name, parent, name)

def load_ui(ui_path, baseinstance=None):
    loader = UiLoader(baseinstance)
    ui_file = QFile(ui_path)
    if not ui_file.open(QFile.ReadOnly):
        print(f"Error while loading ui file: {ui_path}")
        return None
    widget = loader.load(ui_file)
    ui_file.close()
    return widget


class MainWindow(QMainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()

        current_dir = Path(__file__).resolve().parent
        ui_path = current_dir / "ui" / "MainWindow.ui"
        load_ui(ui_path, self)

        self.connect_ui_events()

    def calculate_password(self):
        master_password = self.passwordInput.text()
        application_url = self.urlInput.text()
        username = self.usernameInput.text()

        mixed_key = master_password + application_url + username

        calculated_password = hashlib.sha3_512()
        calculated_password.update(bytes(mixed_key, 'utf-8'))

        self.calculatedPassword.setText(calculated_password.hexdigest())

    def copy_password(self):
        password = self.calculatedPassword.text()
        QGuiApplication.clipboard().setText(password)
            
    def connect_ui_events(self):
        self.calculateButton.clicked.connect(self.calculate_password)
        self.copyButton.clicked.connect(self.copy_password)

if __name__ == "__main__":
    signal.signal(signal.SIGINT, signal.SIG_DFL) # Handle CTRL+C interrupt
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())