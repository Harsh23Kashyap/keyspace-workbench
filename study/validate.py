"""Independent byte-codec oracle and complete real-tree output checks."""
import hashlib,json,sys
from itertools import product
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];path=ROOT/'results/tree-results.json';data=json.loads(path.read_text());target=ROOT/'results/analysis.json';checking='--check' in sys.argv
assert checking or not target.exists(),'Keep first analysis; use --check to verify saved results'
alphabet=[0,1,47,255];words=[b''];words.extend(bytes(value) for length in [1,2,3] for value in product(alphabet,repeat=length));words.sort();pairs=sorted(product(words,words))
assert data['words']==[x.hex() for x in words] and data['tuples']==[[a.hex(),b.hex()] for a,b in pairs]
def encode_component(word,codec):
 if codec=='delimiter':return bytes(list(word)+[0])
 if codec=='length':return bytes([len(word)]+list(word))
 if codec=='hex':return ''.join(format(c,'02x') for c in word).encode('ascii')+bytes([47])
 if codec=='escape':
  output=[]
  for value in word:output.extend([0,255] if value==0 else [value])
  return bytes(output+[0,0])
 raise ValueError(codec)
rows=[];checked_gets=checked_scans=checked_queries=0
for run in data['runs']:
 codec=run['codec'];prefix=bytes([112]*run['common_prefix_bytes']);keys=[prefix+encode_component(a,codec)+encode_component(b,codec) for a,b in pairs];queries=[prefix+encode_component(a,codec) for a in words];final={}
 for index,key in enumerate(keys):final[key]=index
 expected_scan=[final[key] for key in sorted(final)];expected_gets=[final[key] for key in keys];observed=run['observed'];name=f"{codec}-{run['common_prefix_bytes']}";directory=ROOT/'results/executions'
 body=str(len(keys))+' '+str(len(queries))+'\n'+'\n'.join(k.hex() for k in keys+queries)+'\n'
 assert (directory/(name+'.input.txt')).read_text()==body and hashlib.sha256(body.encode()).hexdigest()==run['input_sha256']
 raw=(directory/(name+'.stdout.json')).read_bytes();assert hashlib.sha256(raw).hexdigest()==run['stdout_sha256'] and json.loads(raw)==observed
 assert (directory/(name+'.stderr.txt')).read_bytes()==b''
 assert observed['inserted']==7225 and observed['overwrites']==7225-len(final) and observed['gets']==expected_gets and observed['scan']==expected_scan
 assert run['submitted_key_bytes']==sum(len(key) for key in keys) and run['unique_stored_key_bytes']==sum(len(key) for key in final)
 query_details=[]
 for first,prefix_query,actual in zip(words,queries,observed['queries']):
  native_expected=[final[key] for key in sorted(final) if key.startswith(prefix_query)]
  assert actual==native_expected,'Native tree differs from encoded-byte oracle'
  logical_expected=[i for i,pair in enumerate(pairs) if pair[0]==first]
  query_details.append({'first_field_hex':first.hex(),'logical_expected':logical_expected,'actual':actual,'exact':actual==logical_expected,'missing':len(set(logical_expected)-set(actual)),'extra':len(set(actual)-set(logical_expected))})
 assert len(observed['queries'])==85
 rows.append({'codec':codec,'common_prefix_bytes':run['common_prefix_bytes'],'logical_records':7225,'unique_stored_keys':len(final),'overwrites':observed['overwrites'],'point_logical_identity_failures':sum(actual!=i for i,actual in enumerate(observed['gets'])),'full_scan_equals_logical_tuple_order':observed['scan']==list(range(7225)),'exact_first_field_queries':sum(q['exact'] for q in query_details),'query_count':85,'submitted_key_bytes':run['submitted_key_bytes'],'unique_stored_key_bytes':run['unique_stored_key_bytes'],'queries':query_details})
 checked_gets+=7225;checked_scans+=len(expected_scan);checked_queries+=85
strong=[r for r in rows if r['codec'] in ('hex','escape')];assert len(strong)==8
primary=all(r['overwrites']==r['point_logical_identity_failures']==0 and r['full_scan_equals_logical_tuple_order'] and r['exact_first_field_queries']==85 for r in strong)
comparison=[]
for length in (0,8,32,64):
 escaped=next(r for r in rows if r['codec']=='escape' and r['common_prefix_bytes']==length);hexed=next(r for r in rows if r['codec']=='hex' and r['common_prefix_bytes']==length)
 comparison.append({'common_prefix_bytes':length,'escape_key_bytes':escaped['submitted_key_bytes'],'hex_key_bytes':hexed['submitted_key_bytes'],'escape_minus_hex_bytes':escaped['submitted_key_bytes']-hexed['submitted_key_bytes'],'fraction_key_bytes_saved':1-escaped['submitted_key_bytes']/hexed['submitted_key_bytes']})
result={'scope':'Deterministic authored tuple census; encoded payload bytes only; no time/memory claims','tree_results_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'primary_strong_codecs_exact_on_all_four_layouts':primary,'all_native_outputs_match_encoded_byte_oracle':True,'point_lookups_checked':checked_gets,'scan_rows_checked':checked_scans,'prefix_queries_checked':checked_queries,'runs':rows,'size_comparison':comparison}
if checking:
 assert json.loads(target.read_text())==result
 saved=json.loads((ROOT/'results/validation.json').read_text());assert saved['tree_results_sha256']==result['tree_results_sha256'] and saved['analysis_sha256']==hashlib.sha256(target.read_bytes()).hexdigest()
else:
 target.write_text(json.dumps(result,separators=(',',':'))+'\n');(ROOT/'results/validation.json').write_text(json.dumps({'state':'pass','tree_results_sha256':result['tree_results_sha256'],'analysis_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'primary_exact':primary,'point_lookups_checked':checked_gets,'scan_rows_checked':checked_scans,'prefix_queries_checked':checked_queries},indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='runs'},indent=2));print('Per-codec no-prefix:')
for row in rows:
 if row['common_prefix_bytes']==0:print({k:v for k,v in row.items() if k!='queries'})
