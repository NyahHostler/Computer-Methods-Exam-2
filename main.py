# main.py
# Exam 2, Problem 1 - Pipe Network Analysis
# Run this file to analyze the 10-node pipe network.
#
# This file imports classes from these homework 6 files:
#   Fluid.py, Pipe.py, Node.py, Loop2.py, PipeNetwork.py
# Chose to rewrite the code rather than follow inputs 
# AI assisted with logic and coding

# Pipe network analysis — Exam 2 Problem 1

# -------- imports --------
from UnitConversions import UnitConverter as UC
from Fluid import Fluid
from Pipe import Pipe
from Node import Node
from Loop2 import Loop
from PipeNetwork import PipeNetwork


# -------- utility functions --------
def assign_node_pressures(network, ref_node, ref_pressure_psi, fluid):
    """
    Determine pressures at all nodes using a reference node.
    """

    # reset pressures
    for node in network.nodes:
        node.P = 0.0

    # walk through loops and accumulate head changes
    for loop in network.loops:
        node_name = loop.pipes[0].startNode
        pressure = network.getNode(node_name).P

        for pipe in loop.pipes:
            pressure -= pipe.getFlowHeadLoss(node_name)

            # determine next node
            if node_name == pipe.endNode:
                node_name = pipe.startNode
            else:
                node_name = pipe.endNode

            network.getNode(node_name).P = pressure

    # shift all pressures so reference matches given value
    ref_pressure_m = UC.psi_to_m(ref_pressure_psi, fluid.rho)
    correction = ref_pressure_m - network.getNode(ref_node).P

    for node in network.nodes:
        node.P += correction


def display_results(network, fluid):
    """
    Outputs flow rates, checks, and pressures.
    """

    # pipe flow rates + Reynolds numbers
    for pipe in network.pipes:
        flow_cfs = pipe.Q * UC.L_to_ft3
        print(f"Flow in {pipe.Name()} = {flow_cfs:.2f} cfs, Re = {abs(pipe.reynolds):.1f}")

    # node continuity check
    print("\nNode flow balance:")
    for node in network.nodes:
        net = node.getNetFlowRate(network.pipes) * UC.L_to_ft3
        print(f"  Node {node.name}: {net:.2f} cfs")

    # loop head loss check
    print("\nLoop head losses:")
    conv = UC.m_to_psi(1.0, fluid.rho)
    for loop in network.loops:
        loss = loop.getLoopHeadLoss() * conv
        print(f"  Loop {loop.name}: {loss:.2f} psi")

    # individual pipe losses (inches of water)
    print()
    for pipe in network.pipes:
        original_Q = pipe.Q
        pipe.Q = abs(pipe.Q)

        f = pipe.FrictionFactor()
        velocity = pipe.V()
        hl = f * (pipe.length / pipe.d) * velocity**2 / (2 * UC.g_SI)
        hl_in = hl * UC.m_to_in

        pipe.Q = original_Q

        length_ft = pipe.length / UC.ft_to_m
        diameter_in = pipe.d * UC.m_to_in

        print(f"Pipe {pipe.Name()} (L={length_ft:.2f} ft, d={diameter_in:.2f} in) -> {hl_in:.2f} in H2O")

    # node pressures
    print()
    for node in network.nodes:
        psi = UC.m_to_psi(node.P, fluid.rho)
        print(f"Pressure at {node.name}: {psi:.2f} psi")


# -------- main analysis --------
def main():

    # --- fluid properties (convert to SI) ---
    viscosity = UC.viscosityEnglishToSI(20.50e-6)
    density = UC.densityEnglishToSI(62.3)
    water = Fluid(mu=viscosity, rho=density)

    # --- roughness values ---
    rough_cast = 0.00085 * UC.ft_to_m
    rough_conc = 0.003 * UC.ft_to_m

    # --- build network ---
    net = PipeNetwork()

    # top row
    net.pipes.append(Pipe('a', 'b', 1000*UC.ft_to_m, 18*UC.in_to_m*1000, rough_conc, water))
    net.pipes.append(Pipe('b', 'c',  500*UC.ft_to_m, 18*UC.in_to_m*1000, rough_conc, water))
    net.pipes.append(Pipe('c', 'd',  500*UC.ft_to_m, 18*UC.in_to_m*1000, rough_conc, water))

    # vertical pipes
    net.pipes.append(Pipe('b', 'e', 800*UC.ft_to_m, 16*UC.in_to_m*1000, rough_cast, water))
    net.pipes.append(Pipe('c', 'f', 800*UC.ft_to_m, 16*UC.in_to_m*1000, rough_cast, water))
    net.pipes.append(Pipe('d', 'g', 800*UC.ft_to_m, 16*UC.in_to_m*1000, rough_cast, water))

    # middle connections
    net.pipes.append(Pipe('e', 'f', 500*UC.ft_to_m, 12*UC.in_to_m*1000, rough_cast, water))
    net.pipes.append(Pipe('f', 'g', 500*UC.ft_to_m, 12*UC.in_to_m*1000, rough_cast, water))

    # left + bottom
    net.pipes.append(Pipe('a', 'h', 1600*UC.ft_to_m, 24*UC.in_to_m*1000, rough_conc, water))
    net.pipes.append(Pipe('h', 'i', 1000*UC.ft_to_m, 24*UC.in_to_m*1000, rough_conc, water))
    net.pipes.append(Pipe('i', 'j', 1000*UC.ft_to_m, 24*UC.in_to_m*1000, rough_conc, water))

    # vertical bottom connections
    net.pipes.append(Pipe('e', 'i', 800*UC.ft_to_m, 18*UC.in_to_m*1000, rough_conc, water))
    net.pipes.append(Pipe('g', 'j', 800*UC.ft_to_m, 18*UC.in_to_m*1000, rough_conc, water))

    # --- nodes and external flows ---
    net.buildNodes()
    net.getNode('h').extFlow = 10 * UC.ft3_to_L
    net.getNode('e').extFlow = -3 * UC.ft3_to_L
    net.getNode('f').extFlow = -5 * UC.ft3_to_L
    net.getNode('d').extFlow = -2 * UC.ft3_to_L

    # --- loops ---
    net.loops.append(Loop('A', [net.getPipe('a-b'), net.getPipe('b-e'),
                               net.getPipe('e-i'), net.getPipe('h-i'),
                               net.getPipe('a-h')]))

    net.loops.append(Loop('B', [net.getPipe('b-c'), net.getPipe('c-f'),
                               net.getPipe('e-f'), net.getPipe('b-e')]))

    net.loops.append(Loop('C', [net.getPipe('c-d'), net.getPipe('d-g'),
                               net.getPipe('f-g'), net.getPipe('c-f')]))

    net.loops.append(Loop('D', [net.getPipe('e-i'), net.getPipe('i-j'),
                               net.getPipe('g-j'), net.getPipe('f-g'),
                               net.getPipe('e-f')]))

    # --- solve flows ---
    net.findFlowRates()

    # --- compute pressures ---
    assign_node_pressures(net, 'h', 80.0, water)

    # --- output ---
    print("="*60)
    print("Pipe Network Results")
    print("="*60)
    display_results(net, water)
    print("="*60)


# -------- run --------
if __name__ == "__main__":
    main()