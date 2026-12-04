"""Automated walkthrough for new-human-eden.html via Chrome DevTools Protocol.
Usage: python walkthrough_test.py [--shots]
Launches headless Chrome, runs the route / interaction / restart / tour checks
through the page's window.EDEN test API and real key events, and captures screenshots.
"""
import json, os, subprocess, sys, time, base64, urllib.request, pathlib, shutil, tempfile
import websocket

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
HTML = ROOT / "new-human-eden.html" if (ROOT / "new-human-eden.html").exists() else ROOT / "index.html"
SHOTS = ROOT / "screenshots"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
PORT = 9333

class CDP:
    def __init__(self, ws_url):
        self.ws = websocket.create_connection(ws_url, timeout=600, suppress_origin=True)
        self.i = 0
        self.logs = []
    def call(self, method, **params):
        self.i += 1
        my = self.i
        self.ws.send(json.dumps({"id": my, "method": method, "params": params}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get("id") == my:
                if "error" in msg:
                    raise RuntimeError(f"{method}: {msg['error']}")
                return msg.get("result", {})
            if msg.get("method") in ("Runtime.consoleAPICalled", "Runtime.exceptionThrown", "Log.entryAdded"):
                self.logs.append(msg)
    def js(self, expr):
        r = self.call("Runtime.evaluate", expression=expr, returnByValue=True, awaitPromise=True)
        if "exceptionDetails" in r:
            raise RuntimeError("JS error: " + json.dumps(r["exceptionDetails"])[:800])
        return r["result"].get("value")
    def key(self, code, key, vk):
        for t in ("keyDown", "keyUp"):
            self.call("Input.dispatchKeyEvent", type=t, code=code, key=key, windowsVirtualKeyCode=vk)
            time.sleep(0.05)
    def shot(self, name):
        r = self.call("Page.captureScreenshot", format="png")
        SHOTS.mkdir(exist_ok=True)
        p = SHOTS / name
        p.write_bytes(base64.b64decode(r["data"]))
        return p

def main():
    shots = "--shots" in sys.argv
    prof = tempfile.mkdtemp(prefix="eden_cdp_")
    url = HTML.as_uri() + "?autostart"
    args = [CHROME, "--headless=new", f"--remote-debugging-port={PORT}", f"--user-data-dir={prof}",
            "--window-size=1600,900", "--enable-webgl", "--ignore-gpu-blocklist", "--enable-unsafe-swiftshader",
            "--autoplay-policy=no-user-gesture-required", "about:blank"]
    proc = subprocess.Popen(args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(60):
            try:
                tabs = json.loads(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json").read())
                pages = [t for t in tabs if t.get("type") == "page"]
                if pages: break
            except Exception:
                pass
            time.sleep(0.5)
        c = CDP(pages[0]["webSocketDebuggerUrl"])
        c.call("Runtime.enable"); c.call("Page.enable")
        c.call("Emulation.setDeviceMetricsOverride", width=1600, height=900, deviceScaleFactor=1, mobile=False)
        c.call("Page.navigate", url=url)
        t0 = time.time()
        while time.time() - t0 < 300:
            try:
                if c.js("window.EDEN && EDEN.ready"): break
            except Exception:
                pass
            time.sleep(1)
        print("ready after %.1fs" % (time.time() - t0))
        st = c.js("EDEN.state()")
        print("renderer:", st["renderer"]); print("errors at load:", st["errors"])
        results = []
        def check(name, cond, info=""):
            results.append((name, bool(cond), info)); print(("PASS " if cond else "FAIL ") + name, info)

        c.js("EDEN.manual(true); EDEN.fade(1)")
        # ---------- ROUTE ----------
        c.js("EDEN.reset()")
        s = c.js("EDEN.walkTo(0,186,2,60,true)"); print(s)
        check("gate opens on approach", s["gate"] > 0.6, f"gate={s['gate']} pos={s['pos']}")
        s = c.js("EDEN.walkTo(0,140,2,30,true)")
        check("passed through gate into the Throat", s["pos"][2] < 145 and s["zone"] == "throat", str(s["pos"]) + " " + str(s["zone"]))
        s = c.js("EDEN.walkTo(0,60,2,30,true)")
        check("reached the Loom", s["zone"] == "loom", str(s["pos"]))
        check("trail is growing behind the player", s["trail"] > 30, f"trail={s['trail']}")
        s = c.js("EDEN.walkTo(0,0,9,30,true)")
        d = (s["pos"][0]**2 + s["pos"][2]**2) ** 0.5
        check("walked up to the Heart (collision holds)", 7 < d < 12, f"dist={d:.2f}")
        check("heart prompt visible", "Heart" in s["prompt"], s["prompt"])
        # real keyboard E
        c.js("EDEN.manual(false)")
        c.key("KeyE", "e", 69); time.sleep(0.3)
        c.js("EDEN.manual(true)")
        s = c.js("EDEN.state()")
        check("E key triggers reweave (real key event)", s["regrows"] == 1, f"regrows={s['regrows']}")
        if shots:
            c.js("EDEN.sim(1.6,[]); EDEN.tp(-34,0,46); EDEN.face(0,0); EDEN.look(EDEN.face(0,0),0.32)")
            time.sleep(4); c.shot("candidate_loom_reweave.png")
            c.js("EDEN.tp(%f,0,%f)" % (s["pos"][0], s["pos"][2]))
        s = c.js("EDEN.sim(7,[])")
        check("well opens after reweave", s["well"] > 0.95, f"well={s['well']}")
        s = c.js("EDEN.walkTo(14,-14,2,15)")
        s = c.js("EDEN.walkTo(0,-38,1,20)")
        s = c.js("EDEN.sim(14,[])")
        check("descended the well into the Archive", s["under"] and abs(s["pos"][1] + 160) < 0.1, str(s["pos"]))
        s = c.js("EDEN.walkTo(0,-117,0.8,40)")
        check("entered the Unchanged Room through its door", s["zone"] == "room", str(s["pos"]) + " " + str(s["zone"]))
        check("room inscription shown", "never permitted" in s["cap"], s["cap"][:60])
        s = c.js("EDEN.walkTo(0,-38,1.5,40)")
        r = c.js("EDEN.interact()")
        s = c.js("EDEN.sim(12,[])")
        check("lift returns player to the Loom", (not s["under"]) and s["zone"] == "loom", f"interact={r} pos={s['pos']}")
        # fly toggle via real key
        c.js("EDEN.manual(false)"); c.key("KeyF", "f", 70); time.sleep(0.3)
        s = c.js("EDEN.state()"); check("F toggles fly (real key event)", s["fly"] is True)
        c.js("EDEN.manual(true)")
        s = c.js("EDEN.sim(3,['KeyW','Space'])")
        check("fly moves up/forward", s["pos"][1] > 20, str(s["pos"]))
        # restart via real key
        c.js("EDEN.manual(false)"); c.key("KeyR", "r", 82); time.sleep(0.3); c.js("EDEN.manual(true)")
        s = c.js("EDEN.state()")
        check("R restarts (position, world, trail)", s["pos"] == [0, 0, 335] and s["regrows"] == 0 and s["trail"] == 0 and s["well"] == 0 and not s["fly"], str(s))
        # ---------- TOUR ----------
        c.js("EDEN.tour()")
        if shots:
            for t, name in ((20, "candidate_tour_gate.png"), (45, "candidate_tour_loom.png"), (100, "candidate_tour_descent.png")):
                cur = c.js("EDEN.state().tour")
                c.js(f"EDEN.sim({t - cur},[])"); time.sleep(4); c.shot(name)
        s = c.js("EDEN.sim(140,[])")
        check("cinematic tour completes in the Room", s["tour"] is None and s["zone"] == "room" and s["regrows"] == 1, str(s))
        st = c.js("EDEN.state()")
        check("no runtime errors", not st["errors"], str(st["errors"]))
        # ---------- SCREENSHOTS ----------
        if shots:
            c.js("EDEN.hud(false)")
            views = {
                "01_threshold.png": "EDEN.reset(); EDEN.manual(true); EDEN.sim(0.2,[]); EDEN.tp(-26,0,236); EDEN.look(EDEN.face(2,GZ) ,0.16)",
                "02_loom.png": "EDEN.tp(-58,0,40); EDEN.look(EDEN.face(0,-10),0.38); EDEN.sim(2,[])",
                "03_archive.png": "EDEN.jump(3); EDEN.tp(9,-160,-64); EDEN.look(EDEN.face(0,-118),0.42); EDEN.sim(1,[])",
                "04_room.png": "EDEN.tp(0.3,-160,-115.2); EDEN.look(EDEN.face(1.6,-119.6),-0.3); EDEN.sim(0.5,[])",
                "05_archive_up.png": "EDEN.tp(-20,-160,-70); EDEN.look(EDEN.face(0,-38),0.95); EDEN.sim(0.5,[])",
            }
            for name, js in views.items():
                c.js(js.replace("GZ", "165")); time.sleep(5); p = c.shot(name); print("shot", p)
        ok = all(r[1] for r in results)
        print("\nSUMMARY: %d/%d passed" % (sum(r[1] for r in results), len(results)))
        (ROOT / "tools" / "last_test_results.json").write_text(json.dumps([{"check": a, "pass": b, "info": i} for a, b, i in results], indent=1, ensure_ascii=False), encoding="utf-8")
        return 0 if ok else 1
    finally:
        proc.terminate()
        time.sleep(1)
        shutil.rmtree(prof, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())

