# Compression-After-Penetration Behavior of Hierarchical AAC-Core Sandwich Panels

[![DOI](https://img.shields.io/badge/DOI-10.1177%2F07316844261516999-0d7a70.svg)](https://doi.org/10.1177/07316844261516999)
[![Journal](https://img.shields.io/badge/Journal-JRPC%20(SAGE)-14181d.svg)](https://journals.sagepub.com/doi/10.1177/07316844261516999)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Companion research summary and citation repository for the peer-reviewed article published in the *Journal of Reinforced Plastics and Composites* (SAGE, December 23, 2026):

> **E. Pedram, A. Taban, A. Rezanejad, H. Ahmadi, G. Liaghat, and L. Maia (2026).**  
> *Compression-after-penetration behavior of hierarchical AAC-core sandwich panels.*  
> **Journal of Reinforced Plastics and Composites** (SAGE Publications).  
> DOI: [`10.1177/07316844261516999`](https://doi.org/10.1177/07316844261516999) · [Publisher page](https://journals.sagepub.com/doi/10.1177/07316844261516999)

---

## Abstract Summary

Autoclaved aerated concrete (AAC) is a lightweight, fire-resistant, and low-carbon core material, yet its low strength and brittleness leave conventional AAC-core sandwich panels vulnerable to impact damage. Subdividing the core with GFRP interlayers confines this damage. This study investigates the **compression-after-penetration (CAP)** response of **single-, double-, and triple-core GFRP/AAC sandwich panels** following half-depth indentation, full penetration, and high-velocity impact.

## Key Reported Findings

- **Semi-analytical damage-reduction model** formulated from normalized penetration depth and delaminated area fraction reproduces a replicate-level hold-out set with **`R² = 0.989`** and **`RMSE = 0.021`**.
- **Five literature-based parametric correction factors** extend the model beyond the tested configuration: *nose shape*, *strain rate*, *core density*, *projectile diameter*, and *panel size*.
- **Interlayer crack arrest:** Triple-core panels reduce the delamination knockdown coefficient by **`30%`** relative to single-core panels.
- **Configuration trade-off:** The **triple-core** configuration delivers the highest damage tolerance, while the **double-core** configuration provides the highest ballistic resistance.
- **Simplified assessment (no C-scan required):** A simplified variant estimates delaminated area directly from penetration depth using boundary-condition-specific coefficients for preliminary inspection.

---

## Repository Contents

| File | Description |
| --- | --- |
| `README.md` | Publication metadata, abstract summary, and key findings |
| `cap_damage_model.py` | Python implementation of the semi-analytical CAP damage-reduction model (preprint Eq. 1–3) |
| `data/published_parameters.json` | Verified metadata from SAGE/Crossref plus preprint reference calibration parameters (Tables 1–4) |
| `CITATION.cff` | GitHub citation metadata (enables the *Cite this repository* button) |
| `paper.bib` | BibTeX citation entry |
| `LICENSE` | MIT License for repository metadata and documentation |

## Quick Usage

Run the reference model script with Python 3 (standard library only):

```bash
python cap_damage_model.py
```

> **Note on preprint vs. published version of record:** Numerical calibration constants (`alpha`, `beta`) and Table 4 C-scan areas inside `data/published_parameters.json` are sourced from the open SSRN preprint (`ssrn.com/abstract=5547176`) for reproducibility reference; all citations, author order (`Pedram, Taban, Rezanejad, Ahmadi, Liaghat, Maia`), and headline metrics (`R² = 0.989`, `RMSE = 0.021`, `30%` knockdown reduction) follow the **published SAGE Version of Record** (`10.1177/07316844261516999`).

## Citation

See [`paper.bib`](paper.bib) or click **Cite this repository** on GitHub:

```bibtex
@article{pedram2026cap,
  title   = {Compression-after-penetration behavior of hierarchical AAC-core sandwich panels},
  author  = {Pedram, Ehsan and Taban, Amir and Rezanejad, Ali and Ahmadi, Hamed and Liaghat, Gholamhossein and Maia, Lino},
  journal = {Journal of Reinforced Plastics and Composites},
  year    = {2026},
  month   = dec,
  doi     = {10.1177/07316844261516999},
  url     = {https://journals.sagepub.com/doi/10.1177/07316844261516999}
}
```

## Related Publications & Portfolio

- **Portfolio:** [alirezanejad-mech.github.io/alirezanejad-mech](https://alirezanejad-mech.github.io/alirezanejad-mech/)
- **Companion Paper (Engineering Structures, 2025):** [DOI: `10.1016/j.engstruct.2025.120121`](https://doi.org/10.1016/j.engstruct.2025.120121)
- **Other Work:** [PIN-ML-Surrogate](https://github.com/alirezanejad-mech/PIN-ML-Surrogate) · [3d-printed-architected-pins-fea](https://github.com/alirezanejad-mech/3d-printed-architected-pins-fea)
