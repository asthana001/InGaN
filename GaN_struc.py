from mp_api.client import MPRester
from pymatgen.core import Structure, Element
from pymatgen.transformations.standard_transformations import SupercellTransformation
import os
import sys

# 1. Download GaN from Materials Project
print("Downloading GaN from Materials Project...")
with MPRester(os.environ["MP_API_KEY"]) as mpr:
    gan = mpr.get_structure_by_material_id(sys.argv[1])
print(f"GaN unit cell: {gan.composition} | {len(gan)} atoms")

# 2. Build 2x2x2 supercell
sc_transform = SupercellTransformation([[2,0,0],[0,2,0],[0,0,2]])
supercell = sc_transform.apply_transformation(gan)
print(f"Supercell: {supercell.composition} | {len(supercell)} atoms")

# 3. Check Ga sites available for In substitution
ga_sites = [i for i, s in enumerate(supercell) if s.specie == Element("Ga")]
print(f"Ga sites available for substitution: {len(ga_sites)}")

# 4. Save structure
#supercell.to(filename="POSCAR_GaN_2x2x2")
supercell.to(fmt="poscar", filename="GaN_2x2x2.vasp")
print("Saved GaN_2x2x2.vasp")