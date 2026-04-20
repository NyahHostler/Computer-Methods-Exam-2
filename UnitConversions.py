class UnitConverter:
    """
    Utility class for converting between common engineering units.
    Conversions follow: (value) * (factor) = converted value
    """

    # ---------- length ----------
    FT_PER_M = 3.28084
    M_PER_FT = 1 / FT_PER_M
    M_PER_IN = M_PER_FT / 12
    IN_PER_M = 1 / M_PER_IN
    MM_PER_IN = 1000 / IN_PER_M
    IN_PER_MM = 1 / MM_PER_IN

    # ---------- area ----------
    FT2_PER_M2 = FT_PER_M**2
    M2_PER_FT2 = M_PER_FT**2
    M2_PER_IN2 = M_PER_IN**2
    IN2_PER_M2 = 1 / M2_PER_IN2

    # ---------- volume ----------
    FT3_PER_M3 = FT_PER_M**3
    M3_PER_FT3 = M_PER_FT**3
    L_PER_M3 = 1000.0
    L_PER_FT3 = M3_PER_FT3 * L_PER_M3
    FT3_PER_L = 1 / L_PER_FT3

    # ---------- gravity ----------
    G_SI = 9.80665
    G_EN = 32.174
    GC_SI = 1.0
    GC_EN = 32.174

    # ---------- mass / force ----------
    KG_PER_LBF = 1 / 2.20462
    LBF_PER_KG = 1 / KG_PER_LBF
    N_PER_LBF = KG_PER_LBF * G_SI

    # ---------- pressure ----------
    PSI_PER_PA = (1 / N_PER_LBF) * M2_PER_IN2
    PA_PER_PSI = 1 / PSI_PER_PA
    KPA_PER_PSI = PA_PER_PSI / 1000
    PSI_PER_KPA = 1 / KPA_PER_PSI
    BAR_PER_KPA = 1 / 100.0
    KPA_PER_BAR = 1 / BAR_PER_KPA

    # ---------- viscosity ----------
    EN_VISC_TO_SI = PSI_PER_PA * 144
    SI_VISC_TO_EN = 1 / EN_VISC_TO_SI

    # ---------- density ----------
    LBFT3_PER_KGM3 = LBF_PER_KG / FT3_PER_M3
    KGM3_PER_LBFT3 = 1 / LBFT3_PER_KGM3

    # ---------- thermodynamics ----------
    DELTA_R_PER_K = 9 / 5
    BTU_PER_J = 1 / 1055.06
    J_PER_BTU = 1055.06

    # constants
    R_UNIV = 8.31446261815324
    MW_WATER = 18.01528

    # ---------- conversions ----------
    @classmethod
    def viscosityEnglishToSI(cls, mu, toSI=True):
        """Convert viscosity between (lb·s/ft²) and (Pa·s)."""
        factor = (1 / cls.M2_PER_FT2) * cls.KG_PER_LBF * cls.G_SI
        return mu * factor if toSI else mu / factor

    @classmethod
    def densityEnglishToSI(cls, rho, toSI=True):
        """Convert density between (lb/ft³) and (kg/m³)."""
        factor = cls.KG_PER_LBF / cls.M3_PER_FT3
        return rho * factor if toSI else rho / factor

    @classmethod
    def head_to_pressure(cls, height, rho, SI=True):
        """Convert fluid head to pressure."""
        if SI:
            return height * (rho * cls.G_SI / cls.GC_SI)
        else:
            factor = rho * cls.G_EN / cls.GC_EN * (1 / 12)**2
            return height * factor

    @classmethod
    def m_to_psi(cls, height, rho):
        """Meters of fluid → psi."""
        return cls.head_to_pressure(height, rho) * cls.PSI_PER_PA

    @classmethod
    def psi_to_m(cls, pressure, rho):
        """psi → meters of fluid."""
        pa = pressure * cls.PA_PER_PSI
        return pa / (rho * cls.G_SI)

    # ---------- temperature ----------
    @classmethod
    def C_to_F(cls, temp=0):
        return (9 / 5) * temp + 32

    @classmethod
    def F_to_C(cls, temp=0):
        return (5 / 9) * (temp - 32)

    @classmethod
    def K_to_R(cls, temp=0):
        return cls.C_to_F(temp - 273.15) + 459.67