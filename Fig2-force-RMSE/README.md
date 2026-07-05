# MLIP Force RMSE Plotting Tool

This directory contains the necessary scripts, force error data, and test sets required to reproduce the violin plots of force Root Mean Square Errors (RMSEs) shown in **Figure 2** of the paper.

---

##  Directory Contents

The data required to run the notebooks is structured as follows:
* **Force Error Data:** Provided as `.csv` files containing the pre-calculated force errors of the Machine Learning Interatomic Potentials (MLIPs).
* **Test Sets:** Provided as `.extxyz` files used for calculating the force RMSEs.

---

##  Scripts & Usage

| Script / Notebook | Description |
| :--- | :--- |
| **`compare-forces-RMSE-DFT-testset.ipynb`** | Run the cells sequentially to generate the violin plots shown in **Fig. 2**. The figures can be reproduced by: <br>1. Reading the pre-generated data from the `.csv` files, **or** <br>2. Re-running the MLIP models using the `.yaml` files provided in the `potentials-and-data/` directory. |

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