import sys
import json
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *


class SkyRouteApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SkyRoute AI")
        self.setGeometry(100, 50, 1300, 750)
        self.setStyleSheet("background-color: #050b18; color: white;")
        self.show_landing()

    def clear_window(self):
        layout = self.layout()
        if layout:
            QWidget().setLayout(layout)

    def show_landing(self):
        self.clear_window()

        self.setStyleSheet("""
            QWidget {
                background-image: url("landing_bg.jpg");
                background-repeat: no-repeat;
                background-position: center;
                background-size: cover;
                color: white;
            }
        """)

        main = QVBoxLayout()
        main.setContentsMargins(60, 40, 60, 60)

        logo = QLabel("SKYROUTE AI")
        logo.setFont(QFont("Arial", 18, QFont.Bold))
        logo.setStyleSheet("color: #00eaff; background: transparent;")

        main.addWidget(logo, alignment=Qt.AlignLeft)

        main.addStretch()

        title = QLabel("SKYROUTE AI")
        title.setFont(QFont("Arial", 58, QFont.Bold))
        title.setStyleSheet("color: white; background: transparent;")

        subtitle = QLabel("Simulate. Validate. Fly with Confidence.")
        subtitle.setFont(QFont("Arial", 22))
        subtitle.setStyleSheet("color: #b8f6ff; background: transparent;")

        btn_layout = QHBoxLayout()

        launch_btn = QPushButton("Launch Platform")
        demo_btn = QPushButton("View Demo")

        for btn in [launch_btn, demo_btn]:
            btn.setFixedSize(180, 50)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: rgba(0, 234, 255, 0.18);
                    border: 2px solid #00eaff;
                    border-radius: 12px;
                    color: white;
                    font-size: 16px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: rgba(0, 234, 255, 0.35);
                }
            """)

        launch_btn.clicked.connect(self.show_dashboard)

        btn_layout.addWidget(launch_btn)
        btn_layout.addWidget(demo_btn)
        btn_layout.addStretch()

        main.addWidget(title)
        main.addWidget(subtitle)
        main.addSpacing(25)
        main.addLayout(btn_layout)

        main.addStretch()

        self.setLayout(main)

    def show_dashboard(self):
        self.clear_window()

        self.setStyleSheet("""
            QWidget {
                background-color: #050b18;
                color: white;
                font-family: Arial;
            }
        """)

        main = QHBoxLayout()
        main.setContentsMargins(20, 20, 20, 20)
        main.setSpacing(20)

        left_panel = self.create_left_panel()
        center_panel = self.create_center_panel()
        right_panel = self.create_right_panel()

        main.addWidget(left_panel, 25)
        main.addWidget(center_panel, 50)
        main.addWidget(right_panel, 25)

        self.setLayout(main)

    def panel_style(self):
        return """
            QFrame {
                background-color: rgba(8, 20, 40, 220);
                border: 1px solid #00eaff;
                border-radius: 18px;
            }
        """

    def create_left_panel(self):
        frame = QFrame()
        frame.setStyleSheet(self.panel_style())
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)

        title = QLabel("Delivery Input")
        title.setFont(QFont("Arial", 20, QFont.Bold))
        title.setStyleSheet("color: #00eaff; border: none;")

        layout.addWidget(title)
        layout.addSpacing(15)

        self.start_box = self.create_dropdown("Start Location")
        self.delivery1_box = self.create_dropdown("Delivery 1")
        self.delivery2_box = self.create_dropdown("Delivery 2")
        self.goal_box = self.create_dropdown("Goal Location")

        layout.addWidget(self.start_box)
        layout.addWidget(self.delivery1_box)
        layout.addWidget(self.delivery2_box)
        layout.addWidget(self.goal_box)

        layout.addSpacing(20)

        buttons = [
            "Run Navigation",
            "Load Unity View",
            "Export JSON"
        ]

        for text in buttons:
            btn = QPushButton(text)
            btn.setFixedHeight(45)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: rgba(0, 234, 255, 0.18);
                    border: 1px solid #00eaff;
                    border-radius: 10px;
                    color: white;
                    font-size: 15px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: rgba(0, 234, 255, 0.35);
                }
            """)

            if text == "Run Navigation":
                btn.clicked.connect(self.run_navigation)

            if text == "Export JSON":
                btn.clicked.connect(self.export_json)

            layout.addWidget(btn)

        layout.addStretch()
        frame.setLayout(layout)
        return frame

    def create_dropdown(self, label_text):
        box = QGroupBox(label_text)
        box.setStyleSheet("""
            QGroupBox {
                color: #b8f6ff;
                border: 1px solid rgba(0, 234, 255, 0.4);
                border-radius: 10px;
                margin-top: 12px;
                padding: 10px;
                font-size: 14px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
            QComboBox {
                background-color: #081428;
                border: 1px solid #00eaff;
                border-radius: 8px;
                padding: 8px;
                color: white;
                font-size: 14px;
            }
        """)

        layout = QVBoxLayout()

        dropdown = QComboBox()
        dropdown.addItems([
            "Warehouse",
            "City Center",
            "Tech Park",
            "Hospital",
            "School",
            "Mall",
            "Airport Zone"
        ])

        layout.addWidget(dropdown)
        box.setLayout(layout)

        box.dropdown = dropdown
        return box

    def create_center_panel(self):
        frame = QFrame()
        frame.setStyleSheet(self.panel_style())

        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)

        title = QLabel("Unity Display")
        title.setFont(QFont("Arial", 20, QFont.Bold))
        title.setStyleSheet("color: #00eaff; border: none;")

        unity_frame = QFrame()
        unity_frame.setStyleSheet("""
            QFrame {
                background-color: rgba(3, 10, 25, 240);
                border: 2px dashed rgba(0, 234, 255, 0.6);
                border-radius: 18px;
            }
        """)

        unity_layout = QVBoxLayout()

        unity_text = QLabel("3D Drone Simulation View")
        unity_text.setAlignment(Qt.AlignCenter)
        unity_text.setFont(QFont("Arial", 24, QFont.Bold))
        unity_text.setStyleSheet("color: #b8f6ff; border: none; background: transparent;")

        unity_layout.addWidget(unity_text)
        unity_frame.setLayout(unity_layout)

        layout.addWidget(title)
        layout.addWidget(unity_frame)

        frame.setLayout(layout)
        return frame

    def create_right_panel(self):
        frame = QFrame()
        frame.setStyleSheet(self.panel_style())

        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)

        title = QLabel("Results")
        title.setFont(QFont("Arial", 20, QFont.Bold))
        title.setStyleSheet("color: #00eaff; border: none;")

        layout.addWidget(title)
        layout.addSpacing(15)

        self.path_card = self.create_result_card("Optimal Path Length", "--")
        self.time_card = self.create_result_card("Predicted Delivery Time", "--")
        self.cost_card = self.create_result_card("Estimated Delivery Cost", "--")
        self.status_card = self.create_result_card("Route Status", "--")

        layout.addWidget(self.path_card)
        layout.addWidget(self.time_card)
        layout.addWidget(self.cost_card)
        layout.addWidget(self.status_card)

        layout.addStretch()
        frame.setLayout(layout)
        return frame

    def create_result_card(self, title, value):
        card = QFrame()
        card.setFixedHeight(110)
        card.setStyleSheet("""
            QFrame {
                background-color: rgba(0, 234, 255, 0.08);
                border: 1px solid rgba(0, 234, 255, 0.7);
                border-radius: 14px;
            }
        """)

        layout = QVBoxLayout()

        label = QLabel(title)
        label.setFont(QFont("Arial", 13))
        label.setStyleSheet("color: #b8f6ff; border: none;")

        result = QLabel(value)
        result.setFont(QFont("Arial", 24, QFont.Bold))
        result.setStyleSheet("color: white; border: none;")

        layout.addWidget(label)
        layout.addWidget(result)

        card.setLayout(layout)
        card.result_label = result

        return card

    def run_navigation(self):
        self.path_card.result_label.setText("128 m")
        self.time_card.result_label.setText("14 min")
        self.cost_card.result_label.setText("₹220")
        self.status_card.result_label.setText("Ready")

    def export_json(self):
        data = {
            "start": self.start_box.dropdown.currentText(),
            "delivery1": self.delivery1_box.dropdown.currentText(),
            "delivery2": self.delivery2_box.dropdown.currentText(),
            "goal": self.goal_box.dropdown.currentText(),
            "optimal_path_length": self.path_card.result_label.text(),
            "predicted_delivery_time": self.time_card.result_label.text(),
            "estimated_delivery_cost": self.cost_card.result_label.text(),
            "route_status": self.status_card.result_label.text()
        }

        with open("skyroute_output.json", "w") as file:
            json.dump(data, file, indent=4)

        QMessageBox.information(self, "Export Complete", "JSON file exported successfully.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SkyRouteApp()
    window.show()
    sys.exit(app.exec_())