import os
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QSlider,
    QDoubleSpinBox,
    QPushButton,
)
from PySide6.QtCore import Qt, QTimer
from Body import Body
from About import AboutWindow
from GraphWindow import GraphWindow


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.about_window = AboutWindow(app_title="Heat Transfer", parent=self)
        self.graph_window = GraphWindow(self)

        self.left_body = None
        self.right_body = None
        self.left_temperature = 200.0
        self.right_temperature = 0.0
        self.dt = 0.1

        self.current_time = 0.0
        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)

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
        self.conductivity_spinbox.setRange(0.01, 100.0)
        self.conductivity_spinbox.setDecimals(2)
        self.conductivity_spinbox.setSingleStep(0.1)
        self.conductivity_spinbox.setSuffix(" J/s°C")
        self.conductivity_spinbox.setValue(1.00)

        # Left slider and Left body block
        self.left_temp_slider = QSlider(Qt.Orientation.Vertical, self)
        self.left_temp_slider.setGeometry(50, 50, 28, 180)
        self.left_temp_slider.setRange(0, 200)
        self.left_temp_slider.setValue(200)
        self.left_temp_slider.valueChanged.connect(self.left_temperature_changed)

        self.left_body_label = QLabel("", self)
        self.left_body_label.setGeometry(105, 50, 120, 180)
        self.update_body_color(self.left_body_label, 200.0)

        # Right body block and Right slider
        self.right_body_label = QLabel("", self)
        self.right_body_label.setGeometry(445, 50, 120, 180)
        self.update_body_color(self.right_body_label, 0.0)

        self.right_temp_slider = QSlider(Qt.Orientation.Vertical, self)
        self.right_temp_slider.setGeometry(592, 50, 28, 180)
        self.right_temp_slider.setRange(0, 200)
        self.right_temp_slider.setValue(0)
        self.right_temp_slider.valueChanged.connect(self.right_temperature_changed)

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
        self.left_mass_spinbox.setRange(0.10, 1000.0)
        self.left_mass_spinbox.setDecimals(2)
        self.left_mass_spinbox.setSingleStep(1.0)
        self.left_mass_spinbox.setSuffix(" kg")
        self.left_mass_spinbox.setValue(10.00)

        self.left_heat_cap_title = QLabel("H. Cap.", self)
        self.left_heat_cap_title.setGeometry(30, 342, 65, 28)

        self.left_heat_cap_spinbox = QDoubleSpinBox(self)
        self.left_heat_cap_spinbox.setGeometry(100, 342, 138, 28)
        self.left_heat_cap_spinbox.setRange(0.10, 10000.0)
        self.left_heat_cap_spinbox.setDecimals(2)
        self.left_heat_cap_spinbox.setSingleStep(0.1)
        self.left_heat_cap_spinbox.setSuffix(" J/kg°C")
        self.left_heat_cap_spinbox.setValue(0.40)

        # Center control buttons
        self.start_stop_button = QPushButton("Start", self)
        self.start_stop_button.setGeometry(280, 256, 110, 36)
        self.start_stop_button.setCheckable(True)
        self.start_stop_button.toggled.connect(self.start_stop_button_method)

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
        self.right_mass_spinbox.setRange(0.10, 1000.0)
        self.right_mass_spinbox.setDecimals(2)
        self.right_mass_spinbox.setSingleStep(1.0)
        self.right_mass_spinbox.setSuffix(" kg")
        self.right_mass_spinbox.setValue(10.00)

        self.right_mass_title = QLabel("Mass", self)
        self.right_mass_title.setGeometry(578, 300, 65, 28)

        self.right_heat_cap_spinbox = QDoubleSpinBox(self)
        self.right_heat_cap_spinbox.setGeometry(432, 342, 138, 28)
        self.right_heat_cap_spinbox.setRange(0.10, 10000.0)
        self.right_heat_cap_spinbox.setDecimals(2)
        self.right_heat_cap_spinbox.setSingleStep(0.1)
        self.right_heat_cap_spinbox.setSuffix(" J/kg°C")
        self.right_heat_cap_spinbox.setValue(0.40)

        self.right_heat_cap_title = QLabel("H. Cap.", self)
        self.right_heat_cap_title.setGeometry(578, 342, 65, 28)

    def update_body_color(self, body_label, temperature):
        red_value = int(round((temperature / 200.0) * 255))
        if red_value < 0:
            red_value = 0
        elif red_value > 255:
            red_value = 255

        body_label.setStyleSheet(
            f"background-color: rgb({red_value}, 0, 0); border: 2px solid #334155; border-radius: 6px;"
        )

    def left_temperature_changed(self):
        slider_value = self.left_temp_slider.value()
        self.left_temperature = float(slider_value)
        self.left_temp_label.setText(f"{self.left_temperature:.1f} °C")
        self.update_body_color(self.left_body_label, self.left_temperature)

        if self.left_body is not None and self.timer.isActive():
            self.left_body.temperature = self.left_temperature

    def right_temperature_changed(self):
        slider_value = self.right_temp_slider.value()
        self.right_temperature = float(slider_value)
        self.right_temp_label.setText(f"{self.right_temperature:.1f} °C")
        self.update_body_color(self.right_body_label, self.right_temperature)

        if self.right_body is not None and self.timer.isActive():
            self.right_body.temperature = self.right_temperature

    def start_stop_button_method(self):
        if self.start_stop_button.isChecked():
            self.start_stop_button.setText("Stop")

            left_mass = self.left_mass_spinbox.value()
            left_heat_cap = self.left_heat_cap_spinbox.value()
            right_mass = self.right_mass_spinbox.value()
            right_heat_cap = self.right_heat_cap_spinbox.value()

            self.left_body = Body(left_mass, left_heat_cap, self.left_temperature)
            self.right_body = Body(right_mass, right_heat_cap, self.right_temperature)

            self.current_time = 0.0
            self.time_history = []
            self.body1_temp_history = []
            self.body2_temp_history = []

            self.time_history.append(self.current_time)
            self.body1_temp_history.append(self.left_body.temperature)
            self.body2_temp_history.append(self.right_body.temperature)

            self.left_mass_spinbox.setEnabled(False)
            self.left_heat_cap_spinbox.setEnabled(False)
            self.right_mass_spinbox.setEnabled(False)
            self.right_heat_cap_spinbox.setEnabled(False)

            self.timer.start(int(self.dt * 1000))
        else:
            self.start_stop_button.setText("Start")
            self.timer.stop()

            self.left_mass_spinbox.setEnabled(True)
            self.left_heat_cap_spinbox.setEnabled(True)
            self.right_mass_spinbox.setEnabled(True)
            self.right_heat_cap_spinbox.setEnabled(True)

    def timer_method(self):
        conductivity = self.conductivity_spinbox.value()
        temp_1 = self.left_body.temperature
        temp_2 = self.right_body.temperature

        heat_current_1 = conductivity * (temp_2 - temp_1)
        heat_current_2 = conductivity * (temp_1 - temp_2)

        delta_q1 = heat_current_1 * self.dt
        delta_q2 = heat_current_2 * self.dt

        new_temp_1 = self.left_body.add_heat(delta_q1)
        new_temp_2 = self.right_body.add_heat(delta_q2)

        self.current_time = round(self.current_time + self.dt, 2)
        self.time_history.append(self.current_time)
        self.body1_temp_history.append(new_temp_1)
        self.body2_temp_history.append(new_temp_2)

        self.left_temperature = new_temp_1
        self.right_temperature = new_temp_2

        self.left_temp_slider.blockSignals(True)
        self.left_temp_slider.setValue(int(round(new_temp_1)))
        self.left_temp_slider.blockSignals(False)

        self.right_temp_slider.blockSignals(True)
        self.right_temp_slider.setValue(int(round(new_temp_2)))
        self.right_temp_slider.blockSignals(False)

        self.left_temp_label.setText(f"{new_temp_1:.1f} °C")
        self.right_temp_label.setText(f"{new_temp_2:.1f} °C")

        self.update_body_color(self.left_body_label, new_temp_1)
        self.update_body_color(self.right_body_label, new_temp_2)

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
