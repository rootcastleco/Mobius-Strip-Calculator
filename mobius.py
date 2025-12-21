"""
Mobius Strip Calculator (Parametric Surface)

This script computes points on a Möbius strip using the standard parametric equations:

x(u, v) = (R + (v/2) * cos(u/2)) * cos(u)
y(u, v) = (R + (v/2) * cos(u/2)) * sin(u)
z(u, v) = (v/2) * sin(u/2)

Where:
- u controls the angle around the loop (typically 0..2π)
- v controls the position across the strip width (typically -w..w)
- R is the main radius of the loop (default 1.0)
- w is the half-width of the strip (default 1.0, so v in [-w, w])

You can:
1) Compute a single point (u, v)
2) Generate a mesh of points and plot it in 3D
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, Tuple, Optional


@dataclass(frozen=True)
class MobiusParams:
    """Configuration parameters for the Möbius strip."""
    R: float = 1.0      # Main loop radius
    w: float = 1.0      # Half-width of the strip (v in [-w, w])


def mobius_point(u: float, v: float, params: MobiusParams = MobiusParams()) -> Tuple[float, float, float]:
    """
    Compute a single 3D point on the Möbius strip.

    Parameters
    ----------
    u : float
        Angle parameter (radians). Typical range: [0, 2π].
    v : float
        Width parameter. Typical range: [-w, w].
    params : MobiusParams
        Möbius strip parameters (R, w).

    Returns
    -------
    (x, y, z) : tuple[float, float, float]
        Cartesian coordinates of the point.
    """
    R = params.R

    # Precompute halves for readability
    u2 = 0.5 * u
    v2 = 0.5 * v

    # Core equations
    x = (R + v2 * math.cos(u2)) * math.cos(u)
    y = (R + v2 * math.cos(u2)) * math.sin(u)
    z = v2 * math.sin(u2)
    return x, y, z


def mobius_mesh(
    nu: int = 200,
    nv: int = 40,
    u_min: float = 0.0,
    u_max: float = 2 * math.pi,
    params: MobiusParams = MobiusParams(),
) -> Tuple[List[List[float]], List[List[float]], List[List[float]]]:
    """
    Generate a mesh (grid) of Möbius strip points.

    Returns X, Y, Z as nested lists shaped [nv][nu] suitable for plotting.
    """
    if nu < 2 or nv < 2:
        raise ValueError("nu and nv must be >= 2 to form a mesh.")

    # v range: [-w, w]
    v_min = -params.w
    v_max = params.w

    X: List[List[float]] = []
    Y: List[List[float]] = []
    Z: List[List[float]] = []

    for j in range(nv):
        # Linear interpolation for v
        t_v = j / (nv - 1)
        v = v_min + (v_max - v_min) * t_v

        row_x: List[float] = []
        row_y: List[float] = []
        row_z: List[float] = []

        for i in range(nu):
            # Linear interpolation for u
            t_u = i / (nu - 1)
            u = u_min + (u_max - u_min) * t_u

            x, y, z = mobius_point(u, v, params=params)
            row_x.append(x)
            row_y.append(y)
            row_z.append(z)

        X.append(row_x)
        Y.append(row_y)
        Z.append(row_z)

    return X, Y, Z


def plot_mobius_3d(X, Y, Z) -> None:
    """
    Plot the Möbius strip mesh in 3D using matplotlib.

    Note: matplotlib expects 2D arrays; nested lists also work.
    """
    try:
        import matplotlib.pyplot as plt
        from mpl_toolkits.mplot3d import Axes3D  # noqa: F401 (needed for 3D projection)
    except ImportError as e:
        raise RuntimeError("matplotlib is required for plotting. Install with: pip install matplotlib") from e

    fig = plt.figure()
    ax = fig.add_subplot(111, projection="3d")

    # plot_surface works with array-like 2D structures
    ax.plot_surface(X, Y, Z, linewidth=0, antialiased=True)

    ax.set_title("Möbius Strip (Parametric Surface)")
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")

    # Optional: make aspect roughly equal
    ax.set_box_aspect((1, 1, 1))

    plt.show()


def main() -> None:
    """
    Simple CLI-like demo:
    - Computes one sample point
    - Generates and plots the mesh
    """
    params = MobiusParams(R=1.0, w=1.0)

    # Example: compute a single point
    u = math.pi / 3
    v = 0.5
    x, y, z = mobius_point(u, v, params=params)
    print("Single point example:")
    print(f"u={u:.6f} rad, v={v:.6f} -> x={x:.6f}, y={y:.6f}, z={z:.6f}\n")

    # Example: generate mesh and plot
    X, Y, Z = mobius_mesh(nu=220, nv=60, params=params)
    plot_mobius_3d(X, Y, Z)


if __name__ == "__main__":
    main()
