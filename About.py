import sys
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QApplication,
    QDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
)

AUTHOR_NAME = "Guy Cohen"
AUTHOR_EMAIL = "guycohen24444@gmail.com"
LINKEDIN_URL = "https://www.linkedin.com/in/guy-cohen-4294a6366/"
GITHUB_REPO_URL = "https://github.com/guycohen2444/task-5"
ABOUT_IMAGE_NAME = "image.png"


class AboutWindow(QDialog):
    """Styled About dialog displaying author photo, contact details, LinkedIn, and GitHub repo."""

    def __init__(self, app_title="About", parent=None):
        super().__init__(parent)
        self.setWindowTitle("About")
        self.setFixedWidth(420)
        self.setModal(True)

        css_path = Path(__file__).resolve().parent / "style.css"
        if css_path.exists():
            self.setStyleSheet(css_path.read_text(encoding="utf-8"))

        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(20, 20, 20, 20)
        root_layout.setSpacing(14)

        card = QFrame()
        card.setObjectName("aboutCard")
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(20, 20, 20, 20)
        card_layout.setSpacing(10)

        self.image_label = QLabel()
        self.image_label.setObjectName("aboutImage")
        self.image_label.setFixedSize(180, 180)
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        image_path = Path(__file__).resolve().parent / ABOUT_IMAGE_NAME
        pixmap = QPixmap(str(image_path))
        if image_path.exists() and not pixmap.isNull():
            scaled = pixmap.scaled(
                self.image_label.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
            self.image_label.setPixmap(scaled)
        else:
            self.image_label.setText(f"Missing {ABOUT_IMAGE_NAME}")

        title_label = QLabel(app_title)
        title_label.setObjectName("aboutTitle")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.name_label = QLabel(f"<b>Name:</b> {AUTHOR_NAME}")
        self.name_label.setObjectName("aboutMeta")

        self.email_label = QLabel(
            f'<b>Email:</b> <a href="mailto:{AUTHOR_EMAIL}">{AUTHOR_EMAIL}</a>'
        )
        self.email_label.setObjectName("aboutMeta")
        self.email_label.setOpenExternalLinks(True)
        self.email_label.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextBrowserInteraction
        )

        self.link_label = QLabel(
            f'<b>LinkedIn:</b> <a href="{LINKEDIN_URL}">My LinkedIn Profile</a>'
        )
        self.link_label.setObjectName("aboutLink")
        self.link_label.setOpenExternalLinks(True)
        self.link_label.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextBrowserInteraction
        )

        self.github_label = QLabel(
            f'<b>GitHub Repository:</b><br>'
            f'<a href="{GITHUB_REPO_URL}">{GITHUB_REPO_URL}</a>'
        )
        self.github_label.setObjectName("aboutLink")
        self.github_label.setOpenExternalLinks(True)
        self.github_label.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextBrowserInteraction
        )
        self.github_label.setWordWrap(True)

        card_layout.addWidget(
            self.image_label, alignment=Qt.AlignmentFlag.AlignHCenter
        )
        card_layout.addWidget(title_label)
        card_layout.addSpacing(4)
        card_layout.addWidget(self.name_label)
        card_layout.addWidget(self.email_label)
        card_layout.addWidget(self.link_label)
        card_layout.addWidget(self.github_label)

        root_layout.addWidget(card)

        button_row = QHBoxLayout()
        button_row.addStretch()

        close_btn = QPushButton("Close")
        close_btn.setObjectName("primaryButton")
        close_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        close_btn.clicked.connect(self.accept)
        button_row.addWidget(close_btn)

        root_layout.addLayout(button_row)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    css_path = Path(__file__).resolve().parent / "style.css"
    if css_path.exists():
        app.setStyleSheet(css_path.read_text(encoding="utf-8"))
    dialog = AboutWindow(app_title="Heat Transfer")
    dialog.show()
    sys.exit(app.exec())
