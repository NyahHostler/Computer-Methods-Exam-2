from X2Q2_SP24 import doPlot, simulate
from PyQt5 import QtWidgets as qt_w
from PyQt5 import QtGui as qt_g
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg, NavigationToolbar2QT
from matplotlib.figure import Figure


class CircuitModel:
    """Placeholder model for circuit data/logic."""
    def __init__(self):
        self.data = None


class CircuitView:
    """Handles GUI display elements (image + plot)."""

    def __init__(self, widgets=None):
        if widgets:
            self._assign_layouts(widgets)
            self._init_image()
            self._init_plot_area()

    def _assign_layouts(self, widgets):
        self.main_layout, self.input_layout, self.parent = widgets

    def _init_image(self):
        image = qt_g.QPixmap("Circuit1.png")

        self.img_label = qt_w.QLabel()
        self.img_label.setPixmap(image)

        self.input_layout.addWidget(self.img_label)

    def _init_plot_area(self):
        self.fig = Figure(figsize=(8, 8), tight_layout=True)
        self.canvas = FigureCanvasQTAgg(self.fig)
        self.axes = self.fig.add_subplot()

        self.navbar = NavigationToolbar2QT(self.canvas, self.parent)

        self.main_layout.addWidget(self.navbar)
        self.main_layout.addWidget(self.canvas)

    def update_plot(self, plot_args):
        self.fig.clear()
        self.axes = self.fig.add_subplot()

        doPlot(plot_args, ax=self.axes)

        self.canvas.draw()


class CircuitController:
    """Connects user input, simulation, and display."""

    def __init__(self, setup):
        inputs, displays = setup

        (self.input_L, self.input_R,
         self.input_C, self.input_A,
         self.input_freq, self.input_phase,
         self.input_time, self.input_points) = inputs

        self.model = CircuitModel()
        self.view = CircuitView(widgets=displays)

    def run_simulation(self):
        # gather user inputs
        L = float(self.input_L.text())
        R = float(self.input_R.text())
        C = float(self.input_C.text())
        A = float(self.input_A.text())
        freq = float(self.input_freq.text())
        phase = float(self.input_phase.text())
        duration = float(self.input_time.text())
        num_pts = int(float(self.input_points.text()))

        # run simulation
        result = simulate(L=L, R=R, C=C, A=A,
                          f=freq, p=phase,
                          t=duration, pts=num_pts)

        # update plot
        self.view.update_plot((R, result.t, result))