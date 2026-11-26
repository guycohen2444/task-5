import os
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QComboBox, QPushButton
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas


class GraphWindow(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Graph Window")
        self.setFixedSize(650, 430)

        base_dir = os.path.dirname(os.path.abspath(__file__))
        css_path = os.path.join(base_dir, "style.css")
        if os.path.exists(css_path):
            with open(css_path, "r", encoding="utf-8") as css_file:
                self.setStyleSheet(css_file.read())

        self.fig, self.ax = plt.subplots(1, 1, figsize=(4.6, 3.9), dpi=100)
        self.fig.patch.set_facecolor("#ffffff")
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")
        self.ax.spines["top"].set_visible(False)
        self.ax.spines["right"].set_visible(False)
        self.fig.subplots_adjust(left=0.16, right=0.96, top=0.94, bottom=0.14)

        self.canvas = FigureCanvas(self.fig)
        self.canvas.setParent(self)
        self.canvas.setGeometry(20, 20, 460, 390)

        self.body_select_label = QLabel("Select Body:", self)
        self.body_select_label.setGeometry(500, 20, 130, 22)

        self.body_combo = QComboBox(self)
        self.body_combo.setGeometry(500, 46, 130, 30)
        self.body_combo.addItems(["Body 1", "Body 2"])

        self.draw_button = QPushButton("Draw", self)
        self.draw_button.setGeometry(500, 92, 130, 36)

        self.clear_button = QPushButton("Clear", self)
        self.clear_button.setGeometry(500, 138, 130, 36)

        self.export_button = QPushButton("Export to CSV", self)
        self.export_button.setGeometry(500, 184, 130, 36)


if __name__ == "__main__":
    app = QApplication()
    window = GraphWindow(None)
    window.show()
    app.exec()
