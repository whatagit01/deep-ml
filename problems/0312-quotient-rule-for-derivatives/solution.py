

import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    g = np.polyval(g_coeffs, x)
    h = np.polyval(h_coeffs, x)
    g_prime = np.polyval(np.polyder(g_coeffs), x)
    h_prime = np.polyval(np.polyder(h_coeffs), x)

    return (g_prime * h - g * h_prime) / h**2