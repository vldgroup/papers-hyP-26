# MLIP Energy Adsorption & Waterfall Plot Tool

This directory contains the necessary scripts, DFT-relaxed structures, and configuration files required to reproduce the energy adsorption curves and waterfall plots shown in **Figure 3** of the paper.

---

##  Directory Contents

The data required to run the notebooks is structured as follows:
* **DFT-Relaxed Structures:** POSCAR files for the adsorption structures (DFT-relaxed) used to compare MLIP- and DFT-calculated energies.
* **csv data:** The adorption energies calculated using the protocols starting from different foundation models, in .csv format. When read into the scripts provided below, they can be used to reproduce Fig3 in the paper.

---

##  Scripts & Usage

| Script / Notebook | Description |
| :--- | :--- |
| **`calculate-energy-plots-tables.ipynb`** | Run the cells sequentially to perform the energy adsorption analysis for the different MLIP protocols and generate the error tables provided in the Supplementary Information (SI). |
| **`waterfall-chart`** | Used for plotting the waterfall charts. Note: The error values plotted by this script must be obtained from the error table workflow provided in `calculate-energy-plots-tables.ipynb`. |

---

##  Requirements

Ensure you have the following dependencies installed:

* **Python** `3.10.x`
* **graph-pes** (`v0.2.0`)
* **ase** (Atomic Simulation Environment)

---

##  Author

* **Laura-Bianca Pasca**
* **Date:** May 20, 2026
