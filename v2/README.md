# NEW HUMAN EDEN 2.0　新人類伊甸園

[English](https://junielau.com/new-human-eden/v2/?lang=en)　·　[中文](https://junielau.com/new-human-eden/v2/?lang=zh)　·　[Research 2.0](RESEARCH_2.0.md)　·　[研究与设计](RESEARCH_2.0.zh.md)

Open `index.html` in a WebGL2 desktop browser. The file contains the entire experience, including generated meshes, shaders, sound and user interface. No build step, server, network requests or art downloads are needed to play. The browser version is a spatial prototype for a future MR experience.

直接打开 `index.html` 即可游玩。建议使用开启硬件加速的桌面浏览器。入口、交易所和复制之屋处于同一个三维空间。献出记忆是剧情选择，程序不会读取个人照片、记忆或麦克风。

| Key | Action | 操作 |
| --- | --- | --- |
| WASD · Shift | Walk · hurry | 行走 · 加速 |
| Drag · arrows | Look around | 拖动或方向键环顾 |
| F | Switch between walking and flight | 飞行或落地 |
| Space · Q | Ascend · descend in flight | 飞行时升降 |
| E | Interact where prompted | 根据提示交互 |
| T | Start the 115-second tour from the beginning, or take control during the shot | 从头导览，途中再按可接管 |
| G | Auto → Full detail → Fast | 自动 → 高画质 → 流畅 |
| B · M · H | Language · sound · hide the interface | 语言 · 声音 · 隐藏界面 |
| I · L · Esc | Help · capture pointer · release | 帮助 · 锁定指针 · 释放 |
| R | Restart | 重新开始 |
| 1 · 2 · 3 | Restart at a location. 3 simulates the first exchange. | 跳转并重置进度。3 会模拟已献出记忆 |

On a touchscreen, use the left side to move and the right to look. Sound starts on the first gesture. The tour ends with the choice in the House of Copies. Press E there, wait for the change to finish and walk closer to the lamp.

触屏左侧移动，右侧环顾。第一次操作后开启声音。导览会在复制之屋交回控制。按 E 后等房间展开，再靠近灯下的吊坠。

## Inside the build

- The gate turns on its shafts as you approach. The worker’s breathing band and upper limbs share a motion cycle. When the wall becomes a bridge, the same 26 meshes move into the walkway.
- The chamber has an outer shell and an inner lining. The iris opens onto the same scene you traverse. The chair, cups, height marks, fruit and pendant remain visible from different directions. The tour uses a continuous spline for position, orientation, lens and focus.
- Full detail uses shadow maps, depth-aware focus, haze integrated along viewing rays, a lower-detail planar reflection, ambient occlusion and multisample antialiasing on supported hardware. There are no pre-rendered views. Animation is scripted. The hourly rebuild is a story premise, with the visible rearrangement triggered by the exchange.
- For a slower computer use [Fast](https://junielau.com/new-human-eden/v2/?fast) or cycle **G**. Auto uses reduced geometry and shading during movement on detected software renderers. [Full detail](https://junielau.com/new-human-eden/v2/?hq) is intended for a GPU. Software rendering can be slow, especially at first load and when changing quality. Free flight is bounded and can pass through some ornament. The walking path has simplified collision boundaries.

## Verification

Run `python check_route.py` with Python 3, Playwright and Chromium installed. The optional first argument is an HTTP URL. Set `CHROME` to choose a Chromium executable. The test drives the keyboard and mouse in a browser, steps the simulation at 30 Hz, and renders WebGL checkpoints during the walk and tour. It also checks that all resources are inline. The tool is separate from the game and does not generate any scene content.

The full-detail screenshots are Chromium captures at 1920 × 1080. [01](screenshots/01-Molting-Gate.png) shows the starting position. [02](screenshots/02-Silk-Exchange.png) and [03](screenshots/03-House-of-Copies.png) use tour positions at 41 s and 92.95 s with the interface hidden. The files are unretouched.

[Verification of the five original sources](VERIFY_1.0.md)　·　[旧版五项研究核查](VERIFY_1.0.zh.md)
