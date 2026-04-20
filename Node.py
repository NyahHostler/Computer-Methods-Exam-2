#Node.py
class Junction:
    """Represents a connection point within a pipe network."""

    def __init__(self, label='A', external_flow=0.0):
        """
        Initialize a node.

        Parameters:
            label (str): Node identifier
            external_flow (float): Flow entering (+) or leaving (-) the node in L/s
        """
        self.label = label
        self.external_flow = external_flow

    def net_flow(self, pipe_list):
        """
        Compute total flow into this node.

        Parameters:
            pipe_list (list): Collection of pipe objects

        Returns:
            float: Net inflow (L/s)
        """
        total = self.external_flow

        for pipe in pipe_list:
            if pipe.startNode == self.label:
                total -= pipe.Q
            elif pipe.endNode == self.label:
                total += pipe.Q

        return total