import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
r=json.loads((ROOT/'results/tree-results.json').read_text());a=json.loads((ROOT/'results/analysis.json').read_text());v=json.loads((ROOT/'results/validation.json').read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert v['state']=='pass' and v['tree_results_sha256']==sha(ROOT/'results/tree-results.json') and v['analysis_sha256']==sha(ROOT/'results/analysis.json')
site=ROOT/'website';(site/'conditions').mkdir(parents=True,exist_ok=True);manifest=[];summaries=[]
for run in a['runs']:
 name=f"conditions/{run['codec']}-{run['common_prefix_bytes']}.json";body=json.dumps({'codec':run['codec'],'common_prefix_bytes':run['common_prefix_bytes'],'queries':run['queries']},separators=(',',':'))+'\n';(site/name).write_text(body)
 manifest.append({'codec':run['codec'],'common_prefix_bytes':run['common_prefix_bytes'],'file':name,'sha256':hashlib.sha256(body.encode()).hexdigest()})
 summaries.append({k:value for k,value in run.items() if k!='queries'}|{'query_memberships_exact':sum(q['missing']==q['extra']==0 for q in run['queries'])})
(site/'data.json').write_text(json.dumps({'scope':a['scope'],'tree_results_sha256':v['tree_results_sha256'],'analysis_sha256':v['analysis_sha256'],'upstream_pin':r['upstream_pin'],'words':r['words'],'summaries':summaries,'conditions':manifest,'size_comparison':a['size_comparison'],'primary_exact':a['primary_strong_codecs_exact_on_all_four_layouts']},separators=(',',':'))+'\n');print('Projected16checkedconditions/1360orderedqueries;words85;rawtupletextauthoredhexonly')
