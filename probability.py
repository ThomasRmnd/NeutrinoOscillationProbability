import numpy as np

from constants import km_to_MeV

# Neutrino oscillation probability
# Expect x to be in km/MeV
def neutrino_oscillation_probability(x, p):
    theta12 = p["theta12"]
    theta23 = p["theta23"]
    theta13 = p["theta13"]
    delta_m21_sq = p["delta_m21_sq"]
    delta_m32_sq = p["delta_m32_sq"]
    delta_m31_sq = p["delta_m31_sq"]

    s2_2th12 = np.sin(2 * theta12)**2
    s2_2th13 = np.sin(2 * theta13)**2

    c12  = np.cos(theta12)
    s12  = np.sin(theta12)
    c13  = np.cos(theta13)

    delta21 = (delta_m21_sq * x * km_to_MeV) / (4.0)
    delta31 = (delta_m31_sq * x * km_to_MeV) / (4.0)
    delta32 = (delta_m32_sq * x * km_to_MeV) / (4.0)

    term1 = s2_2th13 * (c12**2 * np.sin(delta31)**2 + s12**2 * np.sin(delta32)**2)
    term2 = c13**4 * s2_2th12 * np.sin(delta21)**2

    return 1 - term1 - term2

def neutrino_oscillation_probability_components(x, p):
    theta12 = p["theta12"]
    theta13 = p["theta13"]
    delta_m21_sq = p["delta_m21_sq"]
    delta_m32_sq = p["delta_m32_sq"]
    delta_m31_sq = p["delta_m31_sq"]

    s2_2th12 = np.sin(2 * theta12)**2
    s2_2th13 = np.sin(2 * theta13)**2

    c12 = np.cos(theta12)
    s12 = np.sin(theta12)
    c13 = np.cos(theta13)

    delta21 = (delta_m21_sq * x * km_to_MeV) / 4.0
    delta31 = (delta_m31_sq * x * km_to_MeV) / 4.0
    delta32 = (delta_m32_sq * x * km_to_MeV) / 4.0

    term1 = s2_2th13 * (c12**2 * np.sin(delta31)**2 + s12**2 * np.sin(delta32)**2)  # fast (theta13-driven)
    term2 = c13**4 * s2_2th12 * np.sin(delta21)**2                                  # slow (theta12-driven)

    P_full = 1 - term1 - term2
    P_slow_only = 1 - term2   # fast term switched off
    P_fast_only = 1 - term1   # slow term switched off

    return P_full, P_slow_only, P_fast_only