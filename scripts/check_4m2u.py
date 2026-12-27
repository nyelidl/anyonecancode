"""Measure two crystallographic distances for Figure 2. Python standard library only."""
from pathlib import Path
from math import dist

def measure(lines):
    atoms = {}
    for line in lines:
        if line.startswith('HETATM') and line[21] == 'A':
            key = (line[17:20].strip(), int(line[22:26]), line[12:16].strip())
            if key in atoms:
                raise ValueError(f'Ambiguous site: {key}')
            atoms[key] = tuple(float(line[i:i+8]) for i in (30, 38, 46))
    zinc = atoms['ZN', 301, 'ZN']
    distances = {}
    for name, group, expected in [('N13', 'sulfonamide', 2.04), ('N14', 'ethylamino', 6.79)]:
        value = dist(zinc, atoms['ETS', 302, name])
        distances[name] = value
        print(f'Zn301 to {name} ({group}): {value:.2f} Å')
        if round(value, 2) != expected:
            raise ValueError('Distance differs from the reference. Check the input coordinates.')

    closest = min(distances, key=distances.get)
    print("Closest ligand nitrogen:", closest)
    return closest, distances

if __name__ == '__main__':
    source = Path(__file__).resolve().parents[1] / 'data' / '4m2u_sites.pdb'
    measure(source.read_text().splitlines())
