import sys
import json
import os
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QUrl, QObject, pyqtSlot
from PyQt5.QtWebChannel import QWebChannel


class Bridge(QObject):
    @pyqtSlot(str)
    def exportJSON(self, data):
        data = json.loads(data)
        with open("skyroute_output.json", "w") as file:
            json.dump(data, file, indent=4)


class SkyRouteApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SkyRoute AI")
        self.resize(1350, 760)

        layout = QVBoxLayout()
        self.web = QWebEngineView()

        self.channel = QWebChannel()
        self.bridge = Bridge()
        self.channel.registerObject("bridge", self.bridge)
        self.web.page().setWebChannel(self.channel)

        current_folder = os.path.dirname(os.path.abspath(__file__))
        html_path = os.path.join(current_folder, "index.html")

        self.web.load(QUrl.fromLocalFile(html_path))

        layout.addWidget(self.web)
        self.setLayout(layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SkyRouteApp()
    window.show()
    sys.exit(app.exec_())