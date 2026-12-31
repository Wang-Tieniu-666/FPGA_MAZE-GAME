"""Verify the final Level 2 route against the scanned map and VCD."""
from pathlib import Path
from collections import deque
import subprocess,ast,re
d=Path(__file__).resolve().parent
r=ast.literal_eval(re.search('    routes = (.*)',(d/'play.py').read_text())[1])
subprocess.run(['iverilog','-g2012','-s','bridge','-o','scan.vvp','maze.v','bridge.sv'],cwd=d,check=True)
signals='0 9\n16 9\n'+''.join('0 9\n%d 9\n'%dict(R=1,L=2,U=8,D=4)[c] for c in r[0])
output=subprocess.run(['vvp','-i','scan.vvp'],input=signals,text=True,cwd=d,capture_output=True,check=True)
frame=[l for l in output.stdout.splitlines() if l.startswith('FRAME')][-1]
assert frame.startswith('FRAME 1 1 7 13 ')
a=frame.split()[-1];assert len(a)==441
print('Level 2 from bridge scan, visible 15 x 15')
for i in range(15):print(a[i*21:i*21+15])
def search(ok):
 q=deque([((7,13),[(7,13)])]);seen={(7,13)}
 while q:
  (x,y),p=q.popleft()
  if a[y*21+x]=='E':return p
  for b,c in ((1,0),(-1,0),(0,1),(0,-1)):
   X=x+2*b;Y=y+2*c
   if ok(X) and 0<X<14 and 0<Y<14 and a[(y+c)*21+x+b]=='.' and a[Y*21+X] in '.E' and (X,Y) not in seen:
    q.append(((X,Y),p+[(X,Y)]));seen.add((X,Y))
 return []
p=search(lambda x:True)
assert len(p)==33
for title,allowed in [('Remove left',lambda x:x>=7),('Remove right',lambda x:x<=7),('Remove column 1',lambda x:x!=1),('Remove column 13',lambda x:x!=13)]:
 assert not search(allowed)
 print(title,'NO SAFE EXIT')
import audit
edges=list(audit.edges())
q=[]
for e in edges[2059:3595]:
 st,l,x,y=audit.state(e)
 assert (st,l)==(1,1)
 if not q or q[-1]!=(x,y):q.append((x,y))
assert audit.state(edges[3595])==(1,2,11,19)
assert q==p[:-1] and edges[3594][audit.ids['next_tile']]==69
print('VCD positions before the exit',q)
print('Exit target',p[-1],'PASS')

