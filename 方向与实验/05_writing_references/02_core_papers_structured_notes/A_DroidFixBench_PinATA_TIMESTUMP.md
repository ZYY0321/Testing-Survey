# 三篇论文结构化笔记（DroidFixBench / PinATA / TIMESTUMP）

> 三个文件都已从头读到尾（DroidFixBench 共 3330 行，PinATA 共 1346 行，TIMESTUMP 共 1716 行，参考文献也读了）。所有英文引文都是原文照抄。唯一的处理是：PDF 换行时被拆开的连字符单词已拼回（如 "system-\natically" 写成 "systematically"）。原文里没有的内容一律标「原文未见」。
>
> ⚠️ **先说三处需要注意的原文问题：**
> - **DroidFixBench 是草稿。** 文中留着合作者批注，例如 "OSCAR ▶this just describes what Woodpecker is about, but we need to add more here to indicate how different we are from Woodpecker –this was specifically requested by the reviewers◀"。匿名仓库链接也前后不一致：一处是 ISSTA26-UI-Program-Repair，一处是 FSE26-UI-Program-Repair。因此它不是定稿，是否已被接收无法从原文确认。
> - **PinATA 摘要和正文有一个数字对不上。** 摘要写 "up to a promising 94% specificity"，但正文和结论都是 94% **sensitivity**（Sonnet），specificity 最高只有 0.57。
> - **DroidFixBench 引言和结果有两处不一致。** 引言说 "nearly 1/3 of the issues are directly related to UI-specific program constructs"，结果却写 "159 out of 379 patches (≈41.95%)"；RQ3 小结里又写成 "≈41.96%"。

---

## 论文 1：DroidFixBench —— "Automated Program Repair of UI-centric Android Bugs: How Far are We?"（ISSTA'26 投稿草稿，匿名）

### 1. 研究问题与定位
- **一句话定位：** 现有自动程序修复（APR）工具，包括基于 LLM 的工具和 agent，修 Android 上 UI 相关的 bug 效果如何、失败原因是什么。为此作者新建了一个混合基准（真实 bug + 合成 bug）。
- **论文类型：** 实证研究和基准的混合，主线是实证。原文自述："we conduct the first comprehensive empirical study on how different types of modern APR techniques function on UI-centric bugs derived from Android applications. To carry out this study, we derive a novel benchmark, called DroidFixBench"（§1）。全文**不提出新方法**。

### 2. 摘要全文（原文照抄）
> "Substantial research effort has been devoted to developing techniques for automated program repair (APR) that suggest patches for localized buggy code – and more recent techniques have begun to leverage the capabilities of code-centric large language models (LLMs). However, the scope and diversity of bugs to which these techniques have historically been applied are limited. In particular, the research community currently lacks a comprehensive understanding of the performance of APR techniques on bugs that arise in UI-centric programs, such as mobile apps. Bugs in UI centric programs carry with them unique challenges, including (i) the need to reason across interconnected subroutines that connect presentation and program logic, (ii) event-driven programming paradigms, and (iii) the need to reason about program state through cues in the UI. In this paper, we investigate the effectiveness of existing APR techniques when applied to fix bugs in UI-centric programs – specifically Android applications. To explore this phenomenon, we conduct a comprehensive empirical study with five existing program repair techniques (including those that utilize LLMs) on a hybrid dataset including 46 synthetic bugs, generated via MDroid+, an Android-specific mutation tool, and 50 real bugs systematically mined from issue reports of 23 popular Android applications. Our findings illustrate important current limitations in resolving UI-related issues in mobile apps. We synthesize these results to form a taxonomy of the limitations of existing program repair techniques. This taxonomy outlines key limitations and can inform future research efforts in designing automated program repair tools for UI-centric bugs in mobile applications."

**逐句功能（共 9 句）：**

| # | 功能 |
|---|---|
| S1 | 背景：APR 研究很多，近期开始用 LLM |
| S2 | 总体缺口：已评测的 bug 范围和多样性有限 |
| S3 | 具体缺口：缺少对 UI 类程序 bug 的理解 |
| S4 | 为什么难：列出 (i)(ii)(iii) 三点挑战 |
| S5 | 本文目标 |
| S6 | 方法和数据：5 个工具；46 个合成 bug（MDroid+）；50 个真实 bug，来自 23 个 app |
| S7 | 结果：只说"有重要局限"，没有数字 |
| S8 | 结果/贡献：归纳出局限分类（taxonomy） |
| S9 | 意义：可指导后续研究 |

- **结果部分占几句：** S7–S8 共 2 句，算上 S9 是 3 句。**结果句里一个数字都没有。**
- **整段摘要的数字：** 5、46、50、23，共 4 个，全部是规模数字，没有效果数字。

### 3. 引言结构（§1，逐段）
1. **P1 定义 APR。** 引用 Rinard 和 Le Goues 的定义，强调 APR 需要测试用例和已定位的代码："APR techniques typically require both robust bug-revealing test suites and fully localized buggy code to operate."
2. **P2 现有基准的局限。** 评测依赖 Defects4J 这类基准，"they carry limitations related to diversity and the domain of the bugs contained in the datasets."
3. **P3 缺口一：UI 领域没被覆盖。** 关键句："One area where current datasets tend to lack coverage is in bugs derived from UI-centric programs." 随后定义 UI-centric programs，并说明 UI 代码量大："a program's UI often comprises nearly half of the code size, implementation time, and maintenance effort"。
4. **P4 为什么 UI bug 难修。** UI 程序是"inside-out"写法，开发者对回调、图形属性、跨对象交互理解困难。
5. **P5 为什么现在可行。** LLM 推动了 bug 复现、测试生成、定位和断言生成的进步，"stand to make APR for Android UI-centric programs feasible in practice."
6. **P6 本文做法（gap 句在此）。** 原文："there is a pressing need to understand how well current APR techniques function on bugs from UI-centric programs, and any potential limitations." 接着介绍 DroidFixBench（50 真实 + 46 合成）、每个 bug 附带的 5 类工件、5 个 APR 工具。为什么混用两类 bug："This mix of simpler, synthetic bugs and more complex real bugs helps us to assess the range of capability of APR tools on bugs of different difficulty/complexity levels."
7. **P7 主要发现。** 原文："APR techniques generate correct or plausible patches for 4% to 87% of the synthetic bugs, with OpenHands performing best. In contrast, the best performing APR technique, ChatRepair is only capable of generating correct or plausible patches for 34% of the real bugs." 并对 379 个失败补丁做了编码。
8. **P8 贡献列表。**

**现有方法缺陷怎么写的：**
- 不说某个具体方法差，而是说"范围窄、没在 UI 上评过"。§3.4 原文："The main limitation of these prior techniques lies in the limited scope of the bugs they detect and/or resolve, as they typically target only a narrow slice of the cosmetic bug category defined earlier."
- §3.1 原文："However, none of these approaches specifically target UI-centric bugs".
- **动机例子：** §2.3 的 Fig.1 是 Harmonic app 的 Issue #114（长按链接时错误地打开浏览器）。原文："none of our studied APR tools was successfully able to generate a correct or plausible patch."

### 4. RQ 原文与回答方式（§4）
> "• RQ1: How do different types of program repair approaches perform on UI synthetic bugs?
> • RQ2: How do different types of program repair approaches perform on UI real bugs?
> • RQ3: What types of errors are commonly observed in the generated bug-fixing patches?"

| RQ | 数据 | 指标 / 方法 |
|---|---|---|
| RQ1 | 46 个合成 bug，各工具补丁合计 1457 个（Table 3） | 补丁层面：Plausible / Correct / Not Match Ground Truth / Overfit / Not Plausible（再细分 Output Issues、Test Failures、Build Failures）。bug 层面："if we find at least one correct patch, we consider that the bug is fixed"，结果 41/46 |
| RQ2 | 50 个真实 bug，补丁合计 1592 个（Table 4） | 指标同上；结果 11/50 至少被一个工具修好；另有补丁示例分析 |
| RQ3 | 抽样 379 个失败补丁：117 个 plausible-but-not-correct + 262 个 not plausible | open coding，得到 9 大类（Fig.5），并给出 3 条 Takeaway |

- **把合成和真实拆成两个 RQ 的理由：** "The main reason for exploring both synthetic and real bugs is to explore how APR techniques fare when applied to bugs of varying complexity, hence deriving a more complete picture of their overall effectiveness"。

### 5. Contributions 原文（§1 末）
> "• We create DroidFixBench, the first dataset of Android bugs specifically created for use in conjunction with APR techniques. This dataset contains 50 real and 46 synthetic bugs, with statement-level fault localization information, a GUI-level test suite covering the target bug and related functionality, correct or original patch information, compilable buggy versions, and bug descriptions.
> • We conduct a comprehensive empirical study applying 5 recent APR techniques to DroidFixBench, and examine the rate of correct, plausible, and non-plausible patches.
> • We conduct a thorough, qualitative open coding analysis on a statistically significant sample of 379 failed (i.e., non-plausible and plausible but not correct) patches generated by the APR tools. Our results identify 9 key categories of failures, representing limitations, that can inform future work on UI-centric program repair.
> • A comprehensive replication package that contains the DroidFixBench dataset, the experimental infrastructure supporting the application of APR techniques, and all of the data and patches generated as part of this study [11]."

### 6. 范围怎么划定
- **只评两类 APR：** "In our research, we focus on template-based and learning-based approaches for bug fixing, as they are the more commonly the focus of recent APR studies."（§3.1）
- **agent 也只修给定代码，不让它探索整个仓库：** "Our research primarily aims to understand how to adapt traditional APR techniques to repair only the buggy Java code. Rather than exploring the entire source code, these APR techniques generate fixed code from buggy code to fix a bug. We replace buggy code with the tool-generated code to see whether fixing the code without making any other code changes is sufficient to fix bugs."（§3.2）
- **只看 Java 改动：** "Note that we only considered the .java file changes that were necessary to fix the bug. Two bug reports only had modifications in .gradle or .xml files; therefore, we excluded those bug reports from our study."（§4.1.1）
- **复现太复杂的排除：** "six bug reports required complicated bug reproduction steps, and it was difficult to write test cases. Therefore, we excluded those six reports."
- **防止范围太窄：** 和 Woodpecker、OwlEyes 这类只管外观（cosmetic）的工作区分开，覆盖四类 UI bug："DroidFixBench includes not only visual UI display issues but also bugs across all discussed UI-centric bug categories"（§3.4）。
- **防止范围太宽：** 合成 bug 只取界面类上的变异："We only chose mutants that appear in Activities and Fragments, as we wanted to ensure the bugs manifest through the UI"。

### 7. 数据 / 基准怎么构造（§4.1）
**真实 bug（50 个，来自 23 个 app），三个来源：**
- **Mahmud 等人的 80 个报告：** 42 个能编译，其中 7 个复现不了，剩 35 个。原文："compiling historical versions of Java-based software has been shown difficult"。
- **自选 5 个 F-Droid app：** 按类别、星级选 app，从每个 app 的 issue 里挑 30 个报告，层层筛到 13 个。筛选流程写得很细（能否编译、能否在 Pixel 2 Android 9 模拟器上复现、是否有 fixed commit）。
- **FBO4A：** 看了 22 个报告，加入 2 个。"We stopped exploring additional bugs once we collected 50 bugs from all three sources."

**标注：**
- 每个 bug 写两条测试：一条复现 bug，一条保证相关功能不坏。理由："it is possible that an APR technique fixes the target, but introduces another in related UI functionality"。
- bug 类型由两人分类，一致率 82%；测试用例一致率 86%；分歧由第三位作者介入。

**合成 bug（46 个）：**
- 用 MDroid+ 生成："This tool supports 38 different mutation operators corresponding to ten different Android fault categories empirically derived from a large scale study."
- 最后用了 10 个算子（Table 2），覆盖 5 个 app。每个算子随机选一处方法级改动，要求能编译、能复现，否则换一个；整个算子类别都不行就剔除。
- 合成 bug 的描述由作者人工写；两人分类一致率 100%；测试一致率 98%。

**真实与合成如何分开：** 分成两个子集、两个 RQ、两张表（Table 3 / Table 4）分别报告，不混在一起算。

**数据划分：** 原文未见 train/dev/test 划分，因为评测的工具都是现成的、不训练。

**合成样本真实性/代表性怎么论证（论证较弱）：**
- 依据一：算子来自实证得到的故障类别（见上文 MDroid+ 引文）。
- 依据二：明确把合成 bug 定位为"更简单"的一端，用来测能力范围，**不声称它代表真实分布**："This mix of simpler, synthetic bugs and more complex real bugs helps us to assess the range of capability"。
- 依据三：笼统声称有代表性："Our dataset spans multiple popular open source apps and bug types, making it reasonably representative of the variety bugs found in the wild."（§4）
- 用修复规模（Table 1，按文件、方法、增删行数）作为复杂度的代理指标，表明真实 bug 更复杂（合成 bug："Each fix required a single method change in a single Java file"）。

### 8. 基线（§4.2、§4.4）
- **选了哪些：** D4C（GPT-4）、ChatRepair（GPT-3.5-turbo-0301）、OpenHands（Qwen2.5-Coder）、NTR（CodeLlama）、RewardRepair（原作者发布的预训练模型）。覆盖模板、NMT、LLM、agent 四类。
- **怎么复现/适配：**
  - 默认设置："We adapt the default experimental settings for each of those approaches."
  - 模型选择："as these were the best performing underlying models from the original papers."
  - NTR："for cases where the selected template and bug context exceeded the maximum token limit, we directly applied the OtherTemplate option ... This setting preserves the core principles of NTR while adapting them to the practical constraints of our experimental environment."
  - RewardRepair："we provided the specific buggy line (when available) along with the entire buggy method as context."
  - ChatRepair 的尝试次数按原论文设定：合成 bug 用 single-hunk 策略 200 次，真实 bug 用 single-function 策略 100 次。
- **公平性：** 没有统一补丁数量，只说明："Note that not all program repair approaches generate the same number of patches; however, we evaluate all patches generated by each approach." 各工具用的 LLM 也不同，没有控制。
- **是否补强基线：** 没有补强，只照原文设置跑。不过失败分析里把部分失败归因为"输入里缺证据"："as it lacks sufficient information about the bug due to the absence of details about the bug report and test cases in its input."（RewardRepair）
- **定位是否给定：给定。** 每个 bug 附 "fully-localized fault information to the statement level"，工具只修给定的方法或代码。

### 9. 指标与统计
- **指标：** plausible patch rate 和与 ground truth 的语义一致（correct），另单列 overfit："Note that the patches that are overfit to the test cases are a subset of those patches that are plausible but not correct."（§4.3.1）
- **人工判 correct：** 两人独立判，"The Cohen's Kappa score for the synthetic bugs was 0.86, and for the real bugs, it was 0.96"。
- **抽样：** "With a 90% confidence interval and 5% margin of error, we initially select 117 patches ... and 262 patches"。编码流程：先由三人共同标 41 个作为 gold set，其余每个补丁由两人标，类别一致率 71.89%。
- **没有的东西：** 显著性检验、重复运行、结果置信区间，原文都未见。

### 10. 真实世界评估怎么报
- 不是发现新缺陷，而是在 50 个历史真实 bug 上修复。
- 报的是补丁比例和 bug 数，例如 "OpenHands produces the highest percentage of correct patches (6/50≈12%)"、"only 11 out of 50 bugs are fixed by at least one automated program repair approach"、"D4C fixed eight bugs"。
- 数字很小，作者如实报告并给出解读："This indicates that current APR techniques tend to struggle with more complicated bugs."
- 开发者确认或修复：不适用，原文未见。

### 11. 失败分析 / 讨论 / Threats 的写法
- **Takeaway 1（UI 相关占比）：** "Among all the errors with the generated patches, 159 out of 379 patches (≈41.95%) relate to UI specific code."
- **讨论部分**写成 4 条可执行的未来方向，例如 "we should provide available GUI information to an automated program repair approach"，以及多模态方向 "future techniques should explore incorporating multimodal information, such as GUI screenshots and recordings"。
- **Threats：**
  - 外部效度："These datasets are relatively small compared to the datasets used by existing program repair approaches. However, collecting UI related fix-specific patches and writing test cases is a time-consuming process for UI bugs. To mitigate these shortcomings, we experimented with diverse types of UI bugs, divided into five different categories, which bolsters generalizability."
  - 构造效度："each patch and test case was verified by multiple authors."

### 12. 对我们最有用的启示
1. **合成和真实分开成两个 RQ 报告，合成样本定位为"可控、偏简单"，不说它代表真实分布。**（§1 P6 "simpler, synthetic bugs and more complex real bugs"；§4 RQ1/RQ2）
   - 对应我们"注入样本真实性"的问题：注入的 page state 单独成一个 RQ；真实案例（19 个开源 + 16 个商业 + fold/unfold）另成 RQ。
   - 真实性的依据可以学 MDroid+ 的写法："operators corresponding to ... fault categories empirically derived from a large scale study"。我们应给一张"30 个算子 ↔ RQ1 实证得到的成因类别"对照表，比它那句 "reasonably representative" 更扎实。
2. **"给定候选区域"有直接的先例。** APR 评测默认给出语句级定位（§1 P1 "fully localized buggy code"；§4 "fully-localized fault information"）。我们把"给定目标的候选级验证"类比为 perfect-localization 设定，说明这是把检测和验证解耦，属于领域惯例；可顺带引用它引的 [38] "You Cannot Fix What You Cannot Find! An Investigation of Fault Localization Bias in Benchmarking Automated Program Repair Systems"。
3. **基线不用补强，但要写清适配的细节。** 照原文默认设置和最佳模型跑，并声明 "preserves the core principles"（§4.2.4、§4.4）。失败分析里区分"输入缺证据"（RewardRepair 没有 bug report）和"有证据但用错了"（幻觉出不存在的 ID 或 API）。这正对应我们 RQ3 的 missing evidence vs misuse，可以直接借用这种归因写法。
4. **RQ3 的失败分类可复用它的流程：** 按 90% 置信、5% 误差算样本量 → 先建 41 个的 gold set → 每个样本两人标 → 报一致率和 Cohen's κ（§4.3.3）。注意别学它的毛病：引言写 1/3、结果写 41.95%；把普通抽样称为 "statistically significant sample"。
5. **小数字的报法：** 一律写成"x/N（≈%）"，再加"至少被一种方法解决"的并集数字，外加复杂度表（§5.2）。评测 autonomous agent 时，可学它把 OpenHands 限制在相同的输入协议下（只给 bug report、代码和失败的测试），保证和其它基线可比（§4.2.3、§3.2）。

---

## 论文 2：PinATA —— "Are Autonomous Web Agents Good Testers?"（ISSTA 2025，arXiv 2504.01495）

### 1. 研究问题与定位
- **一句话定位：** 能否把 LLM 驱动的自主网页 agent（AWA）改造成能执行自然语言端到端测试的自主测试 agent（ATA），以及怎么评估它。
- **论文类型：** 基准、工具、实验的混合。三项贡献分别是：113 个测试用例的基准、两个 ATA 实现、对比实验加定性分析。

### 2. 摘要全文（原文照抄）
> "Despite advances in automated testing, manual testing remains prevalent due to the high maintenance demands associated with test script fragility—scripts often break with minor changes in application structure. Recent developments in Large Language Models (LLMs) offer a potential alternative by powering Autonomous Web Agents (AWAs) that can autonomously interact with applications. These agents may serve as Autonomous Test Agents (ATAs), potentially reducing the need for maintenance-heavy automated scripts by utilising natural language instructions similar to those used by human testers. This paper investigates the feasibility of adapting AWAs for natural language test case execution and how to evaluate them.
> We contribute with (1) a benchmark of three offline web applications, and a suite of 113 manual test cases, split between passing and failing cases, to evaluate and compare ATAs performance, (2) SeeAct-ATA and pinATA, two open-source ATA implementations capable of executing test steps, verifying assertions and giving verdicts, and (3) comparative experiments using our benchmark that quantifies our ATAs effectiveness. Finally we also proceed to a qualitative evaluation to identify the limitations of PinATA, our best performing implementation.
> Our findings reveal that our simple implementation, SeeAct-ATA, does not perform well compared to our more advanced PinATA implementation when executing test cases (50% performance improvement). However, while PinATA obtains around 60% of correct verdict and up to a promising 94% specificity, we identify several limitations that need to be addressed to develop more resilient and reliable ATAs, paving the way for robust, low maintenance test automation."

**逐句功能（共 8 句）：**

| # | 功能 |
|---|---|
| S1 | 问题：手工测试仍然普遍，因为脚本脆弱 |
| S2 | 机会：LLM 驱动的 AWA |
| S3 | 设想：AWA 可以充当 ATA |
| S4 | 本文目标：可行性和评估方法 |
| S5 | 三项贡献：基准（3 个 app、113 个用例）、两个实现、对比实验 |
| S6 | 定性分析 |
| S7 | 结果：两个实现的对比，"50%" 提升 |
| S8 | 结果：约 60% 判对 + "94% specificity"（**与正文不符，应为 sensitivity**）+ 局限 |

- **结果部分占几句：** S7–S8 共 2 句。
- **数字：** 3、113、50%、60%、94%，共 5 个；其中结果数字 3 个。

### 3. 引言结构（§1）
1. **P1 手工测试的缺点：** 耗时、成本高、难以扩展，且 "prone to human error and inconsistency"。
2. **P2 自动化测试没兑现承诺：** "test automation fails to live up to its promise, mainly because automated test scripts are too often fragile and require significant maintenance effort."
3. **P3 用 LLM 生成脚本仍不够：** "the generated code remains specific to a particular version of the target application, leaving test fragility unresolved." 这是对现有方法缺陷的写法。
4. **P4 机会：** AWA 能自主完成任务，于是提问："could an AWA execute test cases, effectively taking over the role of manual testers in web application testing?"
5. **P5 gap 句：** 已有商业产品，但 "little is known about how these autonomous testing agents work and what results they are capable of, raising the question of their concrete interest."
6. **P6 本文做法：** "Since there is no prior literature on how to build an autonomous testing agent, we leverage the literature on AWAs to create and implement two alternative designs ... a baseline design and a more advanced design"。另外建了一个由 "four professional testers" 写用例的可复现基准，并定义了指标。
7. **P7 评估设计：** 定量研究加定性分析。
8. **P8 结果预告：** "more than the half of the tests of our benchmark are successfully run by the agent as they were run by a manual tester. However, a range of issues still prevent web agents from reliably performing end-to-end tests, notably, their inclination toward misinterpreting actions or assertions."

- **动机例子：** §2 Fig.1 是 Classified 应用的 9 步测试用例 TC-4-P，Listing 1 是对应的 Playwright 脚本，用来说明 CSS 选择器很脆弱。

### 4. RQ
- **显式 RQ：原文未见**，全文没有 "RQ" 编号。隐含的问题是 "This paper investigates the feasibility of adapting AWAs for natural language test case execution and how to evaluate them."
- **实验按节组织：**

| 节 | 内容 | 数据 | 指标 |
|---|---|---|---|
| §5.1 | SeeAct-ATA vs PinATA，都用 GPT-4o | 113 个测试用例 | Acc / Spec / Sens / AER / HER / SMER / TruAcc，按 app 分开并给平均（Table 2） |
| §5.2 | PinATA 换三种 LLM（GPT-4o、Sonnet、Gemini） | 同上 | 同上（Table 4）+ Fig.4 逐用例对齐图 |
| §5.3 | 局限分类 | 三种 LLM **都**判错的 26 个执行 | open card-sorting，得到 5 类 |

### 5. Contributions 原文
引言里没有单独的贡献列表，贡献写在摘要里：
> "We contribute with (1) a benchmark of three offline web applications, and a suite of 113 manual test cases, split between passing and failing cases, to evaluate and compare ATAs performance, (2) SeeAct-ATA and pinATA, two open-source ATA implementations capable of executing test steps, verifying assertions and giving verdicts, and (3) comparative experiments using our benchmark that quantifies our ATAs effectiveness."

### 6. 范围怎么划定
- **只测 agent 执行已有测试用例，不测生成用例。** 和 GPTDroid 的区别："This approach differs from ours as it creates its own actions and expected results ... lacking the precise assertions an expert tester writes in natural language test cases. This type of approach could thus be complementary to ours"（§6.2.2）。
- **只用离线打包的应用，保证可复现：** "we opted for the latter approach and leveraged three applications provided by the WebArena benchmark."（§4.1）
- **承认规模小，定位为第一个里程碑：** "incorporating a larger set of web applications would further strengthen the benchmark. However, we feel that this first core set of applications constitutes a good first milestone to evaluate ATA."（§4.2）
- **LLM 对比不求全面：** "our primary goal was to demonstrate the benchmark's usefulness to compare LLMs rather than conducting an exhaustive comparison."（§5.2）
- **memory 模块不联网：** "the system does not retrieve external data from the internet; it relies solely on observations of the target application."

### 7. 数据 / 基准构造（§4）
- **为什么要新建基准：** 现有 AWA 基准是"任务"而不是"测试用例"："All of these benchmarks define a set of tasks that AWAs must complete, making them unsuitable for evaluating ATAs."
- **应用：** Classifieds、Postmill、OneStopShop，都以 Docker 镜像提供。
- **用例来源（真实性论证）：** "We engaged four professional testers ... Each tester has over five years of experience in web application testing and holds an ISTQB Foundation Level certification." 三周内写出 62 个通过（passing）用例。后处理包括：用例自包含、全部英文、"one of the authors manually re-executed each test case to validate its correctness"。成本是 "approximately one hour" 一条。
- **失败用例是改出来的（合成）：** "two authors collaborated to derive failing test cases from existing passing ones. One of these authors is an experienced professional tester who verified the correctness and industry compliance of the generated tests. Failing test cases were constructed by modifying passing ones to check for non-implemented features within the application." 每条都有标注："Each failing test case includes an explicitly annotated expected failure step"。由 62 条通过用例派生出 51 条失败用例；相似的通过用例只派生一条（例如 P19–P21 只派生一条失败用例）。
- **真实 vs 合成：** 通过用例来自专业测试人员（真实），失败用例由作者改写（合成），两者成对。
- **真实性论证：** "AWA benchmarks also highlight the importance of using real-world data ... we incorporated test cases written by professional testers into our benchmark to ensure its realism and applicability." 并声称遵循基准构建指南："our benchmark has been developed following established guidelines [32]"。
- **数据划分：** 原文未见，没有训练，不需要划分。

### 8. 基线
- **基线是作者自建的极简改造版：** "We first choose to develop a very basic ATA that serves as a baseline. We opted to develop it by adapting the SeeAct AWA"；"Our transformation of SeeAct into an ATA, named SeeAct-ATA, is intentionally basic and minimal to evaluate the feasibility"。
- **外部基线：** 没有。商业工具不公开："None of these solutions disclose their architecture, nor their effectiveness"。
- **公平性控制：**
  - 每次执行前重置应用状态："we reset each system under test to its initial state before every execution, preventing interference from prior runs."
  - 统一 LLM："both agents were connected to GPT-4o from OpenAI, configured with a temperature of 0 to enhance determinism, though slight variations in responses remained possible."
- **是否补强基线：** 没有补强；有意让它保持最简。
- **候选/定位是否给定：** 给定分步测试用例（动作 + 预期结果）。agent 要自己做定位（grounding），用的是 Set-of-Marks 加坐标。PinATA 的断言器（assertor）只看截图做判断："Our implementation asks the LLM to perform an evaluation just by analysing the screenshot of the application."

### 9. 指标与统计（§4.4）
- **正类定义：** "Negative class: a test case passes according to manual evaluation, • Positive class: a test case fails according to manual evaluation."
- **基本指标：** Accuracy、Specificity、Sensitivity。
- **优先级：** "We prioritise sensitivity over specificity, as failing test cases should not go unnoticed, whereas false positives can still be manually reviewed."
- **Type III 错误（判对了但理由错）：** "an agent can identify a test as failing similarly to a human, but not for the same underlying reason (i.e. not failing on the same assertion). This would be a type III error [29] where the verdict is correct but for a wrong reason."
- **按失败步骤再拆真阳性：** AFB / AFA / AFC，进而定义 AER、HER、SMER、TruAcc。
- **SMER 的作用：** "SMER serves as a failsafe metric to assess whether high accuracy is genuinely meaningful. A high accuracy score accompanied by a high SMER is problematic"。
- **没有的东西：** 显著性检验、重复次数、置信区间，原文都未见。每种配置看起来只跑一次（temperature 0）。

### 10. 真实世界评估
- 不适用。没有在线真实应用上的评估，也没有开发者确认，原文未见。
- 规模就是 3 个 app、113 个用例。

### 11. 失败分析 / Threats 的写法
- **五类局限：** Action Capacity 6、Action Versatility 6、User-Interface Observability 5、Assertion Verifiability 4、Test Case Conformity 5。其中 "The first three categories illustrate errors also encountered by AWAs ... the last two categories are specific to ATAs."
- **和我们高度相关的两类：**
  - User-Interface Observability："since popups are not standard HTML elements, our agent—which generates screenshots based on the HTML structure—failed to capture the popup in the screenshot".
  - Assertion Verifiability："in test case P11 of application Postmill, the agent is unable to scroll to the bottom of the page to complete its verification. To mitigate these errors, we could enhance the assertor by equipping it with its own specialised action module ... We could also add multi-modal capacities such as DOM analysis."
- **Threats（按 Wohlin 分类）：**
  - 构造效度："the results achieved by ATAs on the passing tests may also subjects to correct verdicts for wrong reasons."
  - 外部效度："the temperature set to the minimum ensured a reproducibility of our results. However, it might have impacted the quality of the answers of the LLM."
  - 规模与分类完整性："the number of tests and applications is still small"；"we cannot guarantee that this taxonomy is complete."

### 12. 对我们最有用的启示
1. **评估 autonomous agent 的现成协议**（§5.1、§5.2）：
   - 每次执行前重置状态，temperature 设为 0；
   - 记录完整执行轨迹；
   - 输出判定结果加"在哪一步失败"；
   - 比较 3 个骨干 LLM；
   - 只取"所有 LLM 都失败"的样本做定性分析。
   我们可以照做：给 agent 目标页面和任务（例如"检查该元素是否被截断，可以滑动或等待"），记录轨迹，判定由**代码**对照真值完成，不用 LLM 当裁判。
2. **"判对但理由错"的指标设计**（§4.4 Type III / SMER / TruAcc）直接对应我们 RQ3 的 missing evidence vs misuse。可以定义一个"证据对齐准确率"：标签正确，**且**依据的证据正确（例如确实滑动过、跟踪的是同一节点、确实等过跑马灯周期）。标签对但证据错的情况单独计数。
3. **配对样本的写法**（§4.3）："derive failing test cases from existing passing ones"，并有专业人员复核和"expected failure step"标注。这和我们 13 对像素相同、标签相反的诊断样本思路一致。可以学它：明确正类是"真截断"；在滚动露出一半（scroll peek）、跑马灯这类看似截断的样本上单独报 specificity；按我们的场景说明更看重 sensitivity 还是 specificity，并给出理由。
4. **它的失败分类本身就是我们的论据**（§5.3）：只看截图的断言器 "unable to scroll to the bottom of the page to complete its verification"，弹窗截图又截不到，作者自己建议加 action module 和 DOM analysis。这可作为相关工作中"agent 缺少交互证据或树证据"的引用依据。
5. **小基准也能发 ISSTA**（3 个 app、113 个用例），关键是把它定位为 "first milestone" 加可扩展和开源。但要避开它的硬伤：摘要把 sensitivity 写成 specificity；没有重复运行。我们最好每个配置跑多次并报方差。

---

## 论文 3：TIMESTUMP —— "Automated Accessibility Analysis of Dynamic Content Changes on Mobile Apps"（ICSE 2025，UCI）

### 1. 研究问题与定位
- **一句话定位：** 屏幕阅读器用户看不到界面的动态变化（新出现、消失、短暂出现、移动、内容修改）。作者先做形成性研究（formative study）刻画这些问题，再做自动检测工具 TIMESTUMP，在真实 app 上评估。
- **论文类型：** 工具加实证（形成性研究、用户研究）的混合，主线是工具。

### 2. 摘要全文（原文照抄）
> "With mobile apps playing an increasingly vital role in our daily lives, the importance of ensuring their accessibility for users with disabilities is also growing. Despite this, app developers often overlook the accessibility challenges encountered by users of assistive technologies, such as screen readers. Screen reader users typically navigate content sequentially, focusing on one element at a time, unaware of changes occurring elsewhere in the app. While dynamic changes to content displayed on an app's user interface may be apparent to sighted users, they pose significant accessibility obstacles for screen reader users. Existing accessibility testing tools are unable to identify challenges faced by blind users resulting from dynamic content changes. In this work, we first conduct a formative user study on dynamic changes in Android apps and their accessibility barriers for screen reader users. We then present TIMESTUMP, an automated framework that leverages our findings in the formative study to detect accessibility issues regarding dynamic changes. Finally, we empirically evaluate TIMESTUMP on real-world apps to assess its effectiveness and efficiency in detecting such accessibility issues."

**逐句功能（共 8 句）：**

| # | 功能 |
|---|---|
| S1 | 背景：无障碍越来越重要 |
| S2 | 问题：开发者忽视辅助技术用户 |
| S3 | 机理：读屏用户逐个元素顺序浏览 |
| S4 | 具体问题：动态变化对读屏用户是障碍 |
| S5 | gap：现有工具检测不到 |
| S6 | 做法一：形成性研究 |
| S7 | 做法二：TIMESTUMP 工具 |
| S8 | 做法三：真实 app 上的评估 |

- **结果句：0 句。数字：0 个。** 摘要完全不报结果。这在 ICSE 被接收的论文中较少见。

### 3. 引言结构（§I）
1. **P1 动机：** 动态内容常被用来提升视觉效果，"these visually appealing techniques should not come at the cost of making apps inaccessible"。并引用 "approximately 15% of the global population ... more than 300 million users that are blind or visually impaired"。
2. **P2 机理与例子：** "the tunnel-like focus provided by screen readers may lead to unawareness of dynamic changes occurring elsewhere on the screen"。例子是错误通知；Android 提供 live region 机制，但 "developers often neglect using proper accessibility attributes"。
3. **P3 现有方法缺陷 + gap：**
   - "Earlier studies and guidelines addressing software accessibility have only scratched the surface of this critical issue."
   - gap 句："Dynamic changes have been neglected from prior studies and tools that rely on screen captures from an app to detect accessibility issues [8]–[10]. GUI crawlers and app explorers typically capture screenshots of an app under test after it is in stable conditions by waiting for certain amount of time [11], [12]. Unfortunately, these approaches fail to capture app states during the entire rendering process, overlooking changes that occur over time on the screen. Consequently, they are not capable of detecting accessibility issues caused by dynamic contents."
4. **P4 本文做法：** 先做形成性研究，再做 TIMESTUMP，"comprises an automated crawler, randomly exploring diverse app states and capturing data before, during, and after each action"。用研究得到的模式定位问题并可视化。
5. **P5 贡献列表。**

- **动机例子：** §II Fig.1，"I Am" app（下载量 500 万以上）。关闭按钮出现在已浏览过的区域，又没有标 liveRegion，所以不会被播报。

### 4. RQ 原文（§V）
> "RQ1. How accurate is TIMESTUMP in detecting dynamic content changes and different categories of accessibility issues?
> RQ2. How do the issues reported by TIMESTUMP impact the screen reader users?
> RQ3. What is the performance of TIMESTUMP?"

| RQ | 数据 | 指标 |
|---|---|---|
| RQ1 | 30 个真实 app，130 个动作。group1：10 个人工确认有动态内容的 app；group2：从先前研究中随机选的 20 个 app。另用 5 个 app 的 15 个状态验证数据采集是否准确 | 作者用 TalkBack 人工判 TP/FP → precision；人工建真值找 FN → recall；逐 app 表（Table I）。总体 485 个真值问题，TP 445、FP 29、FN 40，Precision 0.94、Recall 0.92 |
| RQ2 | 从 RQ1 随机选 3 个 app（P8、G1、G7）；10 个自主完成任务 + 5 次访谈；8 位盲人测试者 | 用户确认率："Of the 30 issues identified, users directly confirmed 25, yielding a confirmation rate of 0.83."，外加定性发现 |
| RQ3 | RQ1 中的运行 | 各阶段耗时：Phase1 平均 167 秒（2 个状态）；Phase2 约 66 秒/动作（其中约 20 秒用于导出和传输数据）；Phase3 约 7.5 秒/动作 |

### 5. Contributions 原文（§I）
> "• The first study on accessibility issues arising from dynamic content changes in Android apps.
> • The introduction of the first automated crawler capable of capturing dynamic content changes, complemented by the creation of the initial dataset cataloging such behaviors.
> • The development and public release of the first automated tool, named TIMESTUMP, designed for localizing and detecting accessibility issues related to dynamic content changes in Android apps [13].
> • An empirical evaluation on real-world apps, corroborating the effectiveness of TIMESTUMP in detecting accessibility issues induced by dynamic screen changes.
> • A user study involving blind participants to assess the impacts of dynamic screen change on app accessibility."

### 6. 范围怎么划定
- **形式化定义：** "in Android apps, dynamic content changes encompasses any modifications to the hierarchical representation of elements, i.e., a tree of AccessibilityNodeInfos, in a rendered window. These modifications include adding, removing, or changing attributes of elements."（§III-A）
- **排除对读屏不可感知的变化：** "changes in attributes such as size and color, which are not perceptible by screen readers, do not impact their perception of the app."
- **排除无用户动作触发的变化：** "we examined dynamic content changes following action execution or screen transition. However, ad-related pop-ups or random rating requests may appear without user actions."（§VI）
- **持续变化不等：** "In instances of continual changes, such as animations or ads, a timeout period is implemented to bypass waiting."
- **只看前台窗口（失败分析中承认）：** "ADB allows us to capture the AccessibilityNodeTree of the foremost window only".

### 7. 数据 / 基准构造
- **形成性研究：** "two authors conducted an empirical analysis of 50 Android apps ... each app selected had a minimum of 1 million downloads"。人工探索加录屏，"iterative open-coding" 得到 5 类动态变化。用户访谈：选 4 个 app、设计 5 个任务、3 位盲人参与者（通过 Fable 平台招募，用 think-aloud 方法）。
- **评估集：**
  - group1："the authors installed top rated apps ... manually explored each app, looking for dynamic content. They captured a VM snapshot of each app at that state, with the accessibility focus set on the target element such that performing the action on the target element results in the dynamic change."
  - group2："we set the crawler to automatically get VM snapshots from two random unique states of the app."
- **真值怎么建：** "The ground truth was manually created due to the lack of preexisting datasets. To validate the manual construction of the ground truth, two authors independently reviewed the snapshots, including the AccessibilityNodeInfo tree and AccessibilityEvents ... Subsequently, they engaged in discussions to ensure agreement"。原文没有报一致性系数。
- **真实 vs 合成：** 全部是真实 app，没有合成或注入。
- **划分（与我们的 app-disjoint 划分相关）：** "For rigorous testing, we used different sets of apps for our formative studies, accuracy evaluations, and tool assessments."（§VI Internal Validity）

### 8. 基线
- **没有基线比较。** 理由是现有技术都做不了："However, no technique tackles the challenges of dynamic content changes."（§VII）
- 相关工作部分逐一说明 web 和 mobile 现有工具为什么覆盖不到，例如 "they overlook real-time changes, like unnannounced buttons appearing in previously explored areas"。
- **候选/定位是否给定：**
  - group1 等于给定目标：快照时 "accessibility focus set on the target element"；
  - group2 是随机状态，要自动枚举所有可交互元素；
  - 工具内部用 Window_Content_Changed 事件源作为 "the initial set of candidate elements"。

### 9. 指标与统计
- **指标：** Precision = TP / 全部检出，Recall 基于人工真值。表中 "# Issues" 列等于 TP+FN，即真值数。
- **没有的东西：** 显著性检验、置信区间、重复运行，原文都未见。
- **参数：** 5 秒内无内容变化事件即视为稳定："if none occur for more than 5 seconds, it captures that final state ... The waiting time can be configured to be as long as necessary, or even adaptive"。

### 10. 真实世界评估怎么报
- **规模：** 30 个 app（下载量从 10 万以上到 10 亿以上不等）、130 个动作、485 个真值问题。
- **报法：** precision 和 recall 都报，且逐 app 列出（例如 G9 recall 只有 0.25，P10 为 0.55，都如实保留）。
- **开发者确认或修复数：原文未见。** 改用盲人用户确认：25/30（0.83）。
- **数字量级：** 总体 0.94 / 0.92，但单个 app 的样本量从 1 到 101 不等。

### 11. 失败分析 / Threats 的写法
- **工具失败的两大主题：**
  1. 标识不足，只能按坐标边界匹配："its unique identification relies solely on its screen bounds. However, when an action triggers a layout modification, the element's screen bounds also change, leading TIMESTUMP to mistakenly interpret this as an appearing element, thus generating a false positive."
  2. 多窗口："when the screen displays multiple windows, such as step-by-step guidelines overlaid on the main app ... This limitation contributes to both false positives and false negatives."
- **用户研究暴露的不足：**
  - Reverting Changes："top views move up as users navigate toward the bottom. As soon as they attempt to navigate back to those top elements, the views are restored to their original position, and users do not perceive any problem."
  - 另有 Severity、Navigation Order 两点。
- **Threats：**
  - 完整性："Although our initial findings were extracted from three interviews, the subsequent user study in RQ2 reaffirms the validity of our conclusions."
  - 实现缺陷的缓解："we utilized the latest version of third-party tools, conducted Github code reviews, and tested on varied apps."

### 12. 对我们最有用的启示
1. **gap 句几乎可以平移过来**（§I P3）："tools that rely on screen captures ... capture screenshots ... after it is in stable conditions ... fail to capture app states during the entire rendering process"。这正是我们"截图法分不清跑马灯、滚动露出一半和真截断"的论点：时间维度和交互维度的证据，单张静态截图里没有。可以引用 TIMESTUMP 作为"时序证据不可或缺"的先例。
2. **评估设计可直接借鉴**（§V-A）：
   - group1 是"人工选好的状态，并把焦点设在目标元素上"，等于给定候选；group2 是"随机状态"，等于野外。
   - 对我们 RQ4：注入基准对应 group1 式的受控样本；84 对 fold/unfold 原版页面对应 group2 式的野外样本。precision 和 recall 都报，并给逐 app 表。
   - 用"不同 app 集合分别用于形成性研究、准确率评估和工具评估"来支撑我们 dev/test 按 app 不重叠的划分。
3. **自家的规则方法不必完美，诚实的失败主题本身就是内容**（§V-A 失败分析）。它的两个失败主题和我们一一对应：
   - "只能按 bounds 匹配导致误报" ↔ 固定区域 vs 节点跟踪；
   - "只抓到最前台窗口" ↔ 浮层遮挡；
   - "Reverting Changes" ↔ 滚动露出一半。
   这说明一个规则型工具配合清楚的失败分析就能发 ICSE。我们的 verifier 作为评估中的一个小方法即可，不用打磨到完美。
4. **等待和超时协议**（§IV-B）："5 seconds" 静默窗口，"timeout ... for continual changes, such as animations or ads"，等待时间可配置。我们处理跑马灯和动画时可以照此写清楚等待协议和超时，并像它的 RQ3 一样报各阶段耗时。
5. **没有开发者确认时，用人工确认代替**（§V-B）："users directly confirmed 25, yielding a confirmation rate of 0.83"。我们真实世界的数字小（19 个开源真截断、16 个商业截断），可以学它：报"人工复核确认 x/N"，加逐案例表，加用户或专家影响分析。不必硬凑开发者修复数。另外它的摘要一个数字都没有也被 ICSE 接收，说明摘要可以把重点放在问题和方法上；但我们是基准论文，仍建议放 2–3 个关键数字。

---

## 横向对照：三篇论文分别回答我们的哪个开放问题

| 我们的开放问题 | DroidFixBench | PinATA | TIMESTUMP |
|---|---|---|---|
| 候选区域怎么给 | 给定语句级定位，是 APR 惯例 | 给定分步测试用例，agent 自己定位 | group1 把焦点设在目标元素上，group2 用随机状态 |
| 基线要多完整 | 5 个，照原文默认设置，不补强 | 只有自建极简基线 | 不做基线，论证没有可比技术 |
| 自家规则要不要做完美 | 不适用 | PinATA 的局限分类即贡献 | 规则工具 + 诚实的失败主题 |
| 关键指标 | plausible / correct / overfit | Spec / Sens + Type III（SMER / TruAcc） | Precision / Recall + 用户确认率 |
| 注入真实性怎么论证 | 算子来自实证故障类别；定位为"更简单"的一端 | 专业测试人员写用例；失败用例由真实用例改写并经专家复核 | 全部真实，没有合成 |
| 小数字怎么报 | 写成 x/N，加并集数字和复杂度表 | 逐 app 分开报 | 逐 app 表 + 0.83 确认率 |
| autonomous agent 怎么评 | OpenHands 限定为与其它基线相同的输入 | 重置状态、temperature 0、多个 LLM、轨迹 + 失败步骤对齐 | 不适用 |
| 统计 | κ、抽样按 90% 置信 / 5% 误差，无显著性检验 | 无，每配置跑一次 | 无 |