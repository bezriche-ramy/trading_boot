import numpy as np
from scipy.stats import norm

def calculate_d1(S, K, T, r, sigma):
    """
    Calculate d1 for the Black-Scholes formula.
    S: Current stock price
    K: Strike price
    T: Time to expiration (in years)
    r: Risk-free interest rate
    sigma: Implied Volatility (IV)
    """
    if T <= 0 or sigma <= 0:
        return 0.0
    return (np.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * np.sqrt(T))

def calculate_delta(S, K, T, r, sigma, option_type='Call'):
    """
    Calculate the Delta of an option using the Black-Scholes model.
    """
    if T <= 0 or sigma <= 0:
        return 1.0 if option_type.lower() == 'call' else -1.0
        
    d1 = calculate_d1(S, K, T, r, sigma)
    
    if option_type.lower() == 'call':
        return norm.cdf(d1)
    elif option_type.lower() == 'put':
        return norm.cdf(d1) - 1.0
    else:
        raise ValueError("Invalid option type. Use 'call' or 'put'.")
