import sys
from PyQt6.QtCore import QUrl, Qt
from PyQt6.QtWidgets import (QApplication, QMainWindow, QLineEdit, QVBoxLayout, 
                             QWidget, QPushButton, QHBoxLayout)
from PyQt6.QtWebEngineWidgets import QWebEngineView

# Твоя лютая стартовая страница с неоном и кастомным курсором
HOME_HTML = """
<html>
<style>
    body { 
        background-color: #0a0a0a; color: #00ff00; 
        display: flex; flex-direction: column; justify-content: center; 
        align-items: center; height: 100vh; margin: 0;
        font-family: 'Segoe UI', sans-serif;
        cursor: crosshair;
    }
    .container {
        border: 1px solid #1a1a1a; padding: 60px; border-radius: 20px;
        background: linear-gradient(145deg, #0f0f0f, #050505);
        box-shadow: 0 0 40px rgba(0, 255, 0, 0.1);
        text-align: center;
    }
    h1 { 
        font-size: 85px; margin: 0; letter-spacing: 5px;
        text-shadow: 0 0 15px #00ff00, 0 0 30px #00ff00;
    }
    p { color: #555; font-size: 18px; text-transform: uppercase; margin-top: 15px; }
</style>
<body>
    <div class="container">
        <h1>ALUN7</h1>
        <p>Ultra Light Engine // Alunikas Lab</p>
    </div>
</body>
</html>
"""

class Alun7Browser(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Alun7browser v1.0")
        self.resize(1200, 850)
        self.setStyleSheet("background-color: #0a0a0a;")

        self.browser = QWebEngineView()
        self.browser.setHtml(HOME_HTML)

        self.url_bar = QLineEdit()
        self.url_bar.setPlaceholderText("Search or enter URL...")
        self.url_bar.setStyleSheet("""
            QLineEdit {
                background-color: #1a1a1a; border: 1px solid #333;
                border-radius: 10px; color: #eee; padding: 10px 15px;
                font-size: 14px; margin: 5px;
            }
            QLineEdit:focus { border: 1px solid #00ff00; }
        """)
        self.url_bar.returnPressed.connect(self.navigate_to_url)

        btn_style = """
            QPushButton {
                background-color: #1a1a1a; color: #00ff00; border: 1px solid #333;
                border-radius: 10px; padding: 10px 20px; font-weight: bold; margin: 5px;
            }
            QPushButton:hover { background-color: #00ff00; color: #000; border: 1px solid #00ff00; }
        """
        
        self.back_btn = QPushButton("←")
        self.back_btn.setStyleSheet(btn_style)
        self.back_btn.clicked.connect(self.browser.back)
        
        self.reload_btn = QPushButton("↻")
        self.reload_btn.setStyleSheet(btn_style)
        self.reload_btn.clicked.connect(self.browser.reload)

        top_bar = QHBoxLayout()
        top_bar.addWidget(self.back_btn)
        top_bar.addWidget(self.reload_btn)
        top_bar.addWidget(self.url_bar)

        main_layout = QVBoxLayout()
        main_layout.addLayout(top_bar)
        main_layout.addWidget(self.browser)
        main_layout.setContentsMargins(0,0,0,0)

        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)

    def navigate_to_url(self):
        url = self.url_bar.text()
        if "." not in url: url = f"https://www.google.com/search?q={url}"
        elif not url.startswith('http'): url = 'https://' + url
        self.browser.setUrl(QUrl(url))

app = QApplication(sys.argv)
window = Alun7Browser()
window.show()
sys.exit(app.exec())
