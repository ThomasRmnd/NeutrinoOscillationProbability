import numpy as np

# PDG 2025: https://pdg.lbl.gov/2025/listings/rpp2025-list-neutrino-mixing.pdf

oscillation_parameters__pdg_2025__NMO = {
    "theta12": np.arcsin(np.sqrt(0.307)),
    "theta23": np.arcsin(np.sqrt(0.534)),
    "theta13": np.arcsin(np.sqrt(2.16e-2)),
    "delta_m21_sq": 7.50e-5,
    "delta_m32_sq": 2.451e-3,
    "delta_m31_sq": 2.451e-3 + 7.50e-5,
}

oscillation_parameters__pdg_2025__IMO = {
    "theta12": np.arcsin(np.sqrt(0.307)),
    "theta23": np.arcsin(np.sqrt(0.537)),
    "theta13": np.arcsin(np.sqrt(2.16e-2)),
    "delta_m21_sq": 7.50e-5,
    "delta_m32_sq": -2.527e-3,
    "delta_m31_sq": -2.527e-3 + 7.50e-5,
}