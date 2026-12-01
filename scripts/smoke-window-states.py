#!/usr/bin/env python3
"""Check initial states and Qt-style maximize/fullscreen/restore sequences over xdg-shell."""
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys
import tempfile
import time
h = runpy.run_path(str(Path(__file__).with_name('smoke-shell.py')))
compositor, fixture = [str(Path(a).resolve()) for a in sys.argv[1:3]]
processes = []
with tempfile.TemporaryDirectory(prefix='jlinux-window-states-') as directory:
    root = Path(directory)
    env = dict(os.environ, XDG_RUNTIME_DIR=directory, WLR_BACKENDS='headless',
               WLR_RENDERER='pixman', WLR_HEADLESS_OUTPUTS='1', JLINUX_TEST_INPUT='1')
    logfile, events = root/'server.log', root/'events'
    def log(): return logfile.read_text(errors='replace')
    def configs(index):
        return [tuple(map(int, m)) for m in re.findall(rf'^configure {index} (\d+) (\d+) ([01]) ([01])$', events.read_text(), re.M)]
    def command(name, index=0, minw=0, minh=0):
        client.stdin.write(f'{name} {index} -1 {minw} {minh} 0 0\n'); client.stdin.flush()
    def expect(name, expected, index=0, minw=0):
        before = len(configs(index))
        command(name,index,minw)
        h['wait_for'](lambda:len(configs(index))>before, processes, f'{name} configure')
        time.sleep(.08)
        assert configs(index)[-1] == expected, (name,index,configs(index)[-1],expected)
    try:
        with logfile.open('w') as out, events.open('w') as results:
            server = subprocess.Popen([compositor],env=env,stdout=out,stderr=out);processes.append(server)
            h['wait_for'](lambda:'JLinux compositor pronto:' in log(),processes,'compositor')
            env['WAYLAND_DISPLAY'] = next(p.name for p in root.glob('wayland-*') if p.is_socket())
            client = subprocess.Popen([fixture],env=env,stdin=subprocess.PIPE,stdout=results,stderr=out,text=True);processes.append(client)
            normal, maximized, fullscreen = (1000,600,0,0), (1280,684,1,0), (1280,720,0,1)
            expect('create',normal)
            # Qt unsets maximized before entering fullscreen and requests maximized before leaving it.
            expect('maximize',maximized)
            expect('qtfullscreen',fullscreen)
            expect('fullmax',maximized)
            expect('unmaximize',normal)
            # Unmaximize must also take effect while fullscreen, preserving the normal restore size.
            expect('maximize',maximized)
            expect('fullscreen',(1280,720,1,1))
            expect('normal',normal)
            # Repeating unset_fullscreen must acknowledge without restoring stale geometry.
            expect('fullscreen',fullscreen)
            expect('restore',normal)
            expect('limits',(1100,600,0,0),minw=1100)
            expect('restore',(1100,600,0,0),minw=1100)
            expect('maxcreate',maximized,index=1)
            expect('unmaximize',normal,index=1)
            expect('fullcreate',fullscreen,index=2)
            expect('restore',normal,index=2)
            # Redundant requests still require a configure reply.
            expect('restore',normal,index=2)
            expect('unmaximize',normal,index=2)
            h['stop'](client);processes.remove(client)
            h['stop'](server);processes.remove(server)
            assert server.returncode==0
    except Exception:
        print(log(),events.read_text(),file=sys.stderr);raise
    finally:
        for process in reversed(processes):h['stop'](process)
print('Window states: initial maximize/fullscreen, Qt transitions, restore and redundant requests passed.')
