import os
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QPushButton
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt


class About(QWidget):
    def __init__(self):
        super().__init__()
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("About - Heat Transfer")
        self.setFixedSize(480, 495)

        base_dir = os.path.dirname(os.path.abspath(__file__))
        css_path = os.path.join(base_dir, "style.css")
        if os.path.exists(css_path):
            with open(css_path, "r", encoding="utf-8") as css_file:
                self.setStyleSheet(css_file.read())

        self.image_label = QLabel(self)
        self.image_label.setGeometry(30, 20, 420, 165)
        self.image_label.setScaledContents(True)
        self.image_label.setStyleSheet(
            "border: 1px solid #cbd5e1; border-radius: 8px; background-color: #ffffff;"
        )

        image_path = os.path.join(base_dir, "about_banner.png")
        if os.path.exists(image_path):
            self.image_label.setPixmap(QPixmap(image_path))
        else:
            self.image_label.setText("Heat Conduction Simulation")
            self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.title_label = QLabel("Heat Conduction Simulation", self)
        self.title_label.setGeometry(30, 198, 420, 32)
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_label.setStyleSheet(
            "font-size: 15pt; font-weight: bold; color: #0f172a;"
        )

        description_text = (
            "Interactive simulation of thermal conduction between two physical bodies.\n\n"
            "Adjust initial temperatures, masses, specific heat capacities, and thermal "
            "conductivity, then track real-time temperature evolution and export results.\n\n"
            "Author: Guy Cohen\n"
            "Course: Computer Physics / Mechatronics (Dr. Tal Alon)"
        )
        self.description_label = QLabel(description_text, self)
        self.description_label.setGeometry(30, 238, 420, 155)
        self.description_label.setWordWrap(True)
        self.description_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.description_label.setStyleSheet(
            "background-color: #ffffff; border: 1px solid #cbd5e1; "
            "border-radius: 8px; padding: 12px; color: #334155;"
        )

        self.github_link_label = QLabel(
            '<a href="https://github.com/guycohen2444/task-5" '
            'style="color: #2563eb; font-weight: bold; font-size: 10.5pt;">'
            "Project Repository on GitHub (guycohen2444/task-5)</a>",
            self,
        )
        self.github_link_label.setGeometry(30, 403, 420, 28)
        self.github_link_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.github_link_label.setOpenExternalLinks(True)

        self.close_button = QPushButton("Close", self)
        self.close_button.setGeometry(190, 442, 100, 34)
        self.close_button.clicked.connect(self.close)


if __name__ == "__main__":
    app = QApplication()
    window = About()
    window.show()
    app.exec()
