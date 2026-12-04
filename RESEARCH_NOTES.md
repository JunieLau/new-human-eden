# NEW HUMAN EDEN — research notes

**Premise I kept, slightly sharpened:** an intelligence rebuilds the habitat faster than the residents can learn it. Eden grows along the paths people walk and dissolves where nobody goes, and it rewrites itself every night. That makes it beautiful and lush, and it means nobody inside can ever build a stable mental map. The price of entry is your key: you give up the right to a place that stays put.

Every source below was checked against its Crossref record (title, authors, year, DOI). For each one I've separated **what the research actually shows** from **what I imagined for 2044**. Nothing here claims the papers predict this world.

---

## 1. Tero et al. 2010: slime-mould networks

- **Citation:** Atsushi Tero, Seiji Takagi, Tetsu Saigusa, Kentaro Ito, Dan P. Bebber, Mark D. Fricker, Kenji Yumiki, Ryo Kobayashi, Toshiyuki Nakagaki. *Rules for Biologically Inspired Adaptive Network Design.* Science 327(5964):439–442, 2010. DOI [10.1126/science.1177894](https://doi.org/10.1126/science.1177894)
- **Finding:** *Physarum polycephalum* was placed on oat flakes arranged like the cities around Tokyo. It grew a tube network whose cost, transport efficiency and fault tolerance were comparable to the real rail network. The behaviour comes from a simple feedback rule: a tube carrying more flux thickens, and a tube carrying little flux withers. The authors turned that rule into a mathematical model.
- **Limits:** The experiment is 2D and lab-scale with a handful of nodes. "Comparable" depends on which metrics you pick. The model optimises for flow, not for human needs like meaning, memory or landmarks.
- **What it changed in Eden:** The Loom's floor network is computed with the Tero flux–conductivity rule (`teroNetwork()`: 78 nodes, 320 iterations, conductivity D updated by Q^γ/(1+Q^γ)). Edges that survive become the glowing **veins**. Your own walking adds flux, so a **gold rib trail grows behind you** (the test measured 121–125 segments after the route). That's the interaction you can see. *Imagination:* a city that applies this rule to people, so unwalked streets literally disappear.

## 2. Werfel, Petersen & Nagpal 2014: termite-inspired robot builders

- **Citation:** Justin Werfel, Kirstin Petersen, Radhika Nagpal. *Designing Collective Behavior in a Termite-Inspired Robot Construction Team.* Science 343(6172):754–758, 2014. DOI [10.1126/science.1245842](https://doi.org/10.1126/science.1245842)
- **Finding:** Simple climbing robots built user-specified 3D structures with no central controller. Each one only read the structure next to it (stigmergy) and followed compiled local traffic rules. Those rules guarantee the target shape gets built no matter how many robots there are or what order they act in.
- **Limits:** The structures were small, built from purpose-made bricks, slow, and made in a lab. The target was fixed in advance, so the system didn't adapt to occupants.
- **What it changed in Eden:** The **reweave at the Heart**. When you press E, the terrace blocks dissolve and re-place themselves one by one, with each block placed according to its neighbours instead of a master plan. A resident's caption says so in-world: *"No builder holds the plan. Each one only reads the block beside it."* *Imagination:* a whole city built that way, every night, with no architect anyone could appeal to.

## 3. Reichert, Menges & Correa 2015: humidity-driven building skins

- **Citation:** Steffen Reichert, Achim Menges, David Correa. *Meteorosensitive architecture: Biomimetic building skins based on materially embedded and hygroscopically enabled responsiveness.* Computer-Aided Design 60:50–69, 2015. DOI [10.1016/j.cad.2014.02.010](https://doi.org/10.1016/j.cad.2014.02.010)
- **Finding:** Wood-veneer composite elements open and close in response to changes in humidity. They need no motors, sensors or power, because the responsiveness is built into the material's layered fibre structure, like a pine cone.
- **Limits:** The response is slow, the elements only respond to humidity, the apertures are small, and long-term durability and fatigue are open questions. Nothing here responds to people.
- **What it changed in Eden:** The **Threshold gate** is a ring of petals that curls open as you approach (gate openness rose to 0.85 in the test). The **louvers on the Loom terraces** are the same idea. *Imagination:* I made the trigger your presence, not humidity. That's a deliberate departure: the gate reads bodies, not weather. The petal and veneer layering in the geometry comes from the paper.

## 4. Maguire et al. 2000: taxi drivers' hippocampi

- **Citation:** Eleanor A. Maguire, David G. Gadian, Ingrid S. Johnsrude, Catriona D. Good, John Ashburner, Richard S. J. Frackowiak, Christopher D. Frith. *Navigation-related structural change in the hippocampi of taxi drivers.* PNAS 97(8):4398–4403, 2000. DOI [10.1073/pnas.070039597](https://doi.org/10.1073/pnas.070039597)
- **Finding:** Licensed London taxi drivers had larger posterior hippocampi than controls, and the volume correlated with years spent driving. That fits the idea that the posterior hippocampus stores a spatial map and can grow with heavy navigational use.
- **Limits:** It's cross-sectional with a small sample (16 male drivers). It shows correlation, not proof of cause. Later longitudinal work by Woollett & Maguire addressed this, but that's not what I'm citing here.
- **What it changed in Eden:** This paper is the **emotional core** of the world. Learning a city takes years and physically changes the brain. A city that rewrites itself nightly makes that kind of learning impossible. You can read it in three places:
  - a resident: *"Arrived three days ago. Still looking for the street they slept on."*
  - the **Archive**, where every discarded version of Eden is kept, including your own route (*"Look up. Your route is already in the archive"*)
  - the **Unchanged Room**, a plain ordinary room, *"the only room Eden was never permitted to change… No one lives here."*

  *Imagination:* the claim that people would give up stable maps in exchange for abundance.

## 5. Turing 1952: reaction–diffusion

- **Citation:** Alan M. Turing. *The chemical basis of morphogenesis.* Philosophical Transactions of the Royal Society B 237(641):37–72, 1952. DOI [10.1098/rstb.1952.0012](https://doi.org/10.1098/rstb.1952.0012)
- **Finding:** Two chemicals that react and diffuse at different rates can turn an almost uniform state into stable spatial patterns like spots and stripes, without any template.
- **Limits:** The paper is purely theoretical. Confirming it in real organisms took decades and is still debated for many patterns. The equations I run are a later Gray–Scott-type variant, not Turing's exact system.
- **What it changed in Eden:** The **skin of the whole world** (the labyrinth patterns on terraces, petals, the gate and the hologram "ghost drafts" in the Archive) is computed live on the GPU at load ("GROWING THE SKIN…") by a reaction–diffusion simulation. No texture is painted by hand. It's the recurring motif that ties the three places together: the same labyrinth line appears as ornament above ground and as discarded hologram below.

---

## Where each place gets its silhouette, light and scale

| Place | Silhouette | Light | Scale | Driven by |
|---|---|---|---|---|
| **1 · Threshold** (reason to arrive) | horned spires, petal gate, key-strewn ground | warm dusk, sun low behind the gate | monumental, you are small | Reichert (gate), Maguire (the keys left behind) |
| **2 · The Loom** (how people live and work) | ring of terraces around a twisted helix | gold veins and lamps, busy | crowded, middle scale | Tero (veins + your trail), Werfel (reweave) |
| **3 · The Archive + Unchanged Room** (reveal) | vast dark drum of hologram drafts, a tiny gabled house | cold blue, one lit window | huge void → domestic room | Maguire (lost maps), Turing (ghost patterns) |

The quiet space is the Unchanged Room. It's deliberately bare after all that ornament.
