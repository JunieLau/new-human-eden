"""Capture candidate screenshots from many viewpoints (after walking the real route so trails exist)."""
import sys, time, json, subprocess, tempfile, shutil, urllib.request, os
sys.path.insert(0, os.path.dirname(__file__))
from walkthrough_test import CDP, HTML, CHROME, PORT, SHOTS

only = sys.argv[1:]
prof = tempfile.mkdtemp()
proc = subprocess.Popen([CHROME, "--headless=new", f"--remote-debugging-port={PORT}", f"--user-data-dir={prof}", "--window-size=1600,900", "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(60):
        try:
            pages = [t for t in json.loads(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json").read()) if t["type"] == "page"]
            if pages: break
        except Exception: pass
        time.sleep(0.5)
    c = CDP(pages[0]["webSocketDebuggerUrl"]); c.call("Runtime.enable"); c.call("Page.enable")
    c.call("Emulation.setDeviceMetricsOverride", width=1600, height=900, deviceScaleFactor=1, mobile=False)
    c.call("Page.navigate", url=HTML.as_uri() + "?autostart&hq")
    for _ in range(120):
        try:
            if c.js("window.EDEN && EDEN.ready"): break
        except Exception: pass
        time.sleep(0.5)
    c.js("EDEN.manual(true); EDEN.fade(1); EDEN.hud(false)")
    def view(name, setup, wait=3):
        if only and not any(o in name for o in only): return
        c.js(setup); c.js("EDEN.fade(1)"); time.sleep(wait); print("shot", c.shot(name).name, c.js("JSON.stringify(EDEN.state().pos)"))
    # threshold
    view("T1.png", "EDEN.reset();EDEN.tp(0,0,300);EDEN.look(EDEN.face(0,165),0.12);EDEN.sim(0.5,[])")
    view("T2.png", "EDEN.tp(-30,0,250);EDEN.look(EDEN.face(5,170),0.2);EDEN.sim(0.5,[])")
    view("T3.png", "EDEN.tp(9,0,203);EDEN.look(EDEN.face(0,165),0.36);EDEN.sim(4,[])")
    # walk the route to leave a trail, then the Loom
    c.js("EDEN.reset();EDEN.walkTo(0,186,2,60,true);EDEN.walkTo(0,140,2,30,true);EDEN.walkTo(0,60,2,30,true);EDEN.walkTo(-20,30,2,30,false);EDEN.walkTo(-8,12,2,30,false);EDEN.walkTo(20,20,2,30,false);EDEN.walkTo(0,60,2,30,false);EDEN.sim(3,[])")
    view("L1.png", "EDEN.tp(20,0,70);EDEN.look(EDEN.face(0,-10),0.42);EDEN.sim(0.3,[])")
    view("L2.png", "EDEN.tp(-12,0,58);EDEN.look(EDEN.face(-22,-40),0.3);EDEN.sim(0.3,[])")
    view("L3.png", "EDEN.tp(70,48,70,undefined,undefined,true);EDEN.look(EDEN.face(0,0),-0.28);EDEN.sim(0.3,[])")
    view("L5.png", "EDEN.tp(6,0,44,undefined,undefined,false);EDEN.look(EDEN.face(0,0),0.05);EDEN.sim(0.3,[])")
    view("L4.png", "EDEN.tp(10,0,12,undefined,undefined,false);EDEN.regrow();EDEN.sim(1.8,[]);EDEN.tp(32,0,44);EDEN.look(EDEN.face(0,0),0.32);EDEN.sim(0.1,[])")
    c.js("EDEN.sim(8,[])")
    view("L6.png", "EDEN.tp(16,0,-14);EDEN.look(EDEN.face(0,-38),-0.25);EDEN.sim(0.3,[])")
    # archive
    c.js("EDEN.jump(3);EDEN.walkTo(0,-90,2,40,false);EDEN.sim(1,[])")
    view("A1.png", "EDEN.tp(8,-160,-58);EDEN.look(EDEN.face(0,-118),0.22);EDEN.sim(0.3,[])")
    view("A2.png", "EDEN.tp(-25,-160,-70);EDEN.look(EDEN.face(0,-38),0.9);EDEN.sim(0.3,[])")
    view("A3.png", "EDEN.tp(0,-70,-38,undefined,undefined,true);EDEN.look(EDEN.face(0,-118),-0.42);EDEN.sim(0.2,[])")
    view("A5.png", "EDEN.tp(13,-160,-100,undefined,undefined,false);EDEN.look(EDEN.face(0,-118),0.12);EDEN.sim(0.3,[])")
    view("A4.png", "EDEN.tp(0.3,-160,-115.2);EDEN.look(EDEN.face(1.6,-119.6),-0.3);EDEN.sim(0.3,[])")
    print("errors:", c.js("EDEN.state().errors"))
finally:
    proc.terminate(); time.sleep(1); shutil.rmtree(prof, ignore_errors=True)

