# Passivated system generation, MD structures, and Fig. 5 analysis tool

This directory contains the necessary scripts, structural data, and configuration files required to create molecule–surface systems, run Molecular Dynamics (MD) simulations, and reproduce the analyses shown in **Figure 5** of the paper.

---

##  Directory Contents

The data required to run the notebooks is structured as follows:
* **`MD-structures/`:** Contains the structural data and snapshots needed to run the analysis codes.


---

##  Scripts & Usage

| Script / Notebook | Description |
| :--- | :--- |
| **`calculate-energy-and-relax.ipynb`** | Relaxes the final snapshots from the MD trajectory using the `FM-->hy-PV-26-->AEAPTMS` MACE-MH-1-based model. *(The final relaxed structures are pre-provided in the `MD-structures/` directory).* |
| **`create-system-vary-molecules-random.ipynb`** | Generates a molecule–surface system using random molecular placement for up to 25 molecules. |
| **`create-system-vary-molecules.ipynb`** | Generates a molecule–surface system with more than 25 molecules, using an optimized placement algorithm to prevent unphysical atomic overlap. |
| **`energies-coverage.ipynb`** | Processes data and generates the analysis figures displayed in **Fig. 5**. |
| **`tilt-angle-relaxed-structs.ipynb`** | Computes statistical analysis for perovskite octahedral tilting and identifies 'valid' (corner-sharing, non-defective) octahedra. |

---

##  Requirements

Ensure you have the following dependencies installed:

* **Python** `3.10.x`
* **graph-pes** (`v0.2.0`)
* **ase** (Atomic Simulation Environment)
* **scipy**

---

##  Author

* **Laura-Bianca Pasca**
* **Date:** May 20, 2026
