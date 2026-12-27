"""Run from the package root with the pinned requirements installed."""
import csv
import sys
import tempfile
from pathlib import Path
from streamlit.testing.v1 import AppTest
sys.path.insert(0, str(Path('si').resolve()))
from batch_calculator import run_batch

def rows(path):
    with open(path, newline='') as inp:
        return list(csv.DictReader(inp))
source=Path('data/example_input.csv')
with tempfile.TemporaryDirectory() as d:
    dest=Path(d)/'out.csv'
    assert run_batch(source,dest)==(7,1)
    assert rows(dest)==rows('data/example_output.csv')
print('PASS: batch output matches all eight saved rows.')
app=AppTest.from_file(str(Path('si/app.py').resolve()),default_timeout=20).run()
assert not app.exception and app.metric[0].value=='46.07'
app.text_input[0].set_value('CC(=O)Oc1ccccc1C(=O)O').run()
assert app.metric[0].value=='180.16'
app.text_input[0].set_value('CC(=O)[O-].[Na+]').run()
assert app.metric[0].value=='82.03'
app.checkbox[0].check().run()
assert app.metric[0].value=='59.04' and app.metric[-1].value=='-1'
app.text_input[0].set_value('CC(=O)O').run()
assert app.metric[0].value=='60.05' and app.metric[-1].value=='0'
app.text_input[0].set_value('C1CC').run()
assert app.error and not app.exception
print('PASS: ethanol, aspirin, sodium acetate, acetate, acetic acid and invalid input.')
app.checkbox[0].uncheck().run()
app.text_input[0].set_value('CCO').run()
app.get('file_uploader')[0].upload('test.csv',source.read_bytes(),'text/csv').run()
assert not app.exception and '7 processed, 1 failed' in app.success[0].value
table=app.dataframe[0].value
assert len(table)==8 and table.iloc[6]['error'] and table.iloc[7]['name']=='Ibuprofen'
assert table.iloc[0]['Molecular Weight']==46.07 and table.iloc[5]['Formal Charge']==0
assert list(table['Stereocentres'][3:5])==['1S','1R']
app.get('file_uploader')[0].clear().run()
app.get('file_uploader')[0].upload('empty.csv',b'name,smiles\n','text/csv').run()
assert not app.exception and 'at least one' in app.error[0].value
print('PASS: CSV upload and header-only CSV handling.')
