from pathlib import Path
from collections import deque,Counter
import re,ast,sys
folder=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).resolve().parent)
rows={int(a):b for a,b in re.findall(r'(\d+): row = "([^"]+)"',(folder/'maze.v').read_text())}
routes=ast.literal_eval(re.search(r'    routes = (.*)',(folder/'play.py').read_text())[1])
starts=[(5,9),(7,13),(11,19)]
directions={1:(1,0),2:(-1,0),4:(0,1),8:(0,-1)}
def tile(l,x,y):
 return rows.get(32*l+y,'#'*21)[x] if 0<=x<21 and 0<=y<32 else '#'
for l,start in enumerate(starts):
 q=deque([(start,'',[start])]);seen={start}; monsters=set()
 while q:
  (x,y),s,p=q.popleft()
  if tile(l,x,y)=='E':
   print(l+1,s,len(s),[sum(a<start[0] for a,b in p),sum(a==start[0] for a,b in p),sum(a>start[0] for a,b in p)],len(set(a for a,b in p)),len(set(b for a,b in p)),sum(a!=b for a,b in zip(s,s[1:])))
   assert s==routes[l]
   continue
  for k,(a,b) in zip('RLDU',directions.values()):
   t=(x+2*a,y+2*b)
   if tile(l,x+a,y+b)!='.':continue
   if tile(l,*t)=='M':monsters.add(t)
   if tile(l,*t) in '.E' and t not in seen:
    seen.add(t); q.append((t,s+k,p+[t]))
 print('reachable before exit incl exit',len(seen),monsters)
ids={}
scope=[]
for line in (folder/'maze.vcd').open():
 parts=line.split()
 if not parts:continue
 if parts[0]=='$scope':scope.append(parts[2])
 if parts[0]=='$upscope':scope.pop()
 if parts[0]=='$var' and scope==['bridge','dut']:ids[parts[4]]=parts[3]
 if parts[0]=='$enddefinitions':break
def edges():
 v={};edge=False
 for line in (folder/'maze.vcd').open():
  a=line.strip()
  if a.startswith('#'):
   if edge:yield v.copy()
   edge=False
  elif a.startswith('b'):
   val,key=a[1:].split()
   if set(val)<=set('01'):v[key]=int(val,2)
  elif a=='1'+ids['clk']:edge=True
 if edge:yield v.copy()
def state(r):return tuple(r[ids[c]] for c in ['state','level','x','y'])
count=Counter()
it=edges();prev=next(it);assert state(prev)==(0,0,5,9)
for i,r in enumerate(it,2):
 st,l,x,y=state(prev);k=prev[ids['press']];want=state(prev);event='idle'
 if st!=1 and k&16:want=(1,0,5,9);event='start'
 elif st==1 and k in directions:
  a,b=directions[k];X,Y=x+2*a,y+2*b
  c=tile(l,X,Y) if tile(l,x+a,y+b)=='.' else '#'
  event=c
  if c=='.':want=(1,l,X,Y)
  if c=='M':want=(1,0,5,9)
  if c=='E':want=(1,l+1,*starts[l+1]) if l<2 else (2,2,11,19)
  if c in 'ME#':print(i,c,state(prev),k,(X,Y),prev[ids['next_tile']],state(r))
 assert want==state(r),(i,want,state(r))
 count[event]+=1;prev=r
print(i,count)
