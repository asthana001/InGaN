from mp_api.client import MPRester
from pymatgen.core import Structure, Element
from pymatgen.transformations.standard_transformations import SupercellTransformation
import os
import random

# 1. Download GaN & Build Supercell (Same as before)
with MPRester(os.environ["MP_API_KEY"]) as mpr:
    gan = mpr.get_structure_by_material_id("mp-804")

sc_transform = SupercellTransformation([[2,0,0],[0,2,0],[0,0,2]])
supercell = sc_transform.apply_transformation(gan)

# 2. Find all Ga sites
ga_sites = [i for i, s in enumerate(supercell) if s.specie == Element("Ga")]

# 3. Define the number of In atoms you want to insert
# For 16 Ga sites: 2 = 12.5%, 4 = 25%, 8 = 50%
in_atom_counts = [2, 4, 8] 

# 4. Loop through and create each alloy
for num_in in in_atom_counts:
    # Make a fresh copy of the pure GaN supercell for each composition
    ingan_structure = supercell.copy()
    
    # Randomly pick 'num_in' sites from the available Ga sites
    sites_to_replace = random.sample(ga_sites, num_in)
    
    # Substitute Ga with In at those specific sites
    for site_index in sites_to_replace:
        ingan_structure.replace(site_index, "In")
    
    # Calculate the percentage for the filename
    percentage = (num_in / 16) * 100
    
    # Save the new structure
    filename = f"POSCAR_InGaN_{int(percentage)}pct"
    ingan_structure.to(fmt="poscar", filename=filename)
    
    print(f"Saved {filename} | Composition: {ingan_structure.composition}")