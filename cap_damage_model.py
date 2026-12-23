"""
Analytical damage-reduction model for hierarchical AAC-core GFRP sandwich panels
under compression-after-penetration (CAP) loading.

Reference (Version of Record):
  E. Pedram, A. Taban, A. Rezanejad, H. Ahmadi, G. Liaghat, and L. Maia (2026).
  "Compression-after-penetration behavior of hierarchical AAC-core sandwich panels."
  Journal of Reinforced Plastics and Composites (SAGE).
  DOI: https://doi.org/10.1177/07316844261516999

Note: Equations (1)-(3) and calibration coefficients below are transcribed from
the SSRN preprint (https://ssrn.com/abstract=5547176) for reproducibility; always
consult the published SAGE version of record for final fitted parameters.
"""
from __future__ import annotations

import json
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent / "data" / "published_parameters.json"


def eta_depth(d_over_t: float, c: float, m: float, d_crit: float = 0.5, m_high: float | None = None) -> float:
    """Eq. (1): Thresholded power-law depth damage-reduction factor."""
    if not (0.0 <= d_over_t <= 1.0):
        raise ValueError(f"Normalized penetration depth d/t must be in [0, 1], got {d_over_t}")
    exp = m if (d_over_t <= d_crit or m_high is None) else m_high
    return 1.0 - c * (d_over_t ** exp)


def eta_delam(
    a_del_over_a: float,
    n_layers: int,
    alpha: float = 10.775,
    beta: float = -0.131,
) -> float:
    """Eq. (2)/(3): Multi-core delamination damage-reduction factor."""
    if n_layers < 1:
        raise ValueError(f"n_layers must be >= 1, got {n_layers}")
    if a_del_over_a < 0.0:
        raise ValueError(f"a_del_over_a must be >= 0, got {a_del_over_a}")
    return 1.0 - alpha * a_del_over_a * (1.0 + beta * n_layers)


def main() -> None:
    meta = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    pre = meta["preprint_reference_tables_ssrn_5547176"]
    area_mm2 = pre["panel_face_area_mm2"]
    fit = pre["preprint_delamination_fit_eq2_eq3"]
    alpha, beta = fit["alpha_hat"], fit["beta_hat"]

    print("=== Hierarchical AAC-Core CAP Delamination Model (Preprint Eq. 2/3) ===")
    print(f"Calibration: alpha={alpha}, beta={beta} (panel area A = {area_mm2} mm^2)\n")

    # Reproduce the worked example from preprint p. 20 (A_del/A = 0.006)
    x_ex = 0.006
    print(f"Worked example at A_del/A = {x_ex}:")
    for n in (1, 2, 3):
        eta = eta_delam(x_ex, n, alpha=alpha, beta=beta)
        print(f"  N_layers = {n}: y = 1 - eta = {1.0 - eta:.3f} | eta = {eta:.3f}")

    # Evaluate using Table 4 rear-face C-scan delamination areas
    print("\nPredicted eta_delam from Table 4 C-scan rear-face delamination areas:")
    layer_map = {"single": 1, "double": 2, "triple": 3}
    for mode, areas in pre["rear_face_delamination_area_mm2_with_fixture"].items():
        print(f"  Scenario: {mode}")
        for name, a_del in areas.items():
            frac = a_del / area_mm2
            eta = eta_delam(frac, layer_map[name], alpha=alpha, beta=beta)
            print(f"    {name:6s} (N={layer_map[name]}, A_del={a_del:2d} mm^2, A_del/A={frac:.5f}) -> eta = {eta:.4f}")


if __name__ == "__main__":
    main()
