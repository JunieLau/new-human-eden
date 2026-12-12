"""Browser regression check for Eden 2.0. Run with Python, Playwright and Chromium.
Optional first argument is the HTTP URL to test. The default loads index.html
offline. Render checkpoints use the actual WebGL passes. Tour and walk intervals
advance the simulation at 30 Hz independently of host GPU speed.
"""
from pathlib import Path
import os, shutil, sys
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True, executable_path=os.getenv("CHROME") or shutil.which("chromium"),
             args=["--enable-unsafe-swiftshader", "--use-angle=swiftshader", "--disable-dev-shm-usage"])
        page = browser.new_page(viewport={"width": 800, "height": 450}, locale="en")
        errors, requests = [], []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("request", lambda req: requests.append(req.url))
        pause = "window.requestAnimationFrame=f=>{window.frameCallback=f}"
        if len(sys.argv)>1:
            page.add_init_script(pause)
            page.goto(sys.argv[1], wait_until="load")
        else:
            page.evaluate(pause)
            page.set_content(Path(__file__).with_name("index.html").read_text(encoding="utf-8"))
        ev = page.evaluate
        key = page.keyboard.press
        assert not errors, errors
        assert ev("typeof frameCallback==='function' && gl instanceof WebGL2RenderingContext")
        print("Renderer", ev("gpuInfo&&gl.getParameter(gpuInfo.UNMASKED_RENDERER_WEBGL)"), flush=True)
        def sim(seconds, draw=False):
            ev("""([steps,show])=>{
              for(let i=0;i<steps;i++){advance(1/30);adapt()}
              if(show){
                draw();
                gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(4));
              }
            }""",[int(round(seconds*30)),draw])
            assert ev("gl.getError()===gl.NO_ERROR && !gl.isContextLost()")
            assert not errors, errors
        def hold(code, seconds, draw=False):
            page.keyboard.down(code)
            sim(seconds,draw)
            page.keyboard.up(code)
        def check(name, condition):
            state = ev('[eye.map(q=>+q.toFixed(2)),openAmount,recall,tourTime,$("place").textContent,$("action").textContent]')
            assert ev(condition), (name, state)
            print("OK", name, state, flush=True)

        sim(.1,True)
        check("Arrival", "eye[2]===43 && !pledged && $('offer').hidden")
        key('e')
        hold("w",10,True)
        check("Exchange", "eye[2]>7 && eye[2]<9 && !pledged")
        hold('w',5,True)
        check("Spindle stops walker", "nearHeart() && eye[2]>-1 && !$('offer').hidden")
        key('e')
        hold('w',3.5,True)
        check("Half bridge", "pledged && openAmount>.48 && openAmount<.55 && eye[2]>-10")
        sim(3.6,True)
        check("Crossing", "openAmount===1")
        hold('w',7.4,True)
        check("Beyond iris", "eye[2]<-25 && !recalled")
        hold('w',5,True)
        check("Memory", "nearRoom() && !$('offer').hidden && !recalled")
        key('e')
        sim(6.5,True)
        check("Room", "recalled && recall===1 && !returned")
        hold("w",1.6,True)
        check("Locket", "nearPendant() && !$('offer').hidden")
        key('e')
        sim(2.9,True)
        check("Outside", "returned && eye[2]>37 && openAmount===1 && !liftTime")
        key('r')
        key('f')
        hold('Space',1.25,True)
        check("Flight", "flying && eye[1]>8")
        hold('q',.6)
        check("Descent", "eye[1]<7")
        key('f')
        check("Land", "!flying && eye[1]===1.62")
        page.mouse.move(392,259)
        page.mouse.down()
        page.mouse.move(537,279,steps=7)
        page.mouse.up()
        check("Look", "Math.abs(yaw)>.35")
        key("r")
        key("t")
        sim(8.0)
        key("Escape")
        check("Tour handover","tourTime<0 && flying")
        key("r")
        key("t")
        for t in (6,10,10,7,8,15,9.2,4,3,6,8,7,7,8,7):
            sim(t,True)
        check("Tour complete","tourTime<0 && !flying && nearRoom() && openAmount===1 && !recalled && !$('offer').hidden")
        key("e")
        sim(6.6)
        check("Player choice after tour","recall===1 && !returned")
        key("h")
        check("Hide HUD","hidden")
        key("b")
        key("2")
        check("Chinese shortcut","zh && eye[2]===9.84 && !pledged && !hidden")
        key("3")
        check("House shortcut","pledged && openAmount===1 && eye[2]<-30")
        key("r")
        sim(.6, True)
        check("Reset","!flying && !pledged && !recalled && !returned && openAmount===0 && recall===0 && eye[2]===43 && !hidden && yaw===0")
        assert len(requests) <= (1 if len(sys.argv)>1 else 0), requests
        assert not errors, errors
        print("Complete. Network requests",requests,flush=True)
        browser.close()
if __name__=="__main__":
    run()
