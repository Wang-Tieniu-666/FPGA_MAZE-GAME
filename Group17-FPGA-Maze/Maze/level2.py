"""Recreate Level 2 offline and compare its rows with maze.v without editing it."""
import random, re, ast, json
from pathlib import Path
from collections import deque
P=Path(__file__).resolve().parent
for seed in range(100000):
 rng=random.Random(seed)
 grid=[list('#'*15) for _ in range(15)]
 paths={};pts={}
 def carve(x,y,s,route):
  grid[y][x]='.';paths[x,y]=s;pts[x,y]=route+[(x,y)]
  for dx,dy,k in rng.sample([(1,0,'R'),(-1,0,'L'),(0,1,'D'),(0,-1,'U')],4):
   X=x+2*dx;Y=y+2*dy
   if 0<X<14 and 0<Y<14 and grid[Y][X]=='#':
    grid[y+dy][x+dx]='.';carve(X,Y,s+k,pts[x,y])
 carve(7,13,'',[])
 route=paths[7,1];spots=pts[7,1]
 if len(route)!=32 or not route.endswith('U') or not route.startswith('L'):continue
 if sum(x<7 for x,y in spots)!=sum(x>7 for x,y in spots) or len(set(x for x,y in spots))!=7:continue
 if sum(x<7 for x,y in spots)<13:continue
 if sum(x==7 for x,y in spots)<5:continue
 if any(len(set(y for x,y in spots if x==col))<3 for col in (1,13)):continue
 if sum(route[i]!=route[i+1] for i in range(31))<18:continue
 options=[(x,y) for (x,y),s in paths.items() if s and 3<len(s)<32 and not route.startswith(s) and route.startswith(s[:-1]) and not any(t.startswith(s) and t!=s for t in paths.values())]
 if any(not any((x-7)*side>0 for x,y in options) for side in (-1,1)):continue
 monsters=[next(t for t in options if (t[0]-7)*side>0) for side in (-1,1)]
 break
else:raise ValueError()
for x,y in monsters:grid[y][x]='M'
grid[1][7]='E'
print(seed,route,spots,[(m,paths[m]) for m in monsters])

rows = {int(n): r for n, r in re.findall(r'(\d+): row = "([^"]+)"', (P/"maze.v").read_text())}
print("Seed:", seed, "Route:", route)
for y, row in enumerate(grid):
    result = "".join(row)
    print(result)
    assert result.ljust(21, "#") == rows[32 + y], y
print("Map matches maze.v")
