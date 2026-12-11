from pathlib import Path
import json,re,hashlib
root=Path(__file__).resolve().parents[1]
def sources(folder):
    return [p for p in (root/folder).rglob('*') if p.suffix in ['.js','.ts']]
def count(files,pattern):
    return sum(len(re.findall(pattern,p.read_text(encoding='utf-8'))) for p in files)
before=sources('baseline/lab6'); after=sources('tests/pages')+sources('tests/components')
metrics={
 'username_before_specs':count([p for p in before if '.spec.' in p.name],r"getByPlaceholder\('Username'\)"),
 'username_before_all':count(before,r"getByPlaceholder\('Username'\)"),
 'username_after':count(after,r"getByPlaceholder\('Username'\)"),
 'card_before_literal_css':count(before,r"locator\('\.inventory_item'\)"),
 'card_before_data_test':count(before,r'''locator\('\[data-test="inventory-item"\]'\)'''),
 'card_after':count(after,r"locator\('\.inventory_item'\)"),
 'locators_in_specs':count([p for p in sources('tests') if '.spec.' in p.name],r'\.(?:locator|getBy\w+|frameLocator)\('),
 'assertions_in_objects':count(after,r'\bexpect\('),
 'source_files':{str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sources('baseline')},
}
(root/'artifacts').mkdir(exist_ok=True)
(root/'artifacts/audit.json').write_text(json.dumps(metrics,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(metrics,ensure_ascii=False,indent=2))
assert metrics['locators_in_specs']==0 and metrics['assertions_in_objects']==0
