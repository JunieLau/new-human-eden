# NEW HUMAN EDEN 新人類伊甸園 · 研究笔记

**我保留并收紧的前提**：一个智能重建生境的速度，比居民学会在其中生活的速度更快。伊甸沿着人走过的路生长，在没人去的地方消解，每晚都把自己重写一遍。所以它美丽、丰盛，但住在里面的人永远建立不起一张稳定的心理地图。进入的代价是你的钥匙：你放弃了拥有“一个不会变的地方”的权利。

下面每篇文献都和 Crossref 记录核对过（题目、作者、年份、DOI）。每篇我都把**研究实际表明的**和**我对 2044 的想象**分开写。这里没有任何一处声称这些论文预言了这个世界。

---

## 1. Tero 等，2010：黏菌网络

- **出处**：Atsushi Tero, Seiji Takagi, Tetsu Saigusa, Kentaro Ito, Dan P. Bebber, Mark D. Fricker, Kenji Yumiki, Ryo Kobayashi, Toshiyuki Nakagaki. *Rules for Biologically Inspired Adaptive Network Design.* Science 327(5964):439–442, 2010. DOI [10.1126/science.1177894](https://doi.org/10.1126/science.1177894)
- **研究发现**：把多头绒泡菌（*Physarum polycephalum*）放在按东京周边城市位置摆放的燕麦片上，它长出的管道网络在成本、运输效率和容错性上都与真实铁路网相当。这种行为来自一条简单的反馈规则：流量大的管道变粗，流量小的管道萎缩。作者把这条规则写成了数学模型。
- **局限**：实验是二维、实验室尺度，节点很少。“相当”取决于选哪些指标。模型优化的是流量，不管意义、记忆、地标这些人的需求。
- **它改变了伊甸的什么**：织机（The Loom）地面的网络就是用 Tero 的流量–传导率规则真算出来的（`teroNetwork()`：78 个节点、迭代 320 次，传导率 D 按 Q^γ/(1+Q^γ) 更新）。存活下来的边成了发光的**脉络**。你自己走路也会贡献流量，所以**身后会长出一条金色肋状轨迹**（测试里走完路线后是 121–125 段）。这就是看得见的那个交互。*想象部分*：一座把这条规则用在人身上的城市，没人走的街真的会消失。

## 2. Werfel、Petersen、Nagpal，2014：白蚁启发的建造机器人

- **出处**：Justin Werfel, Kirstin Petersen, Radhika Nagpal. *Designing Collective Behavior in a Termite-Inspired Robot Construction Team.* Science 343(6172):754–758, 2014. DOI [10.1126/science.1245842](https://doi.org/10.1126/science.1245842)
- **研究发现**：一群简单的攀爬机器人，在没有中央控制的情况下建出了用户指定的三维结构。每台机器人只读取身边的结构（stigmergy，“痕迹协作”：通过环境本身的状态来协调，不靠彼此通信），并遵守事先编译好的局部通行规则。这些规则保证无论有几台机器人、以什么顺序行动，最终都能建出目标形状。
- **局限**：结构很小，用的是特制砖块，速度慢，在实验室里完成。目标形状是事先定好的，系统不会为里面的人做调整。
- **它改变了伊甸的什么**：**Heart 处的重织**。按 E 之后，台地的砖块会消解，再一块一块重新放回去，每块的位置由它的邻居决定，而不是由一张总图决定。世界里一位居民的字幕直接说了这件事：*“没有建造者掌握图纸。每一个只读取身边那一块。”*（No builder holds the plan. Each one only reads the block beside it.）*想象部分*：整座城市每晚都这样建一遍，而且没有任何建筑师可以让人去申诉。

## 3. Reichert、Menges、Correa，2015：随湿度开合的建筑表皮

- **出处**：Steffen Reichert, Achim Menges, David Correa. *Meteorosensitive architecture: Biomimetic building skins based on materially embedded and hygroscopically enabled responsiveness.* Computer-Aided Design 60:50–69, 2015. DOI [10.1016/j.cad.2014.02.010](https://doi.org/10.1016/j.cad.2014.02.010)
- **研究发现**：木皮复合材料做的构件会随湿度变化自己开合，不需要电机、传感器或电源，因为响应能力就写在材料的分层纤维结构里，原理和松果一样。
- **局限**：响应慢，只对湿度起反应，开口小，长期耐久性和疲劳还没有定论。它对人没有任何反应。
- **它改变了伊甸的什么**：**门槛（Threshold）的大门**是一圈花瓣，你走近时会卷曲打开（测试中开合度升到 0.85）。**织机台地上的百叶**也是同一个思路。*想象部分*：我把触发条件改成了“有人靠近”，而不是湿度。这是有意的偏离：这扇门读取的是身体，不是天气。几何上那种花瓣与木皮的层叠来自这篇论文。

## 4. Maguire 等，2000：出租车司机的海马体

- **出处**：Eleanor A. Maguire, David G. Gadian, Ingrid S. Johnsrude, Catriona D. Good, John Ashburner, Richard S. J. Frackowiak, Christopher D. Frith. *Navigation-related structural change in the hippocampi of taxi drivers.* PNAS 97(8):4398–4403, 2000. DOI [10.1073/pnas.070039597](https://doi.org/10.1073/pnas.070039597)
- **研究发现**：持证的伦敦出租车司机，海马体后部比对照组更大，而且体积和开车年限相关。这符合“海马体后部储存空间地图，并会随着大量导航使用而增长”的看法。
- **局限**：这是横断面研究，样本小（16 名男性司机），只能说明相关，不能证明因果。后来 Woollett 和 Maguire 做的纵向研究回应了这一点，但我这里引用的不是那篇。
- **它改变了伊甸的什么**：这篇是整个世界的**情感核心**。学会一座城要花好几年，而且会在物理上改变大脑；一座每晚都重写自己的城市，让这种学习变得不可能。在世界里可以从三处读到：
  - 一位居民：*“三天前到的。还在找他们睡过的那条街。”*（Arrived three days ago. Still looking for the street they slept on.）
  - **档案馆（Archive）**：伊甸丢弃过的每个版本都存在这里，包括你自己的路线（*“抬头看。你的路线已经在档案里了”*，Look up. Your route is already in the archive）
  - **不变的房间（Unchanged Room）**：一间普通的屋子，*“伊甸唯一不被允许改变的房间……没有人住在这里。”*（the only room Eden was never permitted to change… No one lives here.）

  *想象部分*：人们会用稳定的地图去换丰盛，这是我的设定，不是研究结论。

## 5. Turing，1952：反应–扩散

- **出处**：Alan M. Turing. *The chemical basis of morphogenesis.* Philosophical Transactions of the Royal Society B 237(641):37–72, 1952. DOI [10.1098/rstb.1952.0012](https://doi.org/10.1098/rstb.1952.0012)
- **研究发现**：两种以不同速率反应和扩散的化学物质，可以把一个几乎均匀的状态变成稳定的空间图案，比如斑点和条纹，不需要任何模板。
- **局限**：这篇纯属理论。在真实生物里证实它花了几十年，很多图案至今仍有争议。我实际运行的方程是后来的 Gray–Scott 类变体，不是 Turing 原本那套方程。
- **它改变了伊甸的什么**：**整个世界的表皮**（台地、花瓣、大门上的迷宫纹，以及档案馆里那些全息“幽灵草稿”）都是加载时（“GROWING THE SKIN…”）在 GPU 上用反应–扩散模拟实时算出来的，没有一张手绘贴图。它也是串起三个场所的那个反复出现的母题：同一种迷宫线条，在地上是装饰，在地下是被丢弃的全息影像。

---

## 三个场所的剪影、光和尺度从哪来

| 场所 | 剪影 | 光 | 尺度 | 来自 |
|---|---|---|---|---|
| **1 · 门槛**（抵达的理由） | 角状尖塔、花瓣门、散落钥匙的地面 | 温暖的黄昏，太阳低悬在门后 | 纪念碑式，人显得很小 | Reichert（大门）、Maguire（留下的钥匙） |
| **2 · 织机**（人如何生活与工作） | 一圈台地环绕扭转的螺旋塔 | 金色脉络和灯，热闹 | 拥挤，中等尺度 | Tero（脉络 + 你的轨迹）、Werfel（重织） |
| **3 · 档案馆 + 不变的房间**（揭示） | 巨大的黑色圆筒装满全息草稿，一座小小的人字顶屋 | 冷蓝，一扇亮着的窗 | 巨大的虚空 → 家常的小屋 | Maguire（丢失的地图）、Turing（幽灵图案） |

安静空间就是那间不变的房间。经历了前面所有繁复，它是故意留白的。
