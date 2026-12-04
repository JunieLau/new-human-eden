"""Run the cinematic tour and count NaN/Inf pixels in the HDR buffer + black blocks in the final frame."""
import sys, time, json, subprocess, tempfile, shutil, urllib.request, os
sys.path.insert(0, os.path.dirname(__file__))
from walkthrough_test import CDP, HTML, CHROME, PORT
import pathlib
if os.environ.get("EDEN_HTML"): HTML = pathlib.Path(os.environ["EDEN_HTML"])
T0 = float(os.environ.get("T0","0")); T1 = float(os.environ.get("T1","126"))

PROBE = r"""(()=>{render();const w=RT.w||cv.width,h=RT.h||cv.height;gl.bindFramebuffer(gl.FRAMEBUFFER,RT.fb[0]);
let bad=0,big=0;const buf=new Float32Array(cv.width*cv.height*4);gl.readPixels(0,0,cv.width,cv.height,gl.RGBA,gl.FLOAT,buf);
let x0=1e9,y0=1e9,x1=-1,y1=-1,grn=0;for(let i=0;i<buf.length;i++){if((i&3)===3)continue;const v=buf[i];if(!isFinite(v)){bad++;const px=(i>>2)%cv.width,py=Math.floor((i>>2)/cv.width);x0=Math.min(x0,px);x1=Math.max(x1,px);y0=Math.min(y0,py);y1=Math.max(y1,py);}else if(v>6e4)big++;if((i&3)===1&&v>8.5&&v<9.5&&buf[i-1]<0.5)grn++;}
gl.bindFramebuffer(gl.FRAMEBUFFER,null);
const px=new Uint8Array(cv.width*cv.height*4);gl.readPixels(0,0,cv.width,cv.height,gl.RGBA,gl.UNSIGNED_BYTE,px);
let blk=0;for(let i=0;i<px.length;i+=4)if(px[i]+px[i+1]+px[i+2]===0)blk++;
return JSON.stringify({bad,big,grn,bb:[x0,y0,x1,y1],black:blk,err:gl.getError()});})()"""

prof = tempfile.mkdtemp()
proc = subprocess.Popen([CHROME, "--headless=new", f"--remote-debugging-port={PORT}", f"--user-data-dir={prof}", "--window-size=1280,720", "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(60):
        try:
            pages = [t for t in json.loads(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json").read()) if t["type"] == "page"]
            if pages: break
        except Exception: pass
        time.sleep(0.5)
    c = CDP(pages[0]["webSocketDebuggerUrl"]); c.call("Runtime.enable"); c.call("Page.enable")
    c.call("Emulation.setDeviceMetricsOverride", width=1280, height=720, deviceScaleFactor=1, mobile=False)
    c.call("Page.navigate", url=HTML.as_uri() + "?autostart")
    for _ in range(120):
        try:
            if c.js("window.EDEN && EDEN.ready"): break
        except Exception: pass
        time.sleep(0.5)
    c.js("EDEN.manual(true); EDEN.fade(1); EDEN.tour()")
    t = 0
    if T0>0: c.js(f"EDEN.sim({T0},[])"); t = T0
    shots = sys.argv[1:] and [float(x) for x in sys.argv[1:]] or []
    while t < T1:
        c.js("EDEN.sim(1,[])"); t += 1
        r = json.loads(c.js(PROBE))
        flag = " <<<" if r["bad"] or r["big"] else ""
        print(f"t={t:5.1f} {r}{flag}")
        if flag or t in shots:
            c.shot(f"tour_{int(t)}.png")
    print("errors:", c.js("EDEN.state().errors"))
finally:
    proc.terminate(); time.sleep(1); shutil.rmtree(prof, ignore_errors=True)


