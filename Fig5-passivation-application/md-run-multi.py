import torch
from graph_pes.interfaces import mace_mp
from graph_pes.models import load_model
from ase.io import read, write
from ase import units
from ase.md.langevin import Langevin
from ase.md import MDLogger  # Import MDLogger
from ase.md.npt import NPT
from ase.md.velocitydistribution import MaxwellBoltzmannDistribution
from graph_pes.utils.calculator import GraphPESCalculator

# Set CUDA device

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Assign calculator
calc = GraphPESCalculator(load_model("...."), device='cuda')




atoms = read("/AEAPTMS-4-molecs-FAPI-001-5-4-1-random-1.xyz")
dt = 1 * units.fs
MaxwellBoltzmannDistribution(atoms, temperature_K=450)


atoms.calc = calc

# MD simulation setup
dynamics = Langevin(
    atoms,
    timestep=1 * units.fs,
    temperature_K=450,
    friction=1 / 15 / units.fs,
)
# Attach a trajectory file
dynamics.attach(
    lambda: atoms.write("traj-multi-ads-AEAPTMS-4-molecs-FAPI-001-5-4-1-random-3-450K-500ps-MH-1.xyz", append=True),
    interval=50,
)

# Attach logger 
logfile = "md-log-multi-ads-AEAPTMS-4-molecs-FAPI-001-5-4-1-random-3-450K-500ps-MH-1.log"
dynamics.attach(MDLogger(dynamics, atoms, logfile, header=True, stress=False, peratom=True), interval=50)

# Run dynamics
dynamics.run(500_000)
