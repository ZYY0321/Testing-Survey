# 三篇论文结构化笔记：SUDFinder（TSE 2026）、VisionDroid/Trident（TSE 2025）、UI-Lens（CVPR 2026）

三个 TXT 文件我都完整读完了：SUDFinder 共 2388 行，VisionDroid 共 2074 行，UI-Lens 共 1022 行。

**引文怎么处理的：**
- 引号里都是从 TXT 原样复制的英文。我只做了一处处理：PDF 转文本时行尾断词留下的连字符（如 "press-\ning"）我把词接回去了（"pressing"）。原本就带连字符的词（如 non-crash）保持不变。
- 文中没有的内容写"原文未见"。
- UI-Lens 的 TXT 里没有附录（Appendix A–E），附录里的内容我无法核实。

**原文自身的矛盾（引用前要注意）：**
- **VisionDroid 文件的内容其实是 arXiv v2 版。** 工具名叫 **Trident**，标题是 "Seeing is Believing: Vision-driven Non-crash Functional Bug Detection for Mobile Apps"，全文没有出现 "VisionDroid"。
- **Trident 摘要把 precision/recall 写反了。** 摘要写 "14%-112% and 108%-147% boost in average recall and precision"；正文 RQ1 写的是 precision 提升 14%–112%、recall 提升 108%–147%。
- **Trident 引言把新 bug 写成了 crash bug。** 引言写 "detects 43 new crash bugs"，但摘要和 RQ3 都说是 non-crash。
- **Trident 鸿蒙实验的 precision 正文和表格对不上。** Table IV 写 Harmony 是 0.69（13/19），正文却写 "the precision in Harmony OS is 0.60"。
- **SUDFinder 对 ITDroid 前后说法不一。** II-C 说 "ITDroid was excluded"，但 RQ7 又把 ITDroid 当基线比较了。
- **UI-Lens 引用了一个不存在的章节。** 文中写 "balanced 1:1 positive-to-negative ratio (as described in Sec 3.3)"，但正文没有 3.3 节。

---

# 论文一：SUDFinder — "Spotting Setting-Related UI Display Bugs in Android Apps"（IEEE TSE，arXiv 2607.04120）

## 1. 研究问题与定位

**一句话：** 系统设置（深色模式、字号、语言、旋转等）变化后，Android UI 显示会出错（SUD bug）。论文先做实证研究，归纳出触发模式；再把这些模式写成跨设置的"组件关系一致性"oracle，用"注入测试 Activity、逐个渲染 XML 布局"的方式检测这类 bug。

**论文类型：** 混合型，"实证研究（RQ1–4）+ 工具（RQ5–8）"，以工具为主。实证部分的作用是为 oracle 的设计提供依据。

## 2. 摘要

**摘要全文：**
> "Android provides a wide range of system settings that allow users to control the runtime behaviors of apps, such as screen rotation and UI display. However, setting-related bugs occur when developers do not fully align their apps with the extensive range of system settings that users can define. These bugs can commonly affect apps' UI, causing setting-related UI display (SUD) bugs that negatively impact user experience. While existing research has explored automated detection of SUD bugs, these approaches often suffer from false negatives. This limitation stems from an incomplete understanding of how app components should adapt UI elements to diverse system settings. To address this gap, we conducted an empirical study to identify common patterns of unexpected setting adaptations that result in SUD bugs. These patterns then served as the test oracle for our proposed automated tool, SUDFinder. To ensure the test coverage, SUDFinder injects a test activity to visually render the XML configuration files of each UI page. We evaluated SUDFinder on 29 popular, open-source apps on F-Droid and found that it effectively identifies 98 previously unknown SUD bugs, achieving a precision of 0.76. So far, 67 have been confirmed and 37 have been fixed by the app developers."

**逐句功能（共 10 句）：**

| 句 | 功能 |
|---|---|
| S1 | 背景：Android 提供了大量系统设置 |
| S2 | 问题来源：开发者没有适配好设置，就会产生 setting-related bug |
| S3 | 定义研究对象：SUD bug，并指出它影响用户体验 |
| S4 | 现有工作缺陷：漏报（false negatives） |
| S5 | 缺陷根因：对"组件应如何适配设置"理解不完整 |
| S6 | 本文做法一：实证研究，找出常见模式 |
| S7 | 本文做法二：把模式作为 test oracle |
| S8 | 本文做法三：注入 test activity，保证覆盖率 |
| S9 | 结果：29 个 app，98 个新 bug，precision 0.76 |
| S10 | 实际影响：开发者确认 67 个，修复 37 个 |

- **结果部分：** 2 句（S9–S10）。
- **数字：** 5 个（29、98、0.76、67、37）。
- **结构特点：** 没有和基线比较的数字，也没有报 recall。

## 3. 引言结构（Section I）

**P1 规模动机：** 引用文献说明 XML 用得很多："an average of 25,991.6 XML elements across 663.1 layout files per app"。

**P2 定义问题并给出普遍性：** "We refer to these as Setting-Related UI Display (SUD) bugs." 普遍性数字："accounting for 20.3% (218/1074) of the real-world setting-related bug dataset."

**P3 动机例子：** Signal-Android #11258，深色模式下文字白、背景没变，导致看不清（Fig.1/2）。

**P4 为什么难，为什么需要自动化：** 搜索空间大，手工测试费时费力。"Consequently, there is a pressing need for an automated approach to detect SUD bugs and alleviate the burden of manual testing"

**P5 两大挑战：** "covering all potential UI components and establishing a robust test oracle."

**P6 现有方法缺陷，按静态/动态两类分述：**
- 静态方法："However, the above approaches do not target SUD bugs, which are primarily located in XML files and involve the hierarchical structure of XML elements and attribute configurations"
- 动态方法："relies on random testing, which is inefficient and can require prohibitively long execution times to achieve high coverage of all UI components. Moreover, the test oracles are incomplete in covering the expected adaptations of system settings, resulting in false negatives."

**P7 Gap 句与本文做法：**
- Gap 句："To bridge the aforementioned research gap, we conducted an empirical study based on real-world SUD bugs."
- 先承认局限、再用实证数据辩护："Although this process ignores the app code that might dynamically change the app's UI, we have empirically found that SUD bugs are commonly incurred because app developers fail to adapt the XML configuration files of UI components across different system settings (see Section III)."

**P8 结果预告：** 98 bugs，precision 0.76。"SUDFinder uncovers 51 bugs that cannot be detected by state-of-the-art approaches"；67 confirmed，37 merged。

**P9 贡献列表**（见第 5 节）。

另外，Section II-C 用同一个 Signal 例子逐个跑基线（SetDroid、dVermin、GPT-4o），说明它们在"测试生成"和"oracle"两方面都失败。这一节起到"动机实验"的作用。

## 4. RQ 原文与回答方式

**实证部分（Section III）：**
> "• RQ1. What are the common bug-triggering patterns of SUD bugs?
> • RQ2. Where are SUD bugs commonly located in apps' code?
> • RQ3. What are the consequences of SUD bugs?
> • RQ4. Do app users consider SUD bugs important?"

**评估部分（Section V）：**
> "• RQ5. How effective is SUDFinder in detecting SUD bugs?
> • RQ6. How do the MLLM module and test app generation strategy each contribute to bug detection?
> • RQ7. How does the test oracle contribute to the bug detection?
> • RQ8. Can MLLMs be directly used to detect SUD bugs?"

| RQ | 数据 | 指标 / 输出 |
|---|---|---|
| RQ1 | 308 份 SUD 报告（Sun 等的 218 份 + 新收集 90 份），两位作者人工开放编码 | 分类体系（T1.1–T1.4、T2.1–T2.3）及各类计数 |
| RQ2 | 同上 | 位置计数：XML 188 个，app code 120 个 |
| RQ3 | 同上 | 功能性 168 / 非功能性 140；crash 只有 22 个 |
| RQ4 | 15 个项目各取 1 份报告，在 AMT 上做问卷，60 份有效回答 | 5 分 Likert；功能性 4 分及以上占 62.0%，体验 4 分及以上占 59.4% |
| RQ5 | 29 个 F-Droid app | TP/Total = precision（98/129 = 0.76）；重复 3 次；TP 根因分析；FP 分析 |
| RQ6 | 同上 | 消融：去掉 LLM 文本生成（nollm）；把 XML 注入换成随机探索（SUDFinderr）；换 MLLM（Qwen-VL、GLM-4.1V）；比较 TP 数、precision、TP 重叠 |
| RQ7 | 同上 | 与 SetDroid、dVermin、ITDroid 比较 TP/Total；做 TP 互补/重叠分析 |
| RQ8 | 随机探索得到 174,000 张截图，抽样后每个 MLLM 435 张 | TP/Total（GPT-4o 0.09、Qwen-VL 0.21、GLM 0.12）；FP 案例分析；token 开销 |

## 5. Contributions 原文

> "• To the best of our knowledge, we conducted the first empirical study on SUD bugs to understand the common code patterns and bug manifestation.
> • We proposed SUDFinder, an approach that relies on both XML code and dynamic information to detect SUD bugs in Android apps.
> • We systematically evaluated the effectiveness and usefulness of SUDFinder. The results show that SUDFinder can effectively help detect previously-unknown SUD bugs, while receiving positive feedback from app developers."

Discussion 中另有一段 "Contribution to Research / Practice"，其中说到 "we release the labeled dataset of 308 SUD bugs, which practitioners can use as regression cases and researchers can use as an evaluation benchmark."

## 6. 范围与边界

**明确只做 T1，并逐项说明不做 T2 的理由（IV-A Overview）：**
> "SUDFinder primarily focuses on T1 bugs, as they account for 72.1% in the empirical dataset."
> "We do not cover T2 bugs: T2.2 (19 bugs) and T2.3 (19 bugs) are already addressed by existing data-loss detectors [8], [9], [14] and ITDroid [23] respectively, so we do not re-implement them; T2.1 (48 bugs) requires reasoning over UI semantics across user-event sequences, a technical direction orthogonal to our XML-structure-based analysis, and given its small proportion (48/308) we leave it as future work."

**防止范围太小（用实证说明 gap 足够大）：** 现有工作 "only cover T1.2 and T1.4 bugs, failing to handle T1.1 and T1.3 SUD bugs, which account for 66.2% (147/222) of the T1 SUD bugs."（III-F）

**关键词收窄到 UI 显示类设置：**
> "While Sun et al. [2], [3] employed a broad set of keywords encompassing all system settings, we focus specifically on UI display-related settings"

**承认只做 XML、不覆盖代码里的动态修改：**
> "Although this process ignores the app code that might dynamically change the app's UI"

在 RQ7 中把这一点具体化为：SetDroid 发现的 5 个 crash 和 5 个系统事件触发的 bug，SUDFinder 测不到，"because the bug detection process does not involve system/user events."

## 7. 数据与基准构造

**实证数据来源：**
- 已有数据集：Sun 等的 1,074 个 setting bug，其中 218 个 SUD。
- 补充收集：GitHub REST API 爬取 937 个项目 → 筛出关闭的 bug 报告超过 200 份的项目，剩 61 个 → 人工排除 demo 后剩 58 个 → 共 85,479 份报告 → 四组关键词同时命中，得 6,076 份 → 按 label 过滤，剩 1,247 份 → 人工检查后得 90 份有效报告 → 合计 308 份。
- 纳入规则："We retained only the bug reports where the reporters or developers explicitly stated that changing system settings is a necessary condition for triggering the failures. Bug reports that just mention settings are excluded."
- 信息不足时动手复现："When the bug reports lacked definitive clues, we reproduced the failures by following their described steps to verify whether they reflect SUD defects."

**标注方式：**
> "Initially, we took a random sample of 154 bug reports, representing 50% of our empirical dataset. Two authors, each with two years of experience in Android app development, independently examined ... A preliminary taxonomy was developed ... with any disagreements resolved through meetings."

注意：没有报告 Cohen's kappa 等一致性系数（原文未见）。

**评估对象：**
- 筛选：F-Droid 共 4,037 个 app → 按"超过 2,000 star、最近有提交、开源"筛出 193 个 → 排除后得 29 个。
- 关键排除项是 "(1) the app was included in the empirical study dataset [2], [3] to avoid overfitting our evaluation results"。这相当于实证集和评估集按 app 不相交。
- 其余排除项：模拟器装不上或跑不了、游戏、玩具或重复 app、"the app cannot run after the test activity injection"。

**真实与合成：**
- 原文没有人工注入缺陷的合成基准，评估全部在真实 app 上做。
- 但方法里有两处"人造输入"，作者都单独做了论证：
  - **（a）注入 test activity 强制渲染 XML：** "There are potential threats that the process may not accurately recover the visual appearance of the UI page under test, leading to false positives and negatives. Currently, we have not identified any false positives."
  - **（b）MLLM 生成占位文本：** 用消融说明它的贡献，"24 SUD bugs are located in the texts generated by MLLM"（IV-B）。RQ6 里又说 nollm 版本漏掉了 38 个 TP（两个数字原文就不同）。
- 划分方式：没有 train/test 划分（原文未见），只有"实证集 app 与评估 app 不重叠"。

## 8. 基线

**选择标准（RQ7）：**
> "we compare SUDFinder with baselines whose tools are publicly available and capable of running on API level 35, the latest Android framework version on December 2024."

选了 SetDroid、dVermin、ITDroid；另外把 MLLM 作为一个独立的 RQ8。

**排除哪些、为什么（II-C）：**
> "SetChecker was not included because it focuses on setting-related bugs caused by problematic Android API invocations, which do not align with our use case. ITDroid was excluded as it specifically targets setting-related bugs resulting from different language settings, which is not relevant to the scenario illustrated in Figure 1. AccessiText was omitted because its code is unavailable."

（这里说的是动机例子中排除 ITDroid，但 RQ7 又用了 ITDroid。）

**适配与公平：**
- dVermin："We followed the original configuration of dVermin to conduct experiments."
- SetDroid 被限制了，而且没有补强："We did not configure SetDroid to detect SUD bugs that manifest as unexpected differences when settings are not restored, since SetDroid does not account for the expected UI adaptation related to T1 bugs."
- 动机实验中替基线绕过登录："we used manual scripts to bypass the login functionality when needed, ensuring a fair evaluation."
- 语言设置沿用 ITDroid："We use the same evaluation setup as ITDroid except for the language settings."
- Threats 中写："We also followed the evaluation settings of baselines when conducting experiments."

**MLLM 基线有补强，在 prompt 里给了分类规则（RQ8，Table VII）：**
> "Following the methodology described in [28], we designed the prompt by (1) providing the relevant rules and (2) giving the screenshot of the current page. We asked the MLLM to identify the location of the bug and briefly explain the rationale behind its judgment."

**候选/定位是否给定：** 没有给定。
- SUDFinder 自己枚举所有组件对 (u1, u2)。
- MLLM 只拿到整页截图，要自己定位。
- 截图是用随机探索得到的，再抽样："we randomly sampled 5 screenshots for each combination of application and system setting ... ensuring that the pixel difference between screenshots exceeded 10%"

**FP 根因：** 单张截图、没有对照基线截图。
> "The root cause of both false positives is that the MLLM reasons solely over the post-setting screenshot without any baseline comparison, making it unable to distinguish setting-induced regressions from pre-existing, by-design layout behaviours."

## 9. 指标与统计

- **指标：** 只有 precision（TP/Total），以及 TP 数和工具之间的 TP 重叠。没有 recall，因为真实 app 里的 bug 全集未知（原文没有明说，但没算 recall）。
- **分类明细：** 按 Color / Alignment / Distance / Containment 分列（Table VI）。
- **重复次数：** "We conducted three independent repetitions on the 98 true positives identified by SUDFinder. The results show that 95 were consistently detected across all three runs"。Threats 中："We repeated the experiments three times to mitigate this threat."（针对 MLLM 不确定性）
- **显著性检验、置信区间：** 原文未见。
- **成本：** 报了 token 开销（每个 TextView 平均 463.8 tokens；MLLM 基线每张图 2,434–6,496 tokens）。
- **阈值：** 有来源，"follow the practice of Fazzini et al. [40] by setting thresholds th and tv to 10% of the screen's width and height".

## 10. 真实世界评估怎么报

- **规模：** 29 个 app。"SUDFinder detected 129 bugs in 11 subjects, among which 98 are true positives (i.e., the precision is 0.76)."
- **TP 判定方式：** 人工复现。"A bug report is considered as a true positive (TP) if we can observe unexpected visual effects that can affect apps' visual consistencies and functionalities based on the above reproduction steps, otherwise we consider it as a false positive (FP)."
- **开发者反馈：** "So far, 67 bugs have been confirmed and 37 bugs have been merged by the app developers"，并引用一条开发者原话。
- **报了 precision，没报 recall；**另外给出"基线测不到的 TP 数"（51 个）。
- **数字量级：** 两位数到一百多（98/129）。基线只有 10–17 个 TP。

## 11. 失败分析与 Threats 写法要点

- **TP 根因归类：** 两大根因占 69.4%（硬编码固定值 45 个；用错属性 23 个）。其中一例正好是截断："the view becomes partially invisible when the font size is set to the largest, due to the hard-coded attribute android:layout_height="36dp""。
- **FP 分析：** "The main reason is that the breakage of UI style consistency did not affect the app's functionality or disrupt the visual consistency."
- **FN 分析：** 用 Fig.14 说明，"the visual content boundary extends beyond the edit text, and the extended part is invisible."
- **Threats 分四段：** Empirical Dataset Selection / Evaluation Subject Selection / Subjectivity of Manual Inspections / Non-Determinism of MLLM。典型句：
  > "To reduce errors in manual process, two authors collaborated to reach a consensus, ensuring consistency. Additionally, we sought feedback from the original app developers and have made both empirical and evaluation datasets available on our project website."
  > "While the combined dataset may still not cover all the most recent SUD bugs, our experimental results demonstrate that the insights gained from it are effective in detecting previously unidentified SUD bugs in actively maintained apps."

## 12. 对我们最有用的启示

1. **范围界定：主类占比 + 逐项给出不做的理由。** 他们用"T1 占 72.1%"选定范围；不做的 T2 子类逐个说明，要么"已有工具覆盖"，要么"技术方向正交且占比小（48/308）"（IV-A）。我们可以照写："true clipping vs scroll peek / marquee / occlusion"是核心；遮挡、动态内容等写成"只作为反例诊断，不作为检测目标"，并给出各自在 47+125+20 个真实案例里的占比。这直接回答"范围太大还是太小"。

2. **把 MLLM 失败归因到"缺少对照证据"，和我们 RQ3 的"缺证据 vs 误用证据"对得上。** RQ8 原文："the MLLM reasons solely over the post-setting screenshot without any baseline comparison, making it unable to distinguish setting-induced regressions from pre-existing, by-design layout behaviours." 还有一个 MLLM 把底栏 "Acces..." 截断误报的案例，作者指出那是 "an inherent overflow-handling mechanism of the component"（V-E）。这是 RQ3 可以直接引用的先例。另外，给 MLLM 的 prompt 带了完整规则表（Table VII），说明"给基线补上领域规则"在 TSE 上被接受。我们的 GPT dual-crop judge 可以作为"补强版基线"来报。

3. **基线选取标准写成一句可执行规则，排除项逐个给理由。** 例如 "publicly available and capable of running on API level 35"，再写 "SetChecker ... do not align with our use case ... AccessiText was omitted because its code is unavailable"（II-C、V-D）。我们的 dVermin-style、ReFLAIR-style 是复刻版，可以写 "no ArkUI implementation available; we re-implement the core oracle"，并说明哪些配置沿用原文（对应他们的 "followed the original configuration"）。这回答"基线要多完整"。

4. **真实世界小样本的报法。** 只报 precision 和 TP/Total，再加开发者 confirmed/merged，加"基线测不到的 TP 数"，加三次重复中有多少个稳定检出（95/98），不报 recall（V-B）。我们的 15 个复现页 / 16 处截断、84 对折叠页，可以用 TP/Total 加逐例表来报，并像他们一样写 FP 和 FN 的典型案例。

5. **评估对象与实证集 app 不相交，防过拟合。** 原文："the app was included in the empirical study dataset ... to avoid overfitting our evaluation results"（V-A）。这支持我们按 app 划分 dev/test，并可以进一步写明 RQ4 的 app 和 benchmark 的 46 个 app 不重叠。

---

# 论文二：VisionDroid（文件内工具名为 Trident）— "Seeing is Believing: Vision-driven Non-crash Functional Bug Detection for Mobile Apps"（TSE 2025，arXiv 2407.03037v2）

## 1. 研究问题与定位

**一句话：** 用多智能体 MLLM（Explorer / Monitor / Detector）边探索 app，边根据截图序列推断功能逻辑 oracle，检测 non-crash 功能 bug。

**论文类型：** 工具型。评估部分用了"既有数据集 + 新收集的真实数据集 + 注入数据集"，再加上 Google Play 实测。

## 2. 摘要

**摘要全文：**
> "Mobile app GUI (Graphical User Interface) pages now contain rich visual information, with the visual semantics of each page helping users understand the application logic. However, these complex visual and functional logic present new challenges to software testing. Existing automated GUI testing methods, constrained by the lack of reliable testing oracles, are limited to detecting crash bugs with obvious abnormal signals. Consequently, many non-crash functional bugs, ranging from unexpected behaviors to logical errors, often evade detection by current techniques. While these non-crash functional bugs can exhibit visual cues that serve as potential testing oracles, they often entail a sequence of screenshots, and detecting them necessitates an understanding of the operational logic among GUI page transitions, which is challenging traditional techniques. Considering the remarkable performance of Multimodal Large Language Models (MLLM) in visual and language understanding, this paper proposes Trident, a novel vision-driven, multi-agent collaborative automated GUI testing approach for detecting non-crash functional bugs. It comprises three agents: Explorer, Monitor, and Detector, to guide the exploration, oversee the testing progress, and spot issues. We also address several challenges, i.e., align visual and textual information for MLLM input, achieve functionality-oriented exploration, and infer test oracles for non-crash bugs, to enhance the performance of functionality bug detection. We evaluate Trident on 590 non-crash bugs and compare it with 12 baselines, it can achieve more than 14%-112% and 108%-147% boost in average recall and precision compared with the best baseline. The ablation study further proves the contribution of each module. Moreover, Trident identifies 43 new bugs on Google Play, of which 31 have been fixed."

**逐句功能（共 11 句）：**

| 句 | 功能 |
|---|---|
| S1 | 背景：GUI 视觉信息很丰富 |
| S2 | 由此带来测试挑战 |
| S3 | 现有方法缺陷：缺 oracle，只能测 crash |
| S4 | 后果：non-crash bug 被漏掉 |
| S5 | 难点：要看截图序列，要理解页面跳转逻辑 |
| S6 | 提出 Trident |
| S7 | 三个 agent |
| S8 | 解决的三个挑战 |
| S9 | 主结果：相对最佳基线的提升幅度 |
| S10 | 消融 |
| S11 | 真实世界：43 个新 bug，31 个已修复 |

- **结果部分：** 3 句（S9–S11）。
- **数字：** 6 个（590、12、14%-112%、108%-147%、43、31），另有文字形式的 "three agents"。
- **写法特点：** 主结果报的是"相对最佳基线的提升百分比"，不是绝对值。（而且 precision/recall 的顺序和正文相反，见开头说明。）

## 3. 引言结构（Section I）

**P1 普遍性与严重性：**
- "According to our statistics on over 100,000 GitHub issue reports from 2021 to 2024, approximately 61.3% describe non-crash functional bugs, with 47.7% of them tagged as "important"."
- 配一个新闻例子：新西兰加油站支付故障。

**P2 观察、例子与现有缺陷：**
- 观察："many non-crash functional bugs reveal clear visual cues"，例子见 Fig.1（排序错误、wishlist 不显示）。
- 现有缺陷："most of them are typically designed to identify specific types of bugs (e.g., display [11], game glitches [13]). What makes it worse is that all of them require either a set of rules that are easy to be out of date, or a large amount of training dataset which takes much human effort for annotation."
- Gap 句："This specialization leaves a gap in the testing landscape for a more generalized, lightweight and intelligent approach that can adapt to the diverse challenges of mobile app testing especially for non-crash bugs."

**P3 本文做法：** 提出 Trident，介绍三个 agent。

**P4 三个挑战及对应设计：** 视觉与文本对齐；面向功能的探索；oracle 推断（functionality-aware CoT）。

**P5 结果预告：** "resulting in 50%-72% precision and 42%-52% recall"；187 个 app 中 "detects 43 new crash bugs with 31 of them being fixed and 12 of them being confirmed"。

**P6 贡献列表。**

## 4. RQ 原文与回答方式（Section III）

> "• RQ1: (Coverage and bugs detection performance) How effective of Trident in testing coverage and bug detection?
> • RQ2: (Ablation Study) What is the contribution of the (sub-) modules of Trident for coverage and bug detection performance?
> • RQ3: (Usefulness Evaluation) How does our proposed Trident work in real-world situations?"

| RQ | 数据 | 指标 |
|---|---|---|
| RQ1 | baseline 数据集 131 个 + GitHub 数据集 387 个 + 注入数据集 72 个，共 590 个，三个数据集分别列表 | Activity 覆盖率、Code 覆盖率、Rep（报告数）、Bug（真 bug 数）、P、R |
| RQ2 | 同上 | 8 个去模块变体，指标同上；另做示例数量的敏感性分析（Fig.9，4 个示例最好） |
| RQ3 | 随机选的 187 个 Google Play 热门 app | 检出数（102 个，分布在 74 个 app）、新 bug 数（43 个）、fixed/confirmed（31/12）、开发者反馈 |
| Discussion | iOS 和 HarmonyOS 各 10 个开源 app | Code 覆盖率、报告数、真 bug 数、Precision |

## 5. Contributions 原文

> "• The pioneering work to formulate the non-crash functional bugs detection problem to an interactive multi-modal question & answering task, enabling the MLLM to identify bugs by comprehending GUI visual information and functional logic.
> • A vision-driven automated GUI testing approach Trident which includes a vision-driven explorer, process-aware monitor, and function-aware detector to identify non-crash functional bugs through MLLM.
> • Effectiveness and usefulness evaluation of the Trident in real-world apps with practical bugs detected and confirmed (Section IV-A and IV-C)."

## 6. 范围与边界

- **动作空间做了限制：** "Trident supports five basic operational actions: click, input, long-click, check, and scroll, while the less standardized actions such as drag-and-drop or multi-finger gestures are excluded, following existing studies"（II-A）。
- **只做 non-crash 功能 bug**，但范围很宽，没有对 bug 子类做"不做"声明。GitHub 数据集有 9 类（"Page loading failure", "Feedback missing" 等）。
- **平台边界：** 主实验只做 Android；跨平台只是小规模试验，"We will conduct more thorough experiments in the future."
- **有没有防止范围过大的论证：** 原文未见。

## 7. 数据与基准构造

**三个来源：**
1. **baseline 数据集：** "the Odin and RegDroid datasets [25], [26] ... which contains 131 non-crash functional bugs that can be reproduced in our experimental environment."
2. **GitHub 数据集：**
   - 动机是旧数据集过时。
   - 来源：每个类别取最热门的 50 个 app，保留 2024 年 6 月后有更新的，得 437 个 app。
   - 五条筛选标准，包括 "(2) it can run all baselines" "(4) the issue report involve non-crash bug and it can be manually reproduced for validation; (5) the app is not used in the bug example dataset"。
   - 结果："Finally, 83 apps with 387 non-crash bugs remain".
3. **注入数据集（合成部分）：**
   - 动机是防数据泄漏："To avoid potential data leakage issues caused by the use of MLLM and further analyze the bug detection capability of Trident, we construct a third dataset (Injection dataset) through bug injection, which can ensure that MLLM has not learned about these bugs in the open-source repositories."
   - 真实性论证：注入以真实 bug 为蓝本，"We conduct the injection based on the bug description, bug repair code, and bug root cause from GitHub, and implement it following the existing bug injection approach [28]–[30]. Finally, 33 apps with 72 non-crash bugs remain".

**真实与合成如何分开：** 三个数据集在 Table I/II 中分列报告，不合并（"Baseline data / GitHub data / Bug injection data"）。

**合成样本真实性的论证：** 只靠"依据真实 bug 描述、修复代码、根因注入"加"沿用既有注入方法"。没有做合成与真实的统计一致性检验（原文未见）。

**划分方式：**
- 原文未见 train/test 划分。
- 有一个隔离措施：in-context 示例库（200 个 bug）和评估 app 分开，"the app is not used in the bug example dataset. Please note that we follow the name of the app to ensure that there is no overlap between the datasets."

**标注：** 人工复现验证（标准 4）。标注者人数和一致性：原文未见。

## 8. 基线

**12 个基线，分三类：**
- 4 个显示问题检测工具：OwlEyes、NightHawk、dVermin、DiffDroid。
- 6 个逻辑 bug 工具：iFixdataloss、SetDroid、Genie、Odin、Lint、LiveDroid。
- 2 个 MLLM 方法：AppAgent、GPT-4。

**适配方式：**
- 显示类工具和 5 种探索器做笛卡尔积组合："The input of these techniques are screenshots/visual hierarchy files and need to be integrated with automated testing approaches to fetch the required information during the exploration. We respectively pair them with five popular automated GUI testing tools, i.e., random-based tool Monkey [33], model-based tools APE [8] and Fastbot [34], learning-based tool Humanoid [15] and LLM-based GPTDroid [21]."
- 改造 agent 基线："We modify AppAgent by adding a query in its prompt after each test interaction to check for any detected bugs on the page."
- GPT-4 基线："We provided GPT-4 with annotated screenshots of the app. GPT-4 was then tasked with generating actions based on these screenshots and detecting any potential bugs."

**公平性：**
> "we registered separate accounts for each bug that requires login and wrote the login scripts, and during testing reset the account data before each run to avoid possible interference. To ensure fair and reasonable use of resources, we set up the running time of each tool in one app to 50 minutes ... We run each tool 3 times and take the average value as the result to mitigate potential bias"

**是否补强基线：** 部分算补强。给显示类检测器配上了更强的探索器（包括 GPTDroid）；给 GPT-4 提供了带标注的截图。

**候选/定位是否给定：** 不给。端到端探索加检测，算法要自己找到 bug 页面。

## 9. 指标与统计

- **覆盖率：** "we obtain the activity coverage and code coverage ... in which we treat the activities defined in the AndroidManifest.xml file of an Android app as the whole set of activities".
- **检测：** "we report the detected bugs by Trident, true bugs among the detected bugs. Since we know the entire set of bugs, we also calculate the precision and recall of the bug detection."
- **重复：** 3 次取平均。
- **显著性检验、置信区间、标准差：** 原文未见。
- **对比方式：** 用"相对最佳基线提升百分比"呈现，例如 "between 14% (0.72 vs. 0.63) and 112% (0.70 vs. 0.33) precision"。
- **检出集合包含关系：** "all bugs detected by them are also detected by Trident."

## 10. 真实世界评估怎么报（RQ3）

- **规模：** 187 个 app。"Trident detects 102 non-crash bugs in 74 apps, of which 43 bugs in 42 apps are never discovered before. Furthermore, only 9 of these new bugs are detected by Genie [37] and Odin [26]."
- **开发者反馈：** "We submitted these 43 bugs to developers, and all of them have been fixed/confirmed so far (31 fixed and 12 confirmed, none of them rejected)." 并引用两条开发者原话。
- **报的是检出数和确认/修复数，**没有真实世界的 precision/recall（102 个报告里多少是 FP，原文未见）。
- **数字量级：** 两位数。Table III 列出 31 个已修复 bug 的 app、下载量、版本号。
- **HarmonyOS 小实验：** 10 个开源 app，报告 19 个，真 bug 13 个，precision 0.69（正文误写为 0.60）。

## 11. 失败分析、讨论、Threats 写法要点

- **没有专门的 Threats to Validity 节**（原文未见）。也没有系统的失败分析或 FN 分析（原文未见）。
- **优势归因写成三条：** "The advantages of Trident are due to three aspects." 例如 "the baselines mainly rely on the view hierarchy file in which the widgets might have meaningless "text" or "resource-id", hindering them from effectively understanding the GUI pages."
- **消融的解读方式：** "Removing the bugs example (w/o-Bug example) has the greatest impact on the performance, reducing the bug detection performance by 54% (0.33 vs. 0.72) precision and 92% (0.04 vs. 0.52) recall."
- **Discussion 只谈跨平台泛化：** "For platforms like iOS and Harmony OS, where text extraction might not be as reliable or feasible, we adapt Trident by deleting the textual GUI information from the prompts".

## 12. 对我们最有用的启示

1. **注入数据集"防泄漏"的论证可以直接借用，但要比他们做得更扎实。** 他们只说依据真实 bug 的 "bug description, bug repair code, and bug root cause" 注入，并 "following the existing bug injection approach [28]–[30]"（III-A）。我们的 30 个算子可以逐个追溯到 47/125/20 个真实案例的根因，形成"算子 ← 真实根因"映射表。我们还可以补上他们没做的合成/真实一致性对比（参考 UI-Lens 的做法）。
2. **真实与合成分列报告，不合并。** Table I/II 的三列格式（Baseline / GitHub / Injection）可以照搬：真实案例、注入 benchmark、13 对诊断对分开报，防止审稿人质疑"合成拉高了数字"。
3. **自主 GUI agent 的评估方式：** 给通用 agent 加一句检测 query（"We modify AppAgent by adding a query in its prompt after each test interaction to check for any detected bugs on the page"），固定时间预算（50 分钟/app），重复 3 次取平均（III-B/C）。这回答"怎么评估 autonomous agent"。另外，他们把静态检测器和多种探索器组合（检测器 × 探索器），说明"检测"和"探索/定位"可以解耦评估。这和我们"给定目标做候选级验证、与检测解耦"的设定一致：可以把"候选怎么来"作为一个独立维度来报。
4. **HarmonyOS 先例：** Trident 在鸿蒙上只做了 10 个 app 的小实验，并承认 "text extraction might not be as reliable or feasible"（V Discussion）。这正好说明鸿蒙原生 app 在已有工作里基本空白，可以写进我们的 motivation 或 related work。
5. **反面教材：** 他们没有 Threats 节，摘要和正文有多处数字不一致。我们应写完整的 Threats，并核对摘要和正文的数字。

---

# 论文三：UI-Lens — "Assessing General MLLMs' Potential to Automate UI Display Quality Assurance"（CVPR 2026）

## 1. 研究问题与定位

**一句话：** 构建一个由专家标注的商业 app UI 显示缺陷基准（6 类，含 Text Overflow / Cropped Content），系统评估 9 个通用 MLLM/VLM。结论是这些模型在需要细粒度边界理解的任务上接近随机。

**论文类型：** 基准加评测（benchmark / empirical evaluation），不提出方法。

## 2. 摘要

**摘要全文：**
> "The goal of multimodal large language models (MLLMs) is not simply recognition, but visual discernment. This includes the critical capability to distinguish whether content is partially rendered or merely obscured by another element. Current models, which excel at object identification, fundamentally struggle with this ability, limiting their robustness in complex, layered environments. This challenge is acutely evident in User Interface (UI) display defect detection, which requires fine-grained element boundary understanding, missing-content detection, and reasoning about sequential interface semantic consistency. However, the capabilities of multimodal large language models (MLLMs) and vision-language models (VLMs) for detecting UI defect in realistic and complex interfaces have not been systematically validated. To fill this gap, we present UI-Lens, a UI display defect detection benchmark for multilingual UI scenarios. The dataset consists of 4,759 Chinese and 3,392 English interfaces meticulously annotated by design experts, covering six display defect categories. We conduct a systematic evaluation of 9 mainstream models (7 closed-source, 2 open-source). Results show clear shortcomings in current models: for tasks requiring fine-grained element boundary understanding, performance is near-random, with task-average F1 scores of 22.19% and 33.75% on Text Overflow and Container Overlap, respectively; for sequential interface semantic consistency, the task-average F1 score is only 11.44%, indicating severe underperformance. We release UI-Lens to catalyze research toward robust UI display defect detection with fine-grained boundary awareness in realistic interfaces. The dataset is available on this link."

**逐句功能（共 11 句）：**

| 句 | 功能 |
|---|---|
| S1 | 立论：MLLM 的目标是"辨别"，不只是"识别" |
| S2 | 核心能力：区分"部分渲染"和"被遮挡"（与我们 clipping vs occlusion 的区分高度相关） |
| S3 | 现有模型在这一点上不行 |
| S4 | 这一点在 UI 缺陷检测上尤为突出，列出三种所需能力 |
| S5 | Gap：尚未被系统验证 |
| S6 | 提出 UI-Lens |
| S7 | 数据规模与标注方 |
| S8 | 评测规模 |
| S9 | 结果：边界类接近随机（两个 F1），语义一致性 F1 11.44% |
| S10 | 发布目的 |
| S11 | 数据链接 |

- **结果部分：** 1 句（S9，用冒号和分号串起来）。
- **数字：** 9 个（4,759、3,392、six、9、7、2、22.19%、33.75%、11.44%）。

## 3. 引言结构（Section 1）

**P1 立论与偏差：** MLLM 擅长理解正常 UI，但识别缺陷 UI 的能力 "remains critically underexplored"。
- 偏差句："MLLMs, which are fundamentally biased towards what an object is, rather than how it is presented or its contextual state."
- 普遍性：缺陷 "prevalent in complex, large-scale commercial applications"。
- 现有研究的缺陷："existing MLLM research, often focused on tasks like OCR [5, 11, 21] or UI understanding [2, 41, 44] on clean pages, fails to address this pressing challenge."

**P2 任务要求的能力与例子：** "display defects such as Cropped Content can involve only a handful of occluded pixels, whereas Text Inconsistency often demands reasoning across multiple pages or components [14]. These demands place the task beyond the coverage of existing UI benchmarks."

**P3 数据集 gap 句：**
- "The research gap is further exacerbated by the scarcity of realistic, challenging datasets."
- 现有评估依赖 RICO 这类旧数据，"do not adequately capture the diverse styling display defects prevalent in contemporary commercial-grade applications."

**P4 本文做法：** 11 个商业 app，21 台设备；"Because genuine display defect cases are scarce, we collaborated with eight UI/UX design experts to synthesize an additional 1,030 positive examples that closely mimic real display defects"。

**P5 主要发现预告：** Text Overflow 50.04%、Cropped Content 54.07%、Container Overlap 54.14% 的 accuracy "near random guessing"；Seed1.6-Vision 和 Gemini-2.5-Pro 较稳。

**P6 贡献列表。**

## 4. RQ 原文

**原文未见显式 RQ。** 结果以 4 个 Finding 组织（Section 3.2）：
> "Finding 1: Existing models perform poorly on UI display defect detection tasks, with fine-grained tasks dropping to random-guess performance."
> "Finding 2: Models exhibit a pronounced precision–recall trade-off."
> "Finding 3: Fine-grained boundary understanding and sequence-level interface semantic consistency auditing pose severe challenges, while content-absence tasks are relatively manageable."
> "Finding 4: Advanced prompting strategies yield marginal gains, highlighting a fundamental lack of UI cognitive models."

| Finding | 数据 | 指标 |
|---|---|---|
| F1 | 5 个单界面任务（1:1 平衡） | Accuracy（50% 等于随机）、F1 |
| F2 | 单界面加序列 | 按模型平均的 P/R（Gemini 召回 81.41%、精度 56.85%；Seed1.5-VL 精度 75.7%、召回 27.07%） |
| F3 | 各任务 | 任务平均 F1（TO 22.19%、CO 33.75%、CC 42.05%、TI 11.44%、UC 57.78%、ATE 75.24%） |
| F4 | 两个最强模型 × 4 种 prompting 策略 | F1 增益（+0.60 到 +2.48） |
| 错误分析 4.1/4.2 | Gemini-2.5-Pro 的错误 | 6 类错误占比（Minor defect 29.5% 最高） |

## 5. Contributions 原文

> "• We construct UI-Lens, a large-scale, high-quality dataset comprising 4,759 Chinese pages. It is sourced from 11 latest commercial applications and 21 devices, ensuring data timeliness, diversity, and real-world complexity.
> • We formulate challenging tasks for UI display defect detection, systematically including six key subtypes that rigorously evaluate models' capabilities in fine-grained boundary understanding, content-missing awareness, and semantic consistency judgment.
> • Through extensive experiments on 9 models, we provide the first systematic analysis of their capabilities in UI display defect detection, revealing their critical failures in fine-grained boundary understanding and identifying clear directions for future optimization."

## 6. 范围与边界

- **范围用 6 个子类、3 个大类界定**（2.2 节），没有"明确不做"的声明（原文未见）。
- **为"规模不算大"主动辩护（2.3）：**
  > "our contribution is a high-density, expert-annotated defect benchmark. It is deliberately curated to test the limits of SOTA models on difficult, fine-grained tasks, rather than to serve as a large-scale training corpus. The scale reflects the high cost of expert annotation and the inherent scarcity of real-world display defects."
- **只评测通用模型：** "To ensure a fair comparison and assess general ability, all evaluations are conducted using a zero-shot CoT [40] approach." 不比较专用工具（OwlEyes、Nighthawk 只出现在 Related Works）。

## 7. 数据与基准构造

**来源：**
> "We first manually collected user interfaces from 11 leading commercial applications across domains like social networking, e-commerce, and authoring tools. The data spans 21 distinct devices (from smartphones to tablets) and four operating systems (including iOS and HarmonyOS). Crucially, we explicitly included challenging scenarios such as large-font mode and dark mode"

**为什么需要合成：** "We observed that UI display defects are naturally scarce in these high-quality commercial applications. This scarcity makes it challenging to build a large-scale evaluation set purely from real samples and confirms the difficulty of the task."

**怎么合成：** 8 位资深设计师（平均 7.8 年经验）"generated an additional 1,030 positive sample images for the Chinese dataset. These synthesized data were generated via professional image manipulation in Figma (similar to Photoshop)"。注意这是像素层 PS，不是源码注入。

**合成真实性的论证（最值得借鉴）：**
> "Within the Chinese dataset, quantitative evaluation on 35,308 predictions confirms the consistency between synthetic and real-world datasets: the average accuracy is comparable (62.82% vs. 61.81%), further corroborated by a high Pearson correlation [3] (r=0.88) across defect categories. This demonstrates that these synthesized examples closely mimic real-world display defect scenarios."

**标注：**
> "(1) Initial Annotation: Experts identified and marked display defect regions using bounding boxes; (2) Cross-Validation and Arbitration: A different expert reviewed the annotations. Any disagreements were discussed and resolved by the expert panel ... we computed Krippendorff's alpha [17] on a subset of 1,000 instances annotated by multiple experts, resulting in a score of 0.8417 (which exceeds the widely accepted threshold of 0.80, demonstrating robust reliability)."

**规模与平衡：**
- 4,759 张图，5,356 个缺陷实例。
- 单界面任务 4,156 张，其中正样本 2,078。
- "We maintain an approximate 1:1 positive-to-negative ratio to ensure fairness of evaluation across display defect types. For rare but high-value display defect cases in real-world scenarios, additional synthetic samples are incorporated to maintain balance in type distribution and completeness in task coverage. This balanced design is crucial for reliable evaluation, ensuring that a 50% accuracy score genuinely represents random-guess performance."
- Cropped Content：790 个样本，正样本 395，实例 831。

**真实与合成在结果里是否分开：** 正文主表没有按真实/合成分列，只在 2.1 节给了整体一致性统计。

**划分：** 没有 train/test（纯评测集）。

## 8. 基线

- **模型：** 9 个。闭源 7 个（Seed1.6、Seed1.6-Vision、Seed1.5-VL、GPT-5、GPT-4.1、GPT-4o、Gemini-2.5-Pro），开源 2 个（Qwen3-VL-235B-A22B、GLM-4.5V）。
- **公平性：** "The prompt engineering adaptation for all models is kept consistent across display defect detection sub-tasks. For each model, we perform two runs under each setting and report the average score."
- **补强：** 用 Finding 4 检验"补强 prompting"是否有用，"We evaluated diverse prompting paradigms (self-correction [38], FGVP [45], and one-shot CoT [40]) on SOTA models"，结论是增益很小。
- **候选/定位：** 不给候选框。单界面任务是整图二分类，"We formulate this as a binary classification task for each defect type."。虽然标注了 bbox，正文评估只用图级标签（计算细则在 Appendix E，TXT 中没有）。
- **序列任务用了 LLM-as-judge：** "we introduce a judge model to evaluate the consistency between model outputs and our ground truth answer set." 这一点和我们导师"code-based judging"的要求相反，可以作为对照来写。

## 9. 指标与统计

- **指标：** Accuracy、Precision、Recall、F1（Eq.1–4）。"As both false positives and false negatives are critical in UI testing, the F1 score provides a comprehensive measure of a model's overall performance."
- **序列任务不报 Accuracy：** "as an open-ended task lacks a clearly defined set of "true negatives""。
- **重复：** 2 次取平均。
- **显著性检验、置信区间：** 原文未见。用到的统计只有 Krippendorff α 和合成/真实之间的 Pearson r。

## 10. 真实世界评估怎么报

- 整个基准就是真实商业 app 截图（外加 1,030 张合成正样本）。没有"发现新缺陷"或"开发者确认"的环节（原文未见）。
- 报告的是模型在基准上的 Acc/F1，量级为百分比。

## 11. 失败分析与 Threats 写法要点

- **错误分析：** 对最强模型 Gemini-2.5-Pro 的错误做 6 类归因（Fig.7）。
  > "Minor defect accounts for the highest proportion (29.5%), primarily manifesting as failures in detecting pixel-level text truncation or missing elements."
- **与我们 scroll peek 反例直接对应的一条（4.1）：**
  > "Mismatch between static analysis and interactive context. "Normal Edge Truncation" errors reveal that models apply static reasoning to dynamic UIs. Lacking an understanding of interactive affordances (i.e., "is-scrollable"), they incorrectly classify naturally clipped content in scrollable containers (e.g., a carousel) as Cropped Content defects."
- **设计意图类错误：** "Inability to infer design intent. "Ambiguous Judgment" and "Ambiguous Design Intent" errors show models struggle to distinguish deliberate designs from actual defects."
- **Threats to Validity 节：** 原文未见。

## 12. 对我们最有用的启示

1. **合成样本真实性用"同一批模型在真实集和合成集上表现一致"来论证。** 原文："the average accuracy is comparable (62.82% vs. 61.81%), further corroborated by a high Pearson correlation [3] (r=0.88) across defect categories"（2.1）。我们可以在"真实案例（19 个开源真截断 + 16 处商用截断）"和"注入 benchmark"上跑同一组基线，比较各基线、各算子类别的准确率和 Pearson/Spearman 相关。这直接回答"注入真实性如何论证"。我们是源码注入，经过真实渲染管线，比 Figma 像素编辑更真实，可以作为优势点明。
2. **"Normal Edge Truncation"错误类型是外部证据，说明我们的核心区分（true clipping vs scroll peek）是已知的、没解决的难点。** 引用 4.1 的原文："models apply static reasoning to dynamic UIs ... incorrectly classify naturally clipped content in scrollable containers (e.g., a carousel) as Cropped Content defects"。摘要里 "distinguish whether content is partially rendered or merely obscured by another element" 也对应我们的 occlusion 反例。这两句可以放进引言 motivation 和 RQ3。
3. **基准规模的辩护句式。** 我们只有 100 个页面状态 / 131 个目标，可以借用 "deliberately curated to test the limits ... rather than to serve as a large-scale training corpus. The scale reflects the high cost of expert annotation and the inherent scarcity of real-world display defects"（2.3）。同时补一个 UI-Lens 没有的东西：13 对像素完全相同、标签相反的诊断对。它能直接证明"仅凭截图在理论上无法区分"，比 UI-Lens 的经验性"接近随机"更强。
4. **平衡设计与随机基线。** UI-Lens 用 1:1 正负比，让 "50% accuracy score genuinely represents random-guess performance"。我们的 benchmark 也应报正负比，并给出 majority/random 基线；在 13 对诊断对上，纯视觉方法的理论上限就是 50%，这一点可以直接写出来。
5. **评判方式和导师要求相反，可以用来立论。** UI-Lens 的序列任务用 judge model（LLM-as-judge），单界面任务只做图级二分类，不评估定位。我们做候选级验证（给定目标），用代码判分（标签与 verdict 精确匹配），可以写成 "unlike image-level classification [UI-Lens], we evaluate target-level verdicts with deterministic code-based scoring"。UI-Lens 的实验也说明 prompting 补强只带来 "+0.60 to +2.48 in F1"（Finding 4），所以不必花大力气调 GPT 基线的 prompt，报一个合理的强 prompt 加一个消融就够了。

---

# 三篇对照：针对我们 Open questions 的汇总

| 我们的问题 | SUDFinder | Trident/VisionDroid | UI-Lens | 对我们的建议 |
|---|---|---|---|---|
| 候选区域是否给定 | 不给，枚举组件对 | 不给，端到端探索 | 不给，整图二分类 | 三篇都没做候选级评估。我们"给定目标做候选级验证"属于新设定，要单独论证：把检测和验证解耦，在同一目标上公平比较不同证据源。可借用 Trident"检测器 × 探索器"组合的思路，说明解耦合理 |
| 基线要多完整 | 公开、能在 API 35 上运行；逐个说明排除理由；沿用原配置 | 12 个，分三类，统一 50 分钟、3 次重复 | 9 个模型，统一 zero-shot CoT，2 次重复，另做 4 种 prompting 消融 | 每一类证据源（截图 / 树 / 交互 / LLM）至少一个代表；复刻版基线写明沿用原文的哪些规则；排除项逐个给理由 |
| 自己的规则要不要做到完美 | SUDFinder 本身是主角，FP/FN 都如实报 | 同上 | 不提方法 | 导师要求以 benchmark 为主线，所以我们的 verifier 当成"上限/参照"放进 RQ2，学 SUDFinder 如实报 FP/FN 即可，不必追求完美 |
| 关键指标 | 只报 precision（真实 app）、TP 重叠、三次稳定性 | P/R（已知全集）、覆盖率 | Acc（1:1）/P/R/F1；α=0.8417；Pearson r | Benchmark 上报 P/R/F1 加 accuracy（说明正负比）；真实世界报 TP/Total；13 对诊断对报 pair-consistency |
| 合成注入真实性 | 不适用；测试 activity 注入只论证"没发现 FP"和消融贡献 | 依据真实 bug 的描述、修复、根因注入，并沿用既有方法 | 合成与真实准确率对比加 Pearson r=0.88 | 结合两者：算子追溯到真实根因（Trident 式）＋在真实子集和注入子集上做一致性统计（UI-Lens 式） |
| 小样本真实世界数字怎么报 | 98/129，确认 67，merged 37，三次 95/98 | 43 个新 bug，fixed 31，confirmed 12，0 rejected | 不适用 | 报 TP/Total 加逐例表，加反馈（如果能向开源仓库或华为提 issue），加"基线漏检数" |
| 自主 agent 怎么评 | 不适用 | AppAgent 每步后加检测 query；GPT-4 给带标注的截图；固定时间预算；3 次重复 | 不适用 | 照 Trident 的方式：给定起始页和时间/步数预算，每步后问一次，用代码按目标 ID 判分 |
| Threats 写法 | 四段：数据集时效、对象代表性、人工主观性、MLLM 不确定性 | 原文未见 | 原文未见 | 按 SUDFinder 的四段式写，再加"注入真实性"和"鸿蒙版本/设备单一（Mate X5）"两段 |
