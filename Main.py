import os
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QSlider,
    QDoubleSpinBox,
    QPushButton,
)
from PySide6.QtCore import Qt
from About import About
from GraphWindow import GraphWindow


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.about_window = About()
        self.graph_window = GraphWindow(self)
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer")
        self.setFixedSize(670, 415)

        base_dir = os.path.dirname(os.path.abspath(__file__))
        css_path = os.path.join(base_dir, "style.css")
        if os.path.exists(css_path):
            with open(css_path, "r", encoding="utf-8") as css_file:
                self.setStyleSheet(css_file.read())

        # Titles above the two bodies
        self.left_title_label = QLabel("Body 1", self)
        self.left_title_label.setGeometry(105, 18, 120, 24)
        self.left_title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.left_title_label.setStyleSheet("font-weight: bold; font-size: 11pt;")

        self.right_title_label = QLabel("Body 2", self)
        self.right_title_label.setGeometry(445, 18, 120, 24)
        self.right_title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.right_title_label.setStyleSheet("font-weight: bold; font-size: 11pt;")

        # Thermal bridge between Body 1 and Body 2
        self.bridge_label = QLabel("", self)
        self.bridge_label.setGeometry(225, 128, 220, 24)
        self.bridge_label.setStyleSheet(
            "background-color: #cbd5e1; border-top: 2px solid #64748b; border-bottom: 2px solid #64748b;"
        )

        # Conductivity control above bridge
        self.conductivity_title_label = QLabel("Conductivity", self)
        self.conductivity_title_label.setGeometry(265, 68, 140, 22)
        self.conductivity_title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.conductivity_spinbox = QDoubleSpinBox(self)
        self.conductivity_spinbox.setGeometry(265, 94, 140, 28)
        self.conductivity_spinbox.setRange(0.01, 1000.0)
        self.conductivity_spinbox.setDecimals(2)
        self.conductivity_spinbox.setSingleStep(0.1)
        self.conductivity_spinbox.setSuffix(" J/s°C")
        self.conductivity_spinbox.setValue(1.00)

        # Left slider and Left body block
        self.left_temp_slider = QSlider(Qt.Orientation.Vertical, self)
        self.left_temp_slider.setGeometry(50, 50, 28, 180)
        self.left_temp_slider.setRange(0, 200)
        self.left_temp_slider.setValue(200)

        self.left_body_label = QLabel("", self)
        self.left_body_label.setGeometry(105, 50, 120, 180)
        self.left_body_label.setStyleSheet(
            "background-color: rgb(255, 0, 0); border: 2px solid #334155; border-radius: 6px;"
        )

        # Right body block and Right slider
        self.right_body_label = QLabel("", self)
        self.right_body_label.setGeometry(445, 50, 120, 180)
        self.right_body_label.setStyleSheet(
            "background-color: rgb(0, 0, 0); border: 2px solid #334155; border-radius: 6px;"
        )

        self.right_temp_slider = QSlider(Qt.Orientation.Vertical, self)
        self.right_temp_slider.setGeometry(592, 50, 28, 180)
        self.right_temp_slider.setRange(0, 200)
        self.right_temp_slider.setValue(0)

        # Left Body numeric displays and inputs
        self.left_temp_title = QLabel("Temp.", self)
        self.left_temp_title.setGeometry(30, 258, 65, 28)

        self.left_temp_label = QLabel("200.0 °C", self)
        self.left_temp_label.setGeometry(100, 258, 138, 28)
        self.left_temp_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.left_temp_label.setStyleSheet(
            "background-color: #e2e8f0; border: 1px solid #94a3b8; border-radius: 4px; font-weight: bold;"
        )

        self.left_mass_title = QLabel("Mass", self)
        self.left_mass_title.setGeometry(30, 300, 65, 28)

        self.left_mass_spinbox = QDoubleSpinBox(self)
        self.left_mass_spinbox.setGeometry(100, 300, 138, 28)
        self.left_mass_spinbox.setRange(0.01, 10000.0)
        self.left_mass_spinbox.setDecimals(2)
        self.left_mass_spinbox.setSingleStep(1.0)
        self.left_mass_spinbox.setSuffix(" kg")
        self.left_mass_spinbox.setValue(10.00)

        self.left_heat_cap_title = QLabel("H. Cap.", self)
        self.left_heat_cap_title.setGeometry(30, 342, 65, 28)

        self.left_heat_cap_spinbox = QDoubleSpinBox(self)
        self.left_heat_cap_spinbox.setGeometry(100, 342, 138, 28)
        self.left_heat_cap_spinbox.setRange(0.01, 10000.0)
        self.left_heat_cap_spinbox.setDecimals(2)
        self.left_heat_cap_spinbox.setSingleStep(0.1)
        self.left_heat_cap_spinbox.setSuffix(" J/kg°C")
        self.left_heat_cap_spinbox.setValue(0.40)

        # Center control buttons
        self.start_stop_button = QPushButton("Start", self)
        self.start_stop_button.setGeometry(280, 256, 110, 36)
        self.start_stop_button.setCheckable(True)

        self.graphs_button = QPushButton("Graphs", self)
        self.graphs_button.setGeometry(280, 302, 110, 34)
        self.graphs_button.clicked.connect(self.open_graph_window)

        self.about_button = QPushButton("About", self)
        self.about_button.setGeometry(280, 346, 110, 34)
        self.about_button.clicked.connect(self.open_about_window)

        # Right Body numeric displays and inputs
        self.right_temp_label = QLabel("0.0 °C", self)
        self.right_temp_label.setGeometry(432, 258, 138, 28)
        self.right_temp_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.right_temp_label.setStyleSheet(
            "background-color: #e2e8f0; border: 1px solid #94a3b8; border-radius: 4px; font-weight: bold;"
        )

        self.right_temp_title = QLabel("Temp.", self)
        self.right_temp_title.setGeometry(578, 258, 65, 28)

        self.right_mass_spinbox = QDoubleSpinBox(self)
        self.right_mass_spinbox.setGeometry(432, 300, 138, 28)
        self.right_mass_spinbox.setRange(0.01, 10000.0)
        self.right_mass_spinbox.setDecimals(2)
        self.right_mass_spinbox.setSingleStep(1.0)
        self.right_mass_spinbox.setSuffix(" kg")
        self.right_mass_spinbox.setValue(10.00)

        self.right_mass_title = QLabel("Mass", self)
        self.right_mass_title.setGeometry(578, 300, 65, 28)

        self.right_heat_cap_spinbox = QDoubleSpinBox(self)
        self.right_heat_cap_spinbox.setGeometry(432, 342, 138, 28)
        self.right_heat_cap_spinbox.setRange(0.01, 10000.0)
        self.right_heat_cap_spinbox.setDecimals(2)
        self.right_heat_cap_spinbox.setSingleStep(0.1)
        self.right_heat_cap_spinbox.setSuffix(" J/kg°C")
        self.right_heat_cap_spinbox.setValue(0.40)

        self.right_heat_cap_title = QLabel("H. Cap.", self)
        self.right_heat_cap_title.setGeometry(578, 342, 65, 28)

    def open_graph_window(self):
        self.graph_window.show()
        self.graph_window.raise_()
        self.graph_window.activateWindow()

    def open_about_window(self):
        self.about_window.show()
        self.about_window.raise_()
        self.about_window.activateWindow()


if __name__ == "__main__":
    app = QApplication()
    window = HeatTransfer()
    window.show()
    app.exec()
