import os, subprocess, sys, tempfile, webbrowser
from pathlib import Path
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Timer

os.chdir(Path(__file__).resolve().parent)
temp = tempfile.TemporaryDirectory()
binary = os.path.join(temp.name, 'maze')
subprocess.run(['iverilog','-g2012','-s','bridge','-o',binary,'maze.v','bridge.sv'],check=True)
sim = subprocess.Popen(['vvp','-i',binary] + (['+wave'] if '--test' in sys.argv else []),
                       stdin=subprocess.PIPE,stdout=subprocess.PIPE,universal_newlines=True)

def sample(mask, cycles=9):
    sim.stdin.write('%d %d\n' % (mask, cycles))
    sim.stdin.flush()
    while True:
        line = sim.stdout.readline()
        if not line: raise RuntimeError('Simulator closed')
        if line.startswith('FRAME '): return line.strip()[6:]

def press(mask):
    sample(0)
    return sample(mask)

if '--test' in sys.argv:
    keys=dict(R=1,L=2,D=4,U=8)
    assert sample(0).startswith('0 0 5 9 ')
    press(16)
    sample(0)
    sample(keys['L'],1)
    assert sample(0).startswith('1 0 5 9 ')
    assert press(4).startswith('1 0 5 9 ')
    routes = ['LUULURRRUL', 'LLULUUUURURDDRDDDRDRRULUURULLULU', 'RULUURULULDDLUULDLDRDDDLUULUUURULUUURDRRRDRURRRDLDLDRRRUUUULLLLL']
    monster_routes = ['LUULD', 'LLULD', 'RULUURULULDDLUULDLDRDDDR']
    for stage, collision in enumerate(monster_routes):
        for earlier_route in routes[:stage]:
            for key in earlier_route: press(keys[key])
        for key in collision: result = press(keys[key])
        assert result.startswith('1 0 5 9 '), (stage, result)
        print('Monster in level',stage+1,'restarted level 1')
    for stage,route in enumerate(routes):
        for k in route:
            result=press(keys[k])
            assert sample(keys[k],30)==result
        assert result.startswith(['1 1 7 13 ','1 2 11 19 ','2 2 '][stage])
        print('Level',stage+1,'passed in',len(route),'moves')
    assert press(16).startswith('1 0 5 9 ')
    print('PASS: bounce, hold, wall, monster, levels, finish, restart')
else:
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path=='/':
                data=Path('game.html').read_bytes()
                mime='text/html; charset=utf-8'
            elif self.path=='/state':
                data=sample(0).encode(); mime='text/plain'
            else: return self.send_error(404)
            self.reply(data,mime)
        def do_POST(self):
            if self.path not in ['/key/'+str(n) for n in (1,2,4,8,16)]: return self.send_error(404)
            self.reply(press(int(self.path.split('/')[-1])).encode(),'text/plain')
        def reply(self,data,mime):
            self.send_response(200)
            self.send_header('Content-Type',mime)
            self.send_header('Cache-Control','no-store')
            self.end_headers()
            self.wfile.write(data)
        def log_message(self,*args): pass
    server=HTTPServer(('127.0.0.1',0),Handler)
    url='http://127.0.0.1:%d/' % server.server_port
    print(url,flush=True)
    Timer(.4,lambda:webbrowser.open(url)).start()
    try: server.serve_forever()
    except KeyboardInterrupt: pass
sim.stdin.close()
sim.wait()
