class PipeLoop:
    """Represents a closed loop made up of connected pipes."""

    def __init__(self, label='A', pipe_list=None):
        """
        Create a loop of pipes.

        Parameters:
            label (str): Identifier for the loop
            pipe_list (list): Ordered collection of pipe objects
        """
        self.label = label
        self.pipes = pipe_list if pipe_list is not None else []

    def calculate_head_loss(self):
        """
        Computes the total head loss around the loop.

        Returns:
            float: Net head loss (meters of fluid)
        """
        total_loss = 0.0

        if not self.pipes:
            return total_loss

        current_node = self.pipes[0].startNode

        for pipe in self.pipes:
            loss = pipe.getFlowHeadLoss(current_node)
            total_loss += loss

            # move to the next node depending on direction of travel
            if current_node == pipe.endNode:
                current_node = pipe.startNode
            else:
                current_node = pipe.endNode

        return total_loss