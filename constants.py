import numpy as np

c         = 299792458.0            # m/s
h         = 6.62607015e-34         # J.s
hbar      = h / (2.0 * np.pi)      # J.s
chbar     = c * hbar               # J.m
j_to_eV   = 6.242e18               # eV/J
cbhar_eV  = chbar * j_to_eV        # eV.m
m_to_eV   = 1 / cbhar_eV           # m to eV^-1
m_to_MeV  = m_to_eV / 1.0e6        # m to MeV^-1
km_to_MeV = 1.0e3 * m_to_MeV       # km to MeV^-1