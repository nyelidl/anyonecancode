"""Run a fixed teaching checklist against a trusted local Python module."""
import csv
import importlib.util
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOL = {'Molecular Weight': ('mw', .01), 'LogP': ('logp', .01), 'TPSA': ('tpsa', .01)}

def close(x, y, tol=.01):
    try:
        return math.isclose(float(x), float(y), abs_tol=tol+1e-10, rel_tol=0)
    except (ValueError, TypeError):
        return False

def run(path):
    spec = importlib.util.spec_from_file_location('candidate', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    calculate = module.calculate_properties
    with (ROOT/'data/validation_set.csv').open() as f:
        ref = list(csv.DictReader(f))
    valid = [r for r in ref if r['parsed']=='OK']
    results = {i: [] for i in range(1,6)}
    def check(level,label,condition):
        results[level].append(bool(condition))
        print('PASS' if condition else 'FAIL', label)
    def call(s, **kwargs):
        try:
            answer = calculate(s, **kwargs)
            if isinstance(answer,dict):
                return answer
            print('Expected a dictionary for',repr(s))
        except Exception as exc:
            print(repr(s), type(exc).__name__, str(exc).splitlines()[0])
        return {}
    out = {r['name']:call(r['smiles']) for r in valid}
    for r in valid:
        d = out[r['name']]
        check(1, r['name'], d and not d.get('error') and all(k in d for k in TOL))
    for s in ['C1CC','','   ',None]:
        d = call(s)
        check(2, 'reject '+repr(s), isinstance(d.get('error'),str) and d['error'].strip()
              and all(d.get(k) is None for k in [*TOL,'H-Bond Donors','H-Bond Acceptors']))
    for r in valid:
        d = out[r['name']]
        for field,(col,tol) in TOL.items():
            check(3,r['name']+' '+field,close(d.get(field),r[col],tol))
        check(4,r['name']+' formula, charge, fragments and H-bond counts',
              all(d.get(k)==int(r[col]) for k,col in [('Formal Charge','formal_charge'),
              ('Fragments in input','n_fragments'),('H-Bond Donors','hbd'),('H-Bond Acceptors','hba')])
              and d.get('Molecular Formula')==r['formula'])
    for r in valid:
        if r['name'].endswith('alanine'):
            check(4,r['name']+' configuration (fixed input order)',out[r['name']].get('Stereocentres')==r['cip'])
    check(4,'unassigned alanine',call('CC(N)C(=O)O').get('Stereocentres')=='1?')
    check(4,'whole salt policy',out['Sodium acetate'].get('Salt policy')=='input kept as given')
    d=call('CC(=O)[O-].[Na+]',strip_salts=True)
    check(4,'acetate after fragment selection',close(d.get('Molecular Weight'),59.04)
          and d.get('Formal Charge')==-1 and d.get('Molecular Formula')=='C2H3O2-'
          and d.get('Salt policy')=='largest fragment kept' and d.get('Fragments in input')==2)
    for r in valid:
        first=out[r['name']]
        again=[call(r['smiles']) for _ in range(2)]
        check(5,r['name']+' repeatability',first and not first.get('error') and all(x==first for x in again))
    for i,checks in results.items():
        print(f'L{i} {sum(checks)}/{len(checks)}')
    return all(all(v) for v in results.values())

if __name__=='__main__':
    if len(sys.argv)!=2:
        sys.exit('Usage: python scripts/validate_calculator.py si/calculator_v2_validated.py')
    sys.exit(0 if run(Path(sys.argv[1])) else 1)
