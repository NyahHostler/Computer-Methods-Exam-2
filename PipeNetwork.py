#PipeNetwork.py
#region imports
from scipy.optimize import fsolve
from Fluid import Fluid
from Node import Node


class PipeNetwork:
    """Container for pipes, nodes, and loops used in network analysis."""

    def __init__(self, Pipes=None, Loops=None, Nodes=None, fluid=None):
        self.pipes = Pipes if Pipes is not None else []
        self.loops = Loops if Loops is not None else []
        self.nodes = Nodes if Nodes is not None else []
        self.Fluid = fluid if fluid is not None else Fluid()

    # ---------- solver ----------
    def findFlowRates(self):
        """
        Solve for unknown pipe flow rates using:
        - node continuity
        - loop energy balance
        """
        initial_guess = [10.0] * len(self.pipes)
        remove_idx = len(self.nodes) - 1  # drop one node equation

        def residuals(q_values):
            # assign flow rates to pipes
            for pipe, q in zip(self.pipes, q_values):
                pipe.Q = q

            # node continuity equations
            node_vals = self.getNodeFlowRates()
            node_vals.pop(remove_idx)  # remove one equation

            # loop energy equations
            loop_vals = self.getLoopHeadLosses()

            return node_vals + loop_vals

        solution = fsolve(residuals, initial_guess)

        # update pipe flows with solution
        for pipe, q in zip(self.pipes, solution):
            pipe.Q = q

        return solution

    # ---------- helper calculations ----------
    def getNodeFlowRates(self):
        return [node.getNetFlowRate(self.pipes) for node in self.nodes]

    def getLoopHeadLosses(self):
        return [loop.getLoopHeadLoss() for loop in self.loops]

    # ---------- lookup utilities ----------
    def getPipe(self, name):
        for pipe in self.pipes:
            if pipe.Name() == name:
                return pipe

    def getNode(self, name):
        for node in self.nodes:
            if node.name == name:
                return node

    def getNodePipes(self, node_name):
        connected = []
        for pipe in self.pipes:
            if pipe.oContainsNode(node_name):
                connected.append(pipe)
        return connected

    def nodeBuilt(self, name):
        return any(n.name == name for n in self.nodes)

    # ---------- construction ----------
    def buildNodes(self):
        """Auto-generate nodes from pipe endpoints."""
        for pipe in self.pipes:
            if not self.nodeBuilt(pipe.startNode):
                self.nodes.append(Node(pipe.startNode))
            if not self.nodeBuilt(pipe.endNode):
                self.nodes.append(Node(pipe.endNode))

    # ---------- reporting ----------
    def printPipeFlowRates(self):
        for pipe in self.pipes:
            pipe.printPipeFlowRate()

    def printNetNodeFlows(self):
        for node in self.nodes:
            flow = node.getNetFlowRate(self.pipes)
            print(f"net flow into node {node.name} is {flow:.2f}")

    def printLoopHeadLoss(self):
        for loop in self.loops:
            loss = loop.getLoopHeadLoss()
            print(f"head loss for loop {loop.name} is {loss:.2f}")