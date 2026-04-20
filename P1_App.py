import sys
from PyQt5.QtWidgets import QApplication, QWidget
from P1_GUI import Ui_MainForm
from Circuit_Classes import circuitController


class MainWindow(QWidget, Ui_MainForm):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # group input fields
        self.inputs = (
            self.le_Inductance, self.le_Resistance,
            self.le_Capacitence, self.le_Amplitude,
            self.le_Freq, self.le_Phase,
            self.le_simTime, self.le_simPts
        )

        # group display components
        self.displays = (
            self.layout_VertMain,
            self.layout_VertInput,
            self
        )

        # initialize controller
        self.ctrl = circuitController((self.inputs, self.displays))

        # connect button
        self.pb_Calculate.clicked.connect(self.run_calculation)

        self.show()

    def run_calculation(self):
        self.ctrl.calculate()


def launch_app():
    app = QApplication(sys.argv)
    window = MainWindow()
    sys.exit(app.exec_())


if __name__ == "__main__":
    launch_app()
