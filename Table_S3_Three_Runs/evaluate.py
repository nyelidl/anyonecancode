"""Run only on reviewed local code. No supplied script is edited."""
import subprocess,sys,re,hashlib,csv,platform
from pathlib import Path
from rdkit import rdBase
root=Path(__file__).resolve().parent
checker=root/'scripts/validate_calculator.py'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
rows=[]
for i in range(1,4):
    folder=root/f'run{i}'
    script=folder/'my_calculator.py'
    if not script.exists():continue
    def launch(label,args):
        result=subprocess.run([sys.executable,'-IB',*args],cwd=folder,timeout=45,capture_output=True,text=True)
        for suffix,content in [('stdout',result.stdout),('stderr',result.stderr),('status',str(result.returncode))]:
            (folder/f'{label}.{suffix}.txt').write_text(content)
        return result
    test=launch('check',[checker,script])
    counts=re.findall(r'^L[1-5] (\d+/\d+)$',test.stdout,re.M)
    fails=re.findall('^FAIL (.*)$',test.stdout,re.M)
    if len(counts)!=5: counts=['NA']*5
    total=sum(int(v.split('/')[0]) for v in counts) if 'NA' not in counts else None
    first=fails[0] if fails else ('None' if total==57 else 'See check.stderr.txt')
    demo=launch('ethanol',[script])
    rows.append([i,platform.python_version(),rdBase.rdkitVersion,*counts,str(total)+'/57' if total!=None else 'NA',first,'None',test.returncode,demo.returncode,digest(script)])
    print(rows[-1])
with (root/'Table_S3.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['Run','Python','RDKit','L1','L2','L3','L4','L5','Total','First failure','Repair','Checker exit','Ethanol demo exit','Script SHA-256'])
    w.writerows(rows)
