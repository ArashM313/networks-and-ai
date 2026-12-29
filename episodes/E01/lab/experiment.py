"""Local-only, reproducible HTTP exercise. Run with Python 3.9+."""
from pathlib import Path
import sys,subprocess,time,http.client,json,tempfile,shutil,socket
root=Path(__file__).resolve().parent
address='127.0.0.1'
port=8000
def run():
 with tempfile.TemporaryDirectory(prefix='arash-http-') as folder:
  home=Path(folder)
  shutil.copyfile(root/'site/index.html',home/'index.html')
  command=[sys.executable,'-m','http.server',str(port),'--bind',address]
  with socket.socket() as s:
   s.bind((address,port))
  p=subprocess.Popen(command,cwd=home,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,text=True)
  try:
   for i in range(80):
    if p.poll()!=None: raise RuntimeError(p.stderr.read())
    try:
     with socket.create_connection((address,port),timeout=.4): break
    except OSError: time.sleep(.05)
   else: raise RuntimeError('Server did not start')
   records=[]
   for i,path in enumerate(['/index.html','/missing.html','/missing.html','/']):
    if i==2: shutil.copyfile(home/'index.html',home/'missing.html')
    c=http.client.HTTPConnection(address,port,timeout=5)
    c.request('GET',path)
    r=c.getresponse()
    data=r.read()
    v={10:'1.0',11:'1.1'}[r.version]
    print('GET',path,'HTTP/1.1')
    print(f'HTTP/{v} {r.status} {r.reason}')
    print('Content-Type:',r.getheader('Content-Type'))
    print('Content-Length:',r.getheader('Content-Length'))
    print()
    records.append(dict(path=path,files=sorted(a.name for a in home.iterdir()),version=v,status=r.status,reason=r.reason,headers=r.getheaders(),body=data.decode('utf-8')))
    assert len(data)==int(r.getheader('Content-Length'))
    c.close()
   assert [a['status'] for a in records]==[200,404,200,200]
   assert records[0]['body']==records[2]['body']==records[3]['body']
   return dict(python=sys.version.split()[0],command=command[1:],responses=records)
  finally:
   p.terminate()
   p.wait(timeout=5)
   print(p.stderr.read(),file=sys.stderr)
if __name__=='__main__':
 results=run()
 if '--save' in sys.argv:
  with open('results.json','x',encoding='utf-8') as f: json.dump(results,f,ensure_ascii=False,indent=2)
