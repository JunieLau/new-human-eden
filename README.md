# NEW HUMAN EDEN 新人類伊甸園

## 2.0　The price of keeping a room

[**Play 2.0 in English**](https://junielau.com/new-human-eden/v2/?lang=en)　·　[**进入 2.0 中文版**](https://junielau.com/new-human-eden/v2/?lang=zh)　·　[Offline HTML](v2/index.html)

In 2044, Eden moves the streets every hour. A weaver can hold one room still in exchange for a memory of home. Follow the gold thread from the red chair. At the suspended spindle, look sideways as you pay.

2044 年，伊甸每小时重排一次街道。想留下一间不动的房，你得交出一段家的记忆。顺着母亲红椅下的金线走，到纺锤前按 **E**。走进复制之屋后，还可以继续往前。

![The Molting Gate](v2/screenshots/01-Molting-Gate.png)

[The Silk Exchange](v2/screenshots/02-Silk-Exchange.png)　·　[The House of Copies](v2/screenshots/03-House-of-Copies.png)　·　[Controls and testing](v2/README.md)

### Research 2.0

- [Six primary sources](v2/RESEARCH_2.0.md) · [六项研究与游戏内观察位置](v2/RESEARCH_2.0.zh.md)
- [Evidence check and corrections for 1.0](v2/VERIFY_1.0.md) · [旧版五项来源核查与勘误](v2/VERIFY_1.0.zh.md)

### 1.0　The original red-chair edition

[Play 1.0](https://junielau.com/new-human-eden/v1/) · [Offline HTML](v1/index.html) · [Original notes](v1/Research.md) · [Original screenshots](v1/screenshots/)

This is the archived 93-second-tour edition that 2.0 builds on. Its files are unchanged. The earlier Salt Threshold prototype and its documentation are preserved below at their existing addresses.

---

## Original website　Salt Threshold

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
