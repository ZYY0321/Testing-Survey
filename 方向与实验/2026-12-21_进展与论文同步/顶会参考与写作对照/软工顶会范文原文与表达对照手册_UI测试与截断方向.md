# 软工顶会范文原文与表达对照手册（UI 显示缺陷 / 主动交互核验 / 可执行基准）

> **用途**：给你做“软工顶会语感速成 + 照镜子体检”。本文收录 **12 篇最贴近我们课题的真实已发表软工顶会论文**（ICSE / FSE / ISSTA / ASE / IEEE TSE，2020–2026），所有英文原文摘录均来自公开摘要／官方论文页核实文本，绝不编造。你可以直接对照它们的英文原句、中文直译和我们当前草稿，一眼看出**哪些地方已经像顶会、哪些地方还有差距**。

---

## 一、12 篇最贴近我们的软工顶会全景地图（按与我们的亲缘关系分 4 组）

| 组别 | 论文与顶会年份 | 核心做什么 | 跟我们最像的地方（学哪一招） |
|---|---|---|---|
| **A. UI 显示缺陷实证与检测** | **OwlEyes**（ASE '20） | 众测显示缺陷实证 + CNN 截图检测 + Grad-CAM 定位 + 真实 App 报 bug | 学它的**三段式证据链**：真实问题调研 → 数据与方法 → 真实开源 App 报 bug 并统计 `confirmed or fixed`。 |
| | **dVermin**（ASE '22） | 字体/显示缩放引发的截断与重叠检测（双态 View Tree 对比） | 学它如何把**“同一页在两种显示配置下的差异”**讲成清晰问题，并老实把滚动容器/`ellipsize` 写进 bad case。 |
| | **SUDFinder**（IEEE TSE '26） | 系统设置（字号/语言/主题）引发的 UI 显示缺陷：308 条实证 + XML 注入渲染 + 滚动收集组件 + F-Droid 报 bug | **跟我们最贴近的 2026 顶刊范文之一**：明确指出单图 MLLM 精确率很低（0.09–0.21），先做实证分类再定规则/测试机制，并分开报“工具报告 129 / 真问题 98 / 开发者确认 67 / 修复 37”。 |
| | **VisionDroid / Trident**（TSE '25 / ICSE '26 JF） | MLLM 视觉驱动的非崩溃功能与单页显示缺陷检测 | 学它怎么写**“程序没崩溃、但界面显示/行为错了（non-crash bugs）”**这一经典软工动机。 |
| **B. 主动交互取证与跨状态视觉核验** | **ReFLAIR**（FSE '26） | 响应式网页重排缺失检测：发现可疑缺失后主动滚动/展开寻找反证 | 学它如何界定**“合法隐藏/滚动露边 vs 真正缺失”**，以及如何坦诚承认吸附滚动、轮播、展开预算耗尽这些边界失效。 |
| | **TouchAlign**（FSE '26 Industry） | *What You See Is Not What You Tap*：检测控件可见框与真实可点击区错位 | 学它的**标题感与问题定义**：用“视觉看到的边界 ≠ 真实交互响应边界”立题，用主动方向探测拿交互证据。 |
| | **A11yNavigator**（ASE '25） | 模拟真实读屏快捷键操作，检测“静态树合法但实际不可达/不可激活”的动态障碍 | 学它如何一句话打穿静态分析：**“静态规则只看标签/属性，捕不到交互后到底能不能到达”**。 |
| | **ChromaEyes**（ISSTA '26）& **XBIDetective**（ICSE-SEIP '26） | 明暗模式不一致检测 / 跨浏览器视觉差异与动态广告干扰过滤 | 学它们如何解释**“为什么不能直接做像素差分”**（正常切模式/动态轮播本来就会让像素变化，必须先排除正常变化）。 |
| **C. 可执行 UI 基准与 Agent 评测实证** | **DroidFixBench**（ISSTA '26） | 可执行 Android UI 缺陷修复基准：50 个真实 bug + 46 个源码变异合成 bug | **我们 ISSTA 2027 定位最对标的范文**：真实 bug 与源码注入合成 bug **严格分开报**，明确把“可构建、可复现、带测试”的基准与失败归因做成核心贡献。 |
| | **Are Autonomous Web Agents Good Testers? / PinATA**（ISSTA '25） | 评测自主 Web Agent 能不能当测试员，提出失败步骤对齐指标 `TruAcc` | **我们收口测自主 Agent 基线最该学的范文**：绝不只看最终 pass/fail，专门拆出“碰巧蒙对 vs 真正按正确步骤与证据判对（TruAcc）”。 |
| | **Who's to Blame?**（ASE '25） | 真实 Web GUI 测试失效归因（区分脚本定位器、应用改动、框架、弹窗干扰） | 学它的**多维失败归因写法**：把“操作/工具失败”和“产品真缺陷”拆开归因，绝不混为一谈。 |
| **D. 鸿蒙生态测试底座** | **HapTest**（FSE '25 Industry） | OpenHarmony / ArkTS 可扩展动态分析与 GUI 测试框架 | 用来背书**“Android 执行/控件树机制不能直接搬到 OpenHarmony/ArkUI”**的平台背景（不用自己硬吹鸿蒙生态）。 |

---

## 二、6 篇核心顶会的「真实英文原文 + 中文直译 + 逐句学法」

> 下方英文均来自已核实的官方摘要或原文片段。重点不是背单词，而是看软工顶会**每句话的功能、克制程度和数字口径**。

### 范文 1：OwlEyes（ASE '20）—— 怎么用 3 段摘要讲完“背景 → 实证 → 方法 → 真实报 bug”

**核实英文原文（Abstract）：**
> "Graphical User Interface (GUI) provides a visual bridge between a software application and end users, through which they can interact with each other. ... According to our pilot study of crowdtesting bug reports, display issues such as text overlap, blurred screen, missing image always occur during GUI rendering on different devices due to the software or hardware compatibility. They negatively influence the app usability, resulting in poor user experience.
> To detect these issues, we propose a novel approach, OwlEye, based on deep learning for modelling visual information of the GUI screenshot. ... We manually construct a large-scale labelled dataset with 4,470 GUI screenshots with UI display issues and develop a heuristics-based data augmentation method for boosting the performance of our OwlEye.
> The evaluation demonstrates that our OwlEye can achieve 85% precision and 84% recall in detecting UI display issues, and 90% accuracy in localizing these issues. We also evaluate OwlEye with popular Android apps on Google Play and F-droid, and successfully uncover 57 previously-undetected UI display issues with 26 of them being confirmed or fixed so far."

**中文直译：**
> 图形用户界面（GUI）为软件应用与终端用户之间提供了交互的视觉桥梁……根据我们对众测缺陷报告的先导调研，由于软硬件兼容性问题，诸如文字重叠、画面模糊、图片缺失等显示缺陷常在不同设备的 GUI 渲染过程中出现。它们会对应用可用性产生负面影响，导致糟糕的用户体验。
> 为检测这些问题，我们提出了一种基于深度学习建模 GUI 截图视觉信息的方法 OwlEye……我们人工构建了一个包含 4,470 张带 UI 显示缺陷截图的大规模标注数据集，并开发了一种基于启发式规则的数据增强方法来提升 OwlEye 的性能。
> 评测表明，OwlEye 在 UI 显示缺陷检测上取得了 85% 的精确率和 84% 的召回率，在缺陷定位上达到 90% 的准确率。我们还将 OwlEye 应用于 Google Play 和 F-Droid 上的热门 Android 应用，成功发现了 57 个此前未被发现的 UI 显示缺陷，截至目前其中 26 个已获开发者确认或修复。

**逐句学法（直接照着检视自己）：**
- **学第 1 招（背景极其朴素，绝不造长难词）**：直接写 `text overlap, blurred screen, missing image`，绝不写“多模态自适应界面异常谱系”。
- **学第 2 招（先导调研口径克制）**：写 `According to our pilot study of crowdtesting bug reports`，绝不把众测/商业问题单吹成“全行业真实发生率”。
- **学第 3 招（受控实验和真实 App 彻底分成两句话）**：前一句报标注集上的 P/R，后一句单独报真实 App 上的 `57 previously-undetected ... with 26 of them being confirmed or fixed so far`，两套分母永不混算。

---

### 范文 2：SUDFinder（IEEE TSE '26）—— 怎么写“现有方法漏报原因 + 实证归纳 + 真实报 bug”

**核实英文原文（Abstract）：**
> "Android provides a wide range of system settings that allow users to control the runtime behaviors of apps, such as screen rotation and UI display. However, setting-related bugs occur when developers do not fully align their apps with the extensive range of system settings that users can define. These bugs can commonly affect apps' UI, causing setting-related UI display (SUD) bugs that negatively impact user experience. While existing research has explored automated detection of SUD bugs, these approaches often suffer from false negatives. This limitation stems from an incomplete understanding of how app components should adapt UI elements to diverse system settings. To address this gap, we conducted an empirical study to identify common patterns of unexpected setting adaptations that result in SUD bugs. These patterns then served as the test oracle for our proposed automated tool, SUDFinder. To ensure the test coverage, SUDFinder injects a test activity to visually render the XML configuration files of each UI page. We evaluated SUDFinder on 29 popular, open-source apps on F-Droid and found that it effectively identifies 98 previously unknown SUD bugs, achieving a precision of 0.76. So far, 67 have been confirmed and 37 have been fixed by the app developers."

**中文直译：**
> Android 提供了大量系统设置，允许用户控制应用的运行时行为，例如屏幕旋转与 UI 显示。然而，当开发者未能让应用充分适配用户可配置的各类系统设置时，就会发生设置相关缺陷。这类缺陷常影响应用界面，引发设置相关 UI 显示（SUD）缺陷，损害用户体验。尽管已有研究探索了 SUD 缺陷的自动检测，这些方法往往存在漏报；这一局限源于对应用组件应如何适配多样化系统设置缺乏完整理解。为填补这一空白，我们开展了一项实证研究，识别出导致 SUD 缺陷的常见异常适配模式，并将这些模式作为我们自动化工具 SUDFinder 的测试预言（test oracle）。为保证测试覆盖，SUDFinder 注入一个测试 Activity 以直接可视化渲染每个 UI 页面的 XML 配置文件。我们在 F-Droid 上 29 款热门开源应用上评估了 SUDFinder，发现它有效识别出 98 个此前未知的 SUD 缺陷，精确率达 0.76；截至目前，已有 67 个获开发者确认、37 个获修复。

**逐句学法：**
- **学第 1 招（问题归因直击本质，不骂基线）**：不说“现有 SOTA 全都彻底失败”，而是克制地说 `While existing research has explored ..., these approaches often suffer from false negatives. This limitation stems from ...`。
- **学第 2 招（实证 → 方法的顺滑衔接）**：`To address this gap, we conducted an empirical study to identify ... These patterns then served as ...`——实证不是单独挂在前面凑字数，而是直接长出后面的基准/检测设计。
- **学第 3 招（野外结果只报精确率 + 确认数，不硬算召回率）**：真实开源 App 没有全量真值，所以它只报 `98 previously unknown ... achieving a precision of 0.76` 和 `67 confirmed / 37 fixed`，非常诚实。

---

### 范文 3：DroidFixBench（ISSTA '26）—— 怎么写“真实样本 + 源码变异合成样本”的双轨可执行基准

**核实英文原文（Abstract）：**
> "Bugs in UI-centric programs carry with them unique challenges, including (i) the need to reason across interconnected subroutines that connect presentation and program logic, (ii) event-driven programming paradigms, and (iii) the need to reason about program state through cues in the UI. In this paper, we investigate the effectiveness of existing APR techniques when applied to fix bugs in UI code. To carry out this study, we derive a novel benchmark, called DroidFixBench (Defects for Android Apps), that includes 50 real bugs systematically mined from issue reports of popular open source Android applications, and 46 synthetic bugs (injected using an Android-specific mutation tool). This mix of simpler, synthetic bugs and more complex real bugs helps us to assess the range of capability of APR tools on bugs of different [complexity]."

**中文直译：**
> 以 UI 为中心的程序中的缺陷带有独特挑战，包括：（i）需要跨连接展示层与程序逻辑的关联子程序进行推理；（ii）事件驱动的编程范式；（iii）需要通过界面线索推理程序状态。本文研究现有自动程序修复（APR）技术在修复 UI 代码缺陷时的有效性。为此，我们构建了一个新的基准 DroidFixBench，包含从热门开源 Android 应用的问题报告中系统挖掘的 50 个真实缺陷，以及 46 个合成缺陷（使用面向 Android 的变异工具注入）。这种较简单合成缺陷与较复杂真实缺陷的组合，有助于我们在不同复杂度的缺陷上评估工具的能力范围。

**逐句学法（直接拯救我们被问过无数次的“为什么既要真实 App 又要源码注入”）**：
- **看它怎么理直气壮地解释“源码注入”**：它完全不遮遮掩掩，直接写明 `50 real bugs ... and 46 synthetic bugs (injected using ...)`，并一句话讲清两类样本的分工：**合成样本可控、用于测不同机制下的能力边界；真实样本复杂、用于测真实世界落地**——而且结果里把两批分开报（OpenHands 合成 39/46 vs 真实 6/50），**一点都不丢人，反而显得极度严谨！**
- **看它的动词有多克制**：`we investigate the effectiveness of ...`、`To carry out this study, we derive a novel benchmark ...`——完全没有“全面攻克”“范式跃迁”这种 AI 味大词。

---

### 范文 4：A11yNavigator（ASE '25）—— 怎么一句话把“静态规则为什么不够、必须动态交互”讲透

**核实英文原文（Abstract）：**
> "However, these tools primarily rely on static rule-based analysis and are largely limited to detecting labeling errors relevant to screen reader users. They fail to capture dynamic accessibility issues—specifically, whether user interface (UI) elements can be located and activated using a screen reader, which is essential for accessing core webpage functionality.
> To address this gap, we present A11YNAVIGATOR, an automated accessibility testing tool that simulates screen reader navigation to detect UI elements that cannot be either (1) located or (2) activated via the screen reader."

**中文直译：**
> 然而，这些工具主要依赖静态规则分析，很大程度上局限于检测与读屏用户相关的标签错误。它们无法捕获动态可访问性问题——具体而言，即界面元素能否通过读屏器被定位和激活，而这对于访问核心网页功能至关重要。
> 为填补这一空白，我们提出 A11YNAVIGATOR，一种模拟读屏导航的自动化可访问性测试工具，用于检测读屏器无法（1）定位或（2）激活的 UI 元素。

**逐句学法**：
- **学它的“静态盲区一句话定性”**：先肯定静态工具能做什么（`largely limited to detecting ...`），再用破折号精准点出动态交互才能回答的那个核心问题（`—specifically, whether UI elements can be ...`）。
- 对应到我们论文，完全可以直接学这种句式：*Static inspection can spot missing pixels or explicit bounds mismatches, yet it cannot establish a dynamic property—specifically, whether a user interaction such as swiping or waiting actually reveals the missing content.*（静态检查能发现像素残缺或显式边界差，却无法确立一项动态性质——具体而言，即滑动或等待等用户交互是否真的能把缺失内容露出来。）

---

### 范文 5：XBIDetective（ICSE-SEIP '26）—— 怎么老老实实写“VLM 有用，但动态内容会制造误报”

**核实英文原文（Abstract）：**
> "Although visual and Document Object Model (DOM)-based analysis techniques exist for detecting XBIs, they often struggle with dynamic and interactive elements.
> In this study, we discuss our industry experience with using vision language models (VLMs) to identify XBIs. We present the XBIDetective tool which automatically captures screenshots of a website in Mozilla Firefox and Google Chrome, and analyzes them with a VLM for XBIs. We evaluate XBIDetective's performance with an off-the-shelf and a fine-tuned VLM on 1,052 websites. We show that XBIDetective can identify cross-browser discrepancies with 79% accuracy and detect dynamic elements and advertisements with 84% and 85% accuracy, respectively, when using the fine-tuned VLM."

**中文直译：**
> 尽管已有基于视觉和 DOM 的跨浏览器不一致（XBI）检测技术，它们在面对动态和交互元素时往往力不从心。
> 在本研究中，我们讨论了使用视觉语言模型（VLM）识别 XBI 的工业实践经验。我们提出了 XBIDetective 工具，它自动在 Firefox 和 Chrome 中截取网页截图，并用 VLM 分析是否存在 XBI。我们在 1,052 个网站上评测了开箱即用 VLM 与微调 VLM 的表现，结果表明微调 VLM 识别跨浏览器差异的准确率为 79%，识别动态元素与广告的准确率分别为 84% 和 85%。

**逐句学法**：
- **学它的坦诚**：连顶会（ICSE SEIP '26）的最终准确率也就 **79%**（而且还专门拆出开箱即用 42% vs 微调 79%），完全不需要为了显得厉害把数字硬凑到 99% 或藏起弱项。顶会看重的是**你是否讲清了为什么动态元素会让视觉/DOM 失效、以及你的评测是否可复核**。

---

### 范文 6：Are Autonomous Web Agents Good Testers? / PinATA（ISSTA '25）& TouchAlign（FSE '26）—— 怎么给论文起好标题 & 评测 Agent

**核实关键表述与思路：**
- **TouchAlign 标题（FSE '26）**：*"What You See Is Not What You Tap: Detecting Misalignments between Visual and Interactive Boundaries in Mobile Apps"*
  - 中文直译：《所见非所点：检测移动应用中视觉边界与交互边界的错位》
  - **学法**：冒号前用一句大白话点破直觉反差（`What You See Is Not What You Tap`），冒号后用极其标准的软工专业名词界定任务范围（`Detecting Misalignments between Visual and Interactive Boundaries in Mobile Apps`）。这跟我们备选标题 `When Clipping Is Not a Bug: An Executable Benchmark and Empirical Study of Native Mobile UIs` 属于**同一套顶会经典起名法**。
- **PinATA 标题与指标思想（ISSTA '25）**：*"Are Autonomous Web Agents Good Testers?"*
  - 核心思想：只算最终 `pass/fail` 会把“操作出错碰巧判对”当成正确，因此专门定义**过程/依据对齐准确率（TruAcc）**，把“做对了动作 + 给对了理由”和“歪打正着”拆开。
  - **学法**：我们在对比固定框 ReFLAIR 与节点追踪时汇报的“依据忠实准确率（TruAcc：65.8% → 86.8%）”，以及下一步在自主交互 Agent 上拆开“取证失败 vs 判读失败”，**正对 ISSTA 的口味**。

---

## 三、「我们现在的写法 vs 软工顶会」逐项照镜子体检

下面拿我们刚改完的 [2026-12-15_研究进展汇报与论文初稿_GPT_Fable联合版.md](file:///Users/zhangyingying/UX-Agent/docs/汇报/2026-12-15_研究进展汇报与论文初稿_GPT_Fable联合版.md) 和上述 12 篇顶会逐项对照，直说**哪里已经像顶会、哪里还差一口气**：

| 体检维度 | 已经很像软工顶会的地方 | 离顶会还差一口气的地方（12-22 前要补） | 对应参考范文 |
|---|---|---|---|
| **1. 标题与问题定义** | `When Clipping Is Not a Bug` 直观、克制、不吹大词；明确把“折叠屏”界定为观察场景（setting）而非任务本身。 | 正文里“截断（clipping）”和“悬浮栏遮挡（occlusion）”的术语界限已划清，但后面建表和写论文 Section 2 时要始终坚持把遮挡放进“外观相似误报（look-alikes）”，别混进正例。 | TouchAlign (FSE'26)、OwlEyes (ASE'20) |
| **2. 摘要的克制感与节奏** | 英文 Abstract 现在的 5 步节奏（痛点 → 为什么静态不够 → 真实调研+可执行基准 → 关键量化发现 → 核心机制结论）**已经非常像 ISSTA/FSE 论文**，动词克制（`cannot settle` / `no statistically detectable overall difference`），不吹 SOTA。 | 摘要里目前还只有 64 条诊断集的交互数字；等 12-22 独立测试集与自主交互 Agent 跑完后，要把**独立测试集上的主实验数字**换进摘要，64 条只留正文消融。 | DroidFixBench (ISSTA'26)、SUDFinder (TSE'26) |
| **3. 真实样本 vs 合成样本口径** | 已经把“真实应用观察 / 源码注入基准 / 诊断小实验”三套分母彻底拆开，不再把 46.8% 混写成真实世界比例。 | 商业 125 条问题单目前只有初筛分类，需完成抽样人工复核定表；另外开源真机找到的 5 个真实缺陷要尽早提 Issue，像 OwlEyes / dVermin / SUDFinder 一样补上外部开发者反馈列（`reported / confirmed / fixed`）。 | DroidFixBench (ISSTA'26)、OwlEyes (ASE'20)、dVermin (ASE'22) |
| **4. 基线公平性与 Agent 分析** | 刚修正了全图 vs 1:1 裁剪的不公平问题，并辩证拆清了“管线辅助双裁剪终审”和“树可见零调用”的成本分层。 | **目前最大缺口**：还没有跑真正“自主决策滑不滑、往哪滑”的自主 Agent 基线；也没有像 PinATA / Who's to Blame? 那样给出一张完整的“自主 Agent 失败根因分布表”。这是 12-22 前最值钱的实证块。 | PinATA (ISSTA'25)、Who's to Blame? (ASE'25) |
| **5. 论文方法节写法** | 已经砍掉流水账，紧扣前面发现的 2 个机制缺陷来写对应 2 处改动，首尾呼应，符合顶会“问题驱动设计”风格。 | “滚动物理参数（起滑点 × 速率 × 吸附/回弹）”目前还是定性描述，缺少同初态变参数的量化对照小表——补上后，就能像 ReFLAIR / TIMESTUMP 一样把机制难题讲成硬实证。 | ReFLAIR (FSE'26)、TIMESTUMP (ICSE'25) |

---

## 四、一眼识别「AI 腔」vs「软工顶会腔」速查卡

以后你审我们任何一段文字，只要对照这 6 行，3 秒就能看出像不像顶会：

| 常见 AI 腔（立刻划掉） | 软工顶会地道表达（直接照着改） | 出处参考 |
|---|---|---|
| “四条线全面跑通，实现范式级突破” | `We evaluate ... across three complementary settings: ...`（我们在三种互补场景下评测……） | DroidFixBench (ISSTA'26) |
| “针对审稿人关切，我们冻结了基准清单” | `We split the benchmark by app into disjoint development and test sets and evaluate all approaches under a unified scoring script.`（按 App 划分互不相交的开发/测试集，并在统一判分脚本下评测所有方法。） | OwlEyes (ASE'20) / DroidFixBench |
| “现有方法彻底失效，F1 暴跌” | `These approaches often suffer from false positives/negatives when ...`（这些方法在……场景下常出现误报/漏报。） | SUDFinder (TSE'26) / A11yNavigator (ASE'25) |
| “单帧视觉缺的不是提示词，而是灵魂证据！”（美剧/自媒体风） | `Limitations of Static Screenshot Inspection`（静态截图检查的局限性） | 标准 ICSE/ISSTA 小节标题 |
| “125 条问题单证明该缺陷在工业界占比高达 98.4%” | `Among 125 collected commercial issue reports, 98.4% involve foldable or multi-screen display states.`（在收集的 125 条商业问题单中，98.4% 涉及折叠或多屏态——只说样本内占比，不外推全行业。） | OwlEyes (ASE'20) pilot study 口径 |
| “我们的方法全面超越全部基线” | `Tracking the native node accounts for most of the gain; on overall F1, we observe no statistically detectable difference from the tracking-enhanced baseline, while improvements concentrate on ...`（节点追踪贡献了主要提升；总体 F1 与追踪强化基线无统计显著差，增益集中在……） | PinATA (ISSTA'25) / ReFLAIR (FSE'26) 诚实归因 |


---

## 五、软工顶会真正的底层方法论（已按真顶会剔除 AI 过度较真）

> **重要前提（抗 AI 审稿偏见校准）**：前沿大模型（GPT / Claude）审稿时极易犯“学术洁癖症”，动辄要求补做真实已发表顶会根本没做过的零碎实验。以下每一条都经过**真实已发表顶会（OwlEyes ASE'20 / dVermin ASE'22 / ReFLAIR FSE'26 / SUDFinder TSE'26 / TouchAlign FSE'26 / DroidFixBench ISSTA'26 / PinATA ISSTA'25）**反校准——只留真正决定录用的结构硬规则，明确列出**该直接剔除的 AI 虚火要求**。

### 1. 候选框怎么给出？论文里要说到什么程度？

- **顶会核心做法（把问题精准定为“验证 / Oracle”，而不是“全图检测”）**：
  - *DroidFixBench（ISSTA '26）* 做 UI 缺陷修复时，直接给定位范围，不顺带做一篇缺陷定位论文；
  - *dVermin（ASE '22）* 做缩放检测时，直接用预录制脚本进入页面，不顺带做一篇 GUI 自动探索论文；
  - *TouchAlign（FSE '26）* 做可见框与点击区错位时，直接用现成 OmniParser 提取可见框，不自己重做控件检测器。
- **落地到我们论文（两句话划死边界，完全不是作弊）**：
  1. 我们在引言直接声明：本文研究**候选级截断验证（Verification）**——给定初始界面和疑似截断的目标区域，判定内容能否通过合法交互恢复；不研究“从 2K 整图里定位 4px 小字”。
  2. 候选来源只需交代到“别人能复现输入清单”的程度：**受控基准**里，目标区域由源码注入位置统一给出（正负例同口径，绝不泄漏动作和标签），所有方法拿一模一样的输入；**真实 App 验证**里，直接接现成上游（单屏 VLM 或布局树规则）吐出的候选流，检验验证器能滤掉多少误报、留下多少真缺陷。
- **直接据此切掉的逻辑错位**：商业 15 页上单屏 VLM 漏框 `15/16` 属于上游小目标召回问题，不能拿来论证“静态分不清可滚露边与真截断”，应单独放到端到端漏斗里交代。

### 2. 基线（布局树规则、交互规则）到底要完善到什么程度？

- **黄金红线：补齐原方法在新平台上本该拥有的“输入语义”，但不替它发明你的新判据。**
  - **必须补齐（否则被骂故意削弱基线 / strawman）**：
    - 布局树规则：ArkUI 常见 `Scroll → Column → Text` 嵌套，沿祖先链检查实际生效的滚动/裁剪容器属于合理语义适配，必须补齐；
    - 网页交互基线移植（ReFLAIR）：原方法在网页用 DOM 定位同一元素，搬到鸿蒙端如果只看固定屏幕坐标会因外层列表平移暴跌，所以**同时汇报“固定区域直译版”和“补齐原生节点追踪版”两个数字**——把“补节点追踪涨 10pt”变成公开的实证归因，反而最加分。
  - **绝不需要过度替基线发明**：
    - 不需要把纯布局树基线写成一套完整鸿蒙渲染引擎（补到“祖先链 + 共享裁剪边 + 导出几何字段”即可）；
    - 不需要给静态基线硬加动态滑动（静态的零交互成本本身就是它的定位）。

### 3. 测试设置怎么把握“恰到好处”的尺度？

对标 *DroidFixBench（ISSTA '26：50 真实 + 46 合成）*、*dVermin（ASE '22：60 App / 96 缺陷页）*、*SUDFinder（TSE '26：29 App 野外验证）*、*PinATA（ISSTA '25：3 应用 / 100 条测试）*，**三档实验各守一条 claim，绝不吹“全做完了”**：

| 实验档位 | 回答的唯一问题 | 齐平顶会的合理规模与话术边界 |
|---|---|---|
| **1. 受控可执行基准** | 给相同目标，哪类方法判得准？ | 100+ 页面状态、130–180 个目标、50+ 开源 App，开发/测试按 App 隔离（已齐平/超过 *DroidFixBench* 与 *dVermin*）。只声称“给定定位下的验证能力”，不外推商业发生率。 |
| **2. 机制诊断探针（单列）** | 静态为什么不够、原生交互为什么翻车？ | 13 对同图对照 + 典型滚动物理参数（起滑点/速率/按住）回放。明确定位为机制隔离探针，不并入主表充当自然分布。 |
| **3. 真实开源 App 端到端** | 真实页面上过滤误报值不值得用？ | 30–40 款开源 App（首页+探索内页）+ 提交开源 Issue 追踪。话术限定在“已访问页面与上游候选流上”，不吹全生态覆盖。 |

### 4. 核心指标到底是什么？

保留软工顶会审稿人最习惯的主表指标，同时补齐能拆穿“歪打正着”的过程与边界指标：
- **受控基准主表**：标准的 **Precision / Recall / F1**，并在表中清晰拆出 **真截断保留率（Recall）**、**可恢复假截断排除率（Specificity）** 和 **未决率（Abstention Rate，不从分母里删掉）**；
- **过程忠实与成本**：借鉴 *PinATA（ISSTA '25）* 汇报 **依据忠实准确率（TruAcc）**（区分“追踪对目标并看到真恢复”与“列表滚偏碰巧蒙对”）+ **二次 VLM 调用次数**；
- **真实 App 野外验证**：沿用 *OwlEyes / dVermin / SUDFinder* 惯例，汇报 **过滤前后报警精确率**、**真告警保留数 / 误报消除数**，以及 **已报告 / 已确认 / 已修复** 三列分开记账。

### 5. 哪些是「AI 过度较真、真实顶会根本不这么干」的虚火？（直接剔除）

| AI 常见过度较真要求 | 真实已发表顶会怎么做的（反校准依据） | 我们的决策 |
|---|---|---|
| “受控集至少 200–400 个目标，还要做 App 聚类 bootstrap 95% 置信区间” | *DroidFixBench (ISSTA'26)* 共 96 个缺陷；*ReFLAIR (FSE'26)* 主集 24 网页；*dVermin (ASE'22)* 96 缺陷页，均未做聚类重采样。 | **剔除**。把 12-22 独立测试集按 App 隔离、正负均衡做扎实即可。 |
| “必须测框 ±k px 抖动曲线、跨 2–3 套 UI 框架、深色模式、RTL、帮修代码再复验” | *OwlEyes / dVermin / SUDFinder / TouchAlign* 均聚焦单一平台（Android）和单一明确机制，不摊大饼。 | **剔除**。守死“鸿蒙原生 UI 截断验证”切口，不扩张范围。 |
| “野外实验必须对压掉的候选也分层抽样算权重置信区间” | *OwlEyes / dVermin / SUDFinder* 在真实 App 上均报报警精确率与确认/修复数；且我们 92 屏的 14 个告警（留 3 + 压 11）已 100% 实滑全核。 | **剔除**。全量核完比抽样权重更硬。 |
| “工程交付版和科研版做法不同会打架，必须画完整 ROC 曲线证明” | 顶会只需在 Discussion / Implementation 说明二者共享前端、滑后终验代表“低延迟零二次调用”与“按证据分流高精度”两个实用工作点即可。 | **剔除花哨 ROC**，两句话说清工程/科研分工。 |
