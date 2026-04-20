
class Fluid:
    """Represents a fluid with basic physical properties."""

    def __init__(self, viscosity=8.9e-4, density=1000.0):
        """
        Initializes a fluid object.

        Parameters:
            viscosity (float): Dynamic viscosity in Pa·s
            density (float): Density in kg/m^3
        """
        self.viscosity = viscosity
        self.density = density