"""Check the static demo against the Verilog map, including padding."""
from pathlib import Path
import json
import re

root = Path(__file__).resolve().parent
rtl = (root/'Maze/maze.v').read_text(encoding='utf8')
site = (root/'index.html').read_text(encoding='utf8')
rows = dict(re.findall(r'(\d+): row = "([^"]+)"', rtl))
web, _ = json.JSONDecoder().raw_decode(site.split('const rows=', 1)[1])
assert len(rows) == 47 and web == rows, 'Static demo and RTL maps differ'
print('PASS: all 47 rows match the web demo.')
