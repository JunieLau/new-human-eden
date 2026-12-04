"""Render the cinematic tour frame-by-frame in headless Chrome and encode an MP4.
Usage: python export_tour.py [seconds=60] [fps=30] [width=1920] [height=1080]
"""
import sys, time, json, subprocess, tempfile, shutil, urllib.request, os, base64, pathlib
sys.path.insert(0, os.path.dirname(__file__))
from walkthrough_test import CDP, HTML, CHROME, PORT, ROOT

SECS = float(sys.argv[1]) if len(sys.argv) > 1 else 60
FPS = int(sys.argv[2]) if len(sys.argv) > 2 else 30
W = int(sys.argv[3]) if len(sys.argv) > 3 else 1920
H = int(sys.argv[4]) if len(sys.argv) > 4 else 1080
TOUR_LEN = 126.0
FFMPEG = r"D:\ffmpeg\bin\ffmpeg.exe"
OUT = ROOT / "video" / f"new-human-eden-cinematic-tour-{int(SECS)}s-{W}x{H}-silent.mp4"
frames = pathlib.Path(tempfile.mkdtemp(prefix="eden_frames_"))
prof = tempfile.mkdtemp()
proc = subprocess.Popen([CHROME, "--headless=new", f"--remote-debugging-port={PORT}", f"--user-data-dir={prof}", f"--window-size={W},{H}", "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(60):
        try:
            pages = [t for t in json.loads(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json").read()) if t["type"] == "page"]
            if pages: break
        except Exception: pass
        time.sleep(0.5)
    c = CDP(pages[0]["webSocketDebuggerUrl"]); c.call("Runtime.enable"); c.call("Page.enable")
    c.call("Emulation.setDeviceMetricsOverride", width=W, height=H, deviceScaleFactor=1, mobile=False)
    c.call("Page.navigate", url=HTML.as_uri() + "?autostart")
    for _ in range(240):
        try:
            if c.js("window.EDEN && EDEN.ready"): break
        except Exception: pass
        time.sleep(0.5)
    speed = TOUR_LEN / SECS
    c.js(f"""EDEN.manual(true);window.__tourSpeed={speed};
      const st=document.createElement('style');st.textContent='#help,#mode,#cross,#prompt{{display:none!important}}';document.head.appendChild(st);
      EDEN.tour();EDEN.fade(1);""")
    n = int(SECS * FPS)
    t0 = time.time()
    for i in range(n):
        c.js(f"EDEN.sim({1/FPS},[])")
        r = c.call("Page.captureScreenshot", format="jpeg", quality=93)
        (frames / f"{i:05d}.jpg").write_bytes(base64.b64decode(r["data"]))
        if i % 150 == 0:
            print(f"frame {i}/{n}  {time.time()-t0:.0f}s  state={c.js('JSON.stringify(EDEN.state().zone)')}", flush=True)
    print("errors:", c.js("EDEN.state().errors"))
finally:
    proc.terminate(); time.sleep(1); shutil.rmtree(prof, ignore_errors=True)

OUT.parent.mkdir(exist_ok=True)
# gentle fade in/out
vf = f"fade=t=in:st=0:d=1.2,fade=t=out:st={SECS-1.5}:d=1.5,format=yuv420p"
subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(frames / "%05d.jpg"),
                "-vf", vf, "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-movflags", "+faststart", str(OUT)], check=True)
shutil.copy(frames / f"{n//2:05d}.jpg", OUT.with_suffix(".mid.jpg"))
shutil.rmtree(frames, ignore_errors=True)
print("wrote", OUT, OUT.stat().st_size)


