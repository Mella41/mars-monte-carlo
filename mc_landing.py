import numpy as np

R, g0, rho0, H = 3389.5e3, 3.71, 0.020, 11.1e3   # Mars radius, gravity, density, scale height

def f(s, beta, k_rho):
    v, gam, h, x = s
    r = R + h
    g = g0 * (R / r) ** 2
    D = k_rho * rho0 * np.exp(-h / H) * v**2 / (2 * beta)   # drag deceleration
    return np.array([-D - g*np.sin(gam), -(g/v - v/r)*np.cos(gam), v*np.sin(gam), v*np.cos(gam)*R/r])

def land(gam0, v0, beta, k_rho, wx, wy, dt=1.0):
    s = np.array([v0, np.radians(gam0), 125e3, 0.0])
    while s[0] > 450 and s[2] > 0:                       # fly until parachute deploy
        k1 = f(s, beta, k_rho); k2 = f(s + dt/2*k1, beta, k_rho)
        k3 = f(s + dt/2*k2, beta, k_rho); k4 = f(s + dt*k3, beta, k_rho)
        s = s + dt/6*(k1 + 2*k2 + 2*k3 + k4)             # one RK4 step
    t_chute = max(s[2], 0) / 100                         # parachute descent time
    return s[3] + wx*t_chute, wy*t_chute

rng = np.random.default_rng(1)
N = 2000
# 6 of the 8 inputs: lift to drag only matters for guided entry, and heading error barely moves the landing
z = rng.standard_normal((N, 6))                          # one row of random draws per landing
pts = np.array([land(-15.5 + 0.2*a, 5800 + 5*b, 90*(1 + 0.03*c), 1 + 0.12*d, 10*e, 10*w)
                for a, b, c, d, e, w in z]) / 1e3        # landing points in km

mean = pts.mean(axis=0)
lam, vec = np.linalg.eigh(np.cov(pts.T))                 # ellipse axes from the covariance
print("mean landing point (km):", mean.round(2))
print("3 sigma semi axes (km):", (3*np.sqrt(lam)).round(2))
print("standard error of mean downrange (km):", (pts[:, 0].std(ddof=1)/np.sqrt(N)).round(3))
