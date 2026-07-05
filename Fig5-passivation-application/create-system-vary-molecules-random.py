from ase import Atoms, io
from ase.io import read, write
import numpy as np
from scipy.spatial.transform import Rotation as R


molecule_file = "/AEAPTMS.xyz"

n_molecules = 3   # number of AEAPTMS molecs
min_separation = 6.5    # Å, minimum COM distance between molecules
#min_separation = 6.2
vertical_offset = 4.0    # Å, Pb–N approach height
rotation_angle = 210     # degrees rotation of incoming molecule

pbc_margin = 2.0


surface_initial = read("/FAPI-cubic-slab-001/POSCAR", format='vasp')
surface = surface_initial.repeat([5, 4, 1])

# Compute surface XY bounds
xy = surface.positions[:, :2]
x_min, y_min = xy.min(axis=0)
x_max, y_max = xy.max(axis=0)
Lx = x_max - x_min
Ly = y_max - y_min

def random_xy(xmin, xmax, ymin, ymax, margin=4.0):
    x = np.random.uniform(xmin + margin, xmax - margin)
    y = np.random.uniform(ymin + margin, ymax - margin)
    return np.array([x, y])



# Rotate surface by 180° around x to expose undercoordinated Pb
rot_surf = R.from_euler('x', 180, degrees=True).as_matrix()
pos = surface.get_positions()
center = surface.get_center_of_mass()
surface.set_positions((pos - center) @ rot_surf.T + center)

# Identify surface Pb atoms
Pb_indices_all = [a.index for a in surface if a.symbol == "Pb"]
Pb_z = surface.positions[:, 2][Pb_indices_all]
z_max = np.max(Pb_z)
surf_tol = 0.5

Pb_surface_indices = [
    i for i in Pb_indices_all
    if surface.positions[i][2] > z_max - surf_tol
]

Pb_sorted = sorted(
    Pb_surface_indices,
    key=lambda i: (surface.positions[i][0], surface.positions[i][1])
)


def pbc_distance(cell, p1, p2):
    """Minimum image distance between COMs using the cell."""
    delta = p1 - p2
    # Convert to fractional coords
    frac = np.linalg.solve(cell.T, delta)
    # Wrap into [-0.5, 0.5)
    frac -= np.round(frac)
    # Convert back to Cartesian
    return np.linalg.norm(cell.T @ frac)

def is_far_enough(mol_pos, others, min_dist, cell):
    for other in others:
        if pbc_distance(cell, mol_pos, other) < min_dist:
            return False
    return True

combined = surface.copy()
placed_molecules = []

print(f"Placing {n_molecules} AEAPTMS molecules...")

for m in range(n_molecules):

    molecule = read(molecule_file)

    # Rotate entire molecule
    Rmol = R.from_euler('x', rotation_angle, degrees=True).as_matrix()
    Rmol = R.from_euler('x', 135, degrees=True).as_matrix()
    Rmol = R.from_euler('x', 120, degrees=True).as_matrix()
    mpos = molecule.get_positions()
    mcenter = molecule.get_center_of_mass()
    molecule.set_positions((mpos - mcenter) @ Rmol.T + mcenter)

    # Identify N atom for binding
    N_indices = [i for i, a in enumerate(molecule) if a.symbol == "O"]
    if len(N_indices) == 0:
        raise RuntimeError("AEAPTMS has no nitrogen atoms — check the xyz file.")

    N_bind = molecule[N_indices[0]]

    # Assign to a Pb site 
    # Use evenly spaced XY point
    max_xy_attempts = 300
    xy_attempt = 0

    while True:
        xy_attempt += 1

        px, py = random_xy(x_min, x_max, y_min, y_max, pbc_margin)

    # Find nearest surface Pb atom in XY
        Pb_index = min(
         Pb_sorted,
         key=lambda i: np.linalg.norm(surface.positions[i][:2] - np.array([px, py]))
        )
        Pb_atom = surface[Pb_index]

    # Displace molecule so O binds above Pb
        displacement = Pb_atom.position - N_bind.position
        displacement[2] += vertical_offset
        displacement[0] -= 2.0

        molecule.positions += displacement

        mol_COM = molecule.get_center_of_mass()

        if is_far_enough(mol_COM, placed_molecules, min_separation, surface.cell):
            break

    # Reset molecule if failed
        molecule.positions -= displacement

        if xy_attempt > max_xy_attempts:
            print(f"WARNING: Could not randomly place molecule {m+1}. Skipping.")
            molecule = None
            break

  


# Find the Pb closest in XY only
    Pb_index = min(
        Pb_sorted,
        key=lambda i: np.linalg.norm(surface.positions[i][:2] - np.array([px, py]))
    )
    Pb_atom = surface[Pb_index]

    # Displace molecule so N binds above Pb
    displacement = Pb_atom.position - N_bind.position
    displacement[2] += vertical_offset
    displacement[0] -=2

    molecule.positions += displacement

    # Ensure COM spacing
    mol_COM = molecule.get_center_of_mass()
    attempt = 0
    while not is_far_enough(mol_COM, placed_molecules, min_separation, surface.cell):
        attempt += 1
        shift = np.random.uniform(-2, 2, size=3)
        shift[2] = 0
        molecule.positions += shift
        mol_COM += shift

        if attempt > 200:
            print(f"WARNING: Could not place molecule {m+1} far enough. Skipping.")
            break

    placed_molecules.append(mol_COM)

    # Add to combined structure
    combined += molecule


outname = f"AEAPTMS-{n_molecules}-molecs-polycrystalline-FAPI-001-2GB-40box.xyz"
write(outname, combined)
print(f"Saved: {outname}")
