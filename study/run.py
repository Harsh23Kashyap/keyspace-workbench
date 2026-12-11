import hashlib,itertools,json,platform,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];UP=ROOT/'sources/upstream-x86';PIN='11198427a1170654ca646dd20d96c8f349bca2bd'
def field(value,codec):
 if codec=='delimiter':return value+b'\0'
 if codec=='length':return bytes([len(value)])+value
 if codec=='hex':return value.hex().encode()+b'/'
 if codec=='escape':return value.replace(b'\0',b'\0\xff')+b'\0\0'
 raise ValueError(codec)
def main():
 target=ROOT/'results/tree-results.json';assert not target.exists(),'First outcomes are protected'
 assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=UP,text=True).strip()==PIN
 assert not subprocess.check_output(['git','diff','--name-only'],cwd=UP,text=True).strip(),'Upstream tracked source changed'
 words=sorted([bytes(x) for n in range(4) for x in itertools.product((0,1,47,255),repeat=n)]);tuples=list(itertools.product(words,repeat=2));assert len(words)==85 and len(tuples)==7225
 binary=ROOT/'sources/tree-driver';command=['clang++','-arch','x86_64','-std=c++14','-O2','-pthread','-include',str(UP/'config.h'),'-I'+str(UP),str(ROOT/'study/tree_driver.cc'),str(UP/'compiler.o'),str(UP/'misc.o'),str(UP/'libjson.a'),'-o',str(binary)]
 compiled=subprocess.run(command,capture_output=True,text=True);(ROOT/'sources/driver-build.log').write_text(compiled.stdout+compiled.stderr);compiled.check_returncode()
 rows=[];logs=ROOT/'results/executions';logs.mkdir(exist_ok=True)
 for codec in ('delimiter','length','hex','escape'):
  for size in (0,8,32,64):
   prefix=b'p'*size;keys=[prefix+field(a,codec)+field(b,codec) for a,b in tuples];queries=[prefix+field(a,codec) for a in words]
   body=str(len(keys))+' '+str(len(queries))+'\n'+'\n'.join(k.hex() for k in keys+queries)+'\n';name=f'{codec}-{size}'
   (logs/(name+'.input.txt')).write_text(body)
   process=subprocess.run([str(binary)],input=body,capture_output=True,text=True,timeout=60)
   (logs/(name+'.stderr.txt')).write_text(process.stderr);(logs/(name+'.stdout.json')).write_text(process.stdout);process.check_returncode();observed=json.loads(process.stdout)
   rows.append({'codec':codec,'common_prefix_bytes':size,'submitted_key_bytes':sum(map(len,keys)),'unique_stored_key_bytes':sum(map(len,set(keys))),'input_sha256':hashlib.sha256(body.encode()).hexdigest(),'stdout_sha256':hashlib.sha256(process.stdout.encode()).hexdigest(),'observed':observed});print('Completed',name,flush=True)
 result={'scope':'Authored single-threaded application-key census; unchanged Masstree under Rosetta; no throughput claim','upstream_pin':PIN,'protocol_commit':subprocess.check_output(['git','log','-1','--format=%H','--','PROTOCOL.md'],cwd=ROOT,text=True).strip(),'execution_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),'host_architecture':platform.machine(),'binary_architecture':'x86_64','words':[w.hex() for w in words],'tuples':[[a.hex(),b.hex()] for a,b in tuples],'runs':rows}
 target.write_text(json.dumps(result,separators=(',',':'))+'\n')
if __name__=='__main__':main()
