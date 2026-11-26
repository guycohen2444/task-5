import csv
import os
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QComboBox,
    QPushButton,
    QMessageBox,
)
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
        self.style_axes()
        self.fig.subplots_adjust(left=0.16, right=0.96, top=0.90, bottom=0.14)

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
        self.draw_button.clicked.connect(self.draw_graph)

        self.clear_button = QPushButton("Clear", self)
        self.clear_button.setGeometry(500, 138, 130, 36)
        self.clear_button.clicked.connect(self.clear_graph)

        self.export_button = QPushButton("Export to CSV", self)
        self.export_button.setGeometry(500, 184, 130, 36)
        self.export_button.clicked.connect(self.export_to_csv)

    def style_axes(self):
        self.ax.set_title("Temperature vs. Time", fontsize=11, fontweight="bold", pad=8)
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")
        self.ax.spines["top"].set_visible(False)
        self.ax.spines["right"].set_visible(False)
        self.ax.grid(True, linestyle="--", alpha=0.35)

    def draw_graph(self):
        if self.main_window is None or len(self.main_window.time_history) == 0:
            QMessageBox.information(
                self, "No Data", "Please run the simulation first to collect data."
            )
            return

        selected_body = self.body_combo.currentText()
        time_data = self.main_window.time_history
        existing_labels = [line.get_label() for line in self.ax.get_lines()]

        if selected_body == "Body 1":
            temp_data = self.main_window.body1_temp_history
            if "Body 1" not in existing_labels:
                self.ax.plot(time_data, temp_data, color="red", linewidth=2.0, label="Body 1")
            else:
                run_num = sum(1 for lbl in existing_labels if lbl.startswith("Body 1")) + 1
                self.ax.plot(
                    time_data, temp_data, linewidth=2.0, linestyle="--", label=f"Body 1 (Run {run_num})"
                )
        else:
            temp_data = self.main_window.body2_temp_history
            if "Body 2" not in existing_labels:
                self.ax.plot(time_data, temp_data, color="blue", linewidth=2.0, label="Body 2")
            else:
                run_num = sum(1 for lbl in existing_labels if lbl.startswith("Body 2")) + 1
                self.ax.plot(
                    time_data, temp_data, linewidth=2.0, linestyle="--", label=f"Body 2 (Run {run_num})"
                )

        self.ax.legend(frameon=True)
        self.canvas.draw()

    def clear_graph(self):
        self.ax.clear()
        self.style_axes()
        self.canvas.draw()

    def export_to_csv(self):
        if self.main_window is None or len(self.main_window.time_history) == 0:
            QMessageBox.information(
                self, "No Data", "Please run the simulation first before exporting to CSV."
            )
            return

        base_dir = os.path.dirname(os.path.abspath(__file__))
        csv_path = os.path.join(base_dir, "simulation_results.csv")

        with open(csv_path, "w", newline="", encoding="utf-8-sig") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(["Time (s)", "Temperature 1 (°C)", "Temperature 2 (°C)"])
            for time_val, temp_1, temp_2 in zip(
                self.main_window.time_history,
                self.main_window.body1_temp_history,
                self.main_window.body2_temp_history,
            ):
                writer.writerow([time_val, round(temp_1, 3), round(temp_2, 3)])

        os.startfile(csv_path)


if __name__ == "__main__":
    app = QApplication()
    window = GraphWindow(None)
    window.show()
    app.exec()
