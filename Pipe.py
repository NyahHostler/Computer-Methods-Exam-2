#region imports
import math
import numpy as np
from scipy.optimize import fsolve
from Fluid import Fluid


class PipeSegment:
    """Represents a pipe connecting two nodes in a network."""

    def __init__(self, node_a='A', node_b='B', length=100.0, diameter_mm=200.0,
                 roughness=0.00025, fluid=None):

        # ensure consistent node ordering
        self.startNode = min(node_a, node_b)
        self.endNode = max(node_a, node_b)

        self.length = length
        self.roughness = roughness
        self.fluid = fluid if fluid is not None else Fluid()

        # convert and precompute geometry
        self.diameter = diameter_mm / 1000.0
        self.area = (math.pi / 4.0) * self.diameter**2
        self.rel_rough = self.roughness / self.diameter

        # initial conditions
        self.Q = 10.0  # L/s initial guess
        self.velocity = self._calc_velocity()
        self.Re = self._calc_reynolds()

    # ---------- core calculations ----------
    def _calc_velocity(self):
        """Average velocity (m/s) based on current flow rate."""
        self.velocity = (self.Q / 1000.0) / self.area
        return self.velocity

    def _calc_reynolds(self):
        """Compute Reynolds number."""
        v = self._calc_velocity()
        self.Re = (self.fluid.rho * v * self.diameter) / self.fluid.mu
        return self.Re

    def friction_factor(self):
        """Darcy friction factor using laminar/turbulent handling."""
        Re = self._calc_reynolds()
        rr = self.rel_rough

        def colebrook():
            func = lambda f: 1.0 / np.sqrt(f) + 2.0 * np.log10(
                rr / 3.7 + 2.51 / (Re * np.sqrt(f))
            )
            return float(fsolve(func, 0.02)[0])

        def laminar():
            return 64.0 / Re if Re > 0 else 0.0

        if Re <= 2000:
            return laminar()
        elif Re >= 4000:
            return colebrook()
        else:
            f_l = laminar()
            f_t = colebrook()
            weight = (Re - 2000.0) / 2000.0
            return (1 - weight) * f_l + weight * f_t

    def head_loss(self):
        """Darcy–Weisbach head loss (m)."""
        g = 9.81
        f = self.friction_factor()
        v = self._calc_velocity()
        return f * (self.length / self.diameter) * (v**2) / (2 * g)

    def signed_head_loss(self, start_node):
        """Head loss accounting for traversal and flow direction."""
        direction = 1 if start_node == self.startNode else -1
        flow_dir = 1 if self.Q >= 0 else -1
        return direction * flow_dir * self.head_loss()

    # ---------- utility methods ----------
    def name(self):
        return f"{self.startNode}-{self.endNode}"

    def connects(self, node):
        return node in (self.startNode, self.endNode)

    def print_flow(self):
        print(f"Flow in {self.name()} = {self.Q:.2f} L/s")

    def flow_into(self, node):
        """Return signed flow into a given node."""
        if node == self.startNode:
            return -self.Q
        return self.Q