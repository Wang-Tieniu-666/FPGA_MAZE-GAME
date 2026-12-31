"""Recreate Level 3 offline and compare its rows with maze.v without editing it."""
from pathlib import Path
import random,re
from collections import deque
P=Path(__file__).resolve().parent
dirs=[(1,0,'R'),(-1,0,'L'),(0,1,'D'),(0,-1,'U')]
def paths(grid,start):
 q=deque([(start,'')]); seen={start:''}
 while q:
  (x,y),s=q.popleft()
  for dx,dy,k in dirs:
   X=x+2*dx;Y=y+2*dy
   if 0<X<len(grid[0])-1 and 0<Y<len(grid)-1 and grid[y+dy][x+dx]=='.' and grid[Y][X]!='#' and (X,Y) not in seen:
    seen[X,Y]=s+k
    if grid[Y][X]!='M':q.append(((X,Y),s+k))
 return seen
for seed in range(10000):
 rng=random.Random(seed)
 g=[list('#'*21) for _ in range(21)]
 def carve(x,y):
  g[y][x]='.'
  for dx,dy,k in rng.sample(dirs,4):
   X=x+2*dx;Y=y+2*dy
   if 0<X<20 and 0<Y<20 and g[Y][X]=='#':
    g[y+dy][x+dx]='.';carve(X,Y)
 carve(11,19)
 paths3=paths(g,(11,19));route=paths3[9,1]
 points=[pos for pos,s in paths3.items() if route.startswith(s)]
 if not 56<=len(route)<=70 or set(x for x,y in points)!=set(range(1,20,2)) or sum(x<=9 for x,y in points)<26 or sum(x>=11 for x,y in points)<26:continue
 branches=[pos for pos,s in paths3.items() if s and not route.startswith(s) and route.startswith(s[:-1])]
 if len(branches)>=3:break
for x,y in [branches[0],branches[len(branches)//2],branches[-1]]:g[y][x]='M'
g[1][9]='E'

rows = {int(n): r for n, r in re.findall(r'(\d+): row = "([^"]+)"', (P/"maze.v").read_text())}
print("Seed:", seed, "Route:", route)
for y, row in enumerate(g):
    result = "".join(row)
    print(result)
    assert result.ljust(21, "#") == rows[64 + y], y
print("Map matches maze.v")
