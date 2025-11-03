import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QToolButton, QSizePolicy
)
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import Qt, QUrl, QPoint
from PyQt5.QtGui import QIcon


class FloatingWindow(QMainWindow):
    def __init__(self, url):
        super().__init__()
        self.setWindowTitle("Mini Navegador - PIP")
        self.setWindowFlags(Qt.WindowStaysOnTopHint | Qt.FramelessWindowHint)
        self.setGeometry(300, 300, 500, 350)
        self.offset = None  # posição do mouse ao mover

        # ----- Layout principal -----
        central_widget = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)

        # ----- Barra de controle -----
        control_bar = QHBoxLayout()
        control_bar.setContentsMargins(5, 5, 5, 5)

        btn_close = QToolButton()
        btn_close.setText("✕")
        btn_close.setStyleSheet("color: white; background-color: #e74c3c; border: none; border-radius: 6px;")
        btn_close.clicked.connect(self.close)

        btn_minimize = QToolButton()
        btn_minimize.setText("—")
        btn_minimize.setStyleSheet("color: white; background-color: #f39c12; border: none; border-radius: 6px;")
        btn_minimize.clicked.connect(self.showMinimized)

        btn_resize = QToolButton()
        btn_resize.setText("⬜")
        btn_resize.setStyleSheet("color: white; background-color: #27ae60; border: none; border-radius: 6px;")
        btn_resize.clicked.connect(self.toggle_size)

        control_bar.addWidget(btn_close)
        control_bar.addWidget(btn_minimize)
        control_bar.addWidget(btn_resize)
        control_bar.addStretch()

        # ----- Navegador -----
        self.browser = QWebEngineView()
        self.browser.setUrl(QUrl(url))

        layout.addLayout(control_bar)
        layout.addWidget(self.browser)
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

        # Estado para alternar tamanho
        self.is_small = False

        # Estilo geral
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1e1e1e;
            }
        """)

    # ---- alternar tamanho (PIP / normal)
    def toggle_size(self):
        if not self.is_small:
            self.resize(300, 200)
            self.is_small = True
        else:
            self.resize(500, 350)
            self.is_small = False

    # ---- mover a janela com o mouse ----
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.offset = event.pos()

    def mouseMoveEvent(self, event):
        if self.offset is not None:
            self.move(self.pos() + event.pos() - self.offset)

    def mouseReleaseEvent(self, event):
        self.offset = None


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mini Navegador - Launcher")
        self.setGeometry(200, 200, 500, 120)

        container = QWidget()
        layout = QVBoxLayout()

        # Campo + botão
        url_layout = QHBoxLayout()
        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText("Cole a URL aqui... (ex: https://youtube.com)")
        self.url_input.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        open_btn = QPushButton("Abrir janela PIP")
        open_btn.setStyleSheet("background-color: #2980b9; color: white; padding: 6px 12px; border-radius: 6px;")
        open_btn.clicked.connect(self.open_floating_window)

        url_layout.addWidget(self.url_input)
        url_layout.addWidget(open_btn)

        layout.addLayout(url_layout)
        container.setLayout(layout)
        self.setCentralWidget(container)

    def open_floating_window(self):
        url = self.url_input.text().strip()
        if not url.startswith("http"):
            url = "https://" + url
        self.floating_window = FloatingWindow(url)
        self.floating_window.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_window = MainWindow()
    main_window.show()
    sys.exit(app.exec_())
