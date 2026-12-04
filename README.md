# NEW HUMAN EDEN 新人類伊甸園

**▶ Play in your browser:** https://junielau.com/new-human-eden/

A walkable 3D world set in 2044: a habitat that rebuilds itself faster than its residents can learn it. Research notes: [English](RESEARCH_NOTES.md) · [中文](RESEARCH_NOTES.zh.md)

![Threshold](screenshots/1_threshold_arrival.png)
![The Loom](screenshots/2_the_loom.png)
![The Archive](screenshots/3_the_archive.png)

Open `index.html` in Chrome or Edge, either by double-clicking it or from any static server. It's one self-contained file with raw WebGL2 and no libraries. Add `?hq` to the URL to render at 1.5× resolution if your GPU can handle it.

**Controls:** WASD move · mouse look (click to capture) · Shift run · Space jump/up · C down · F walk⇄fly · E interact · T cinematic tour · R restart · 1/2/3 jump to place · M sound · H hide HUD

**Route:** Threshold (leave your key, the gate opens as you approach) → through the throat → the Loom (your trail grows behind you; walk up to the Heart and press E to trigger the reweave) → the sealed well opens → drop into the Archive → the Unchanged Room → the lift brings you back up.

**Tests:** run `python tools/walkthrough_test.py`. It drives headless Chrome through the whole route over the DevTools protocol (17 checks), and `tools/shots.py` re-captures the screenshots.

See `RESEARCH_NOTES.md` for the sources and which design decision each one drove.
