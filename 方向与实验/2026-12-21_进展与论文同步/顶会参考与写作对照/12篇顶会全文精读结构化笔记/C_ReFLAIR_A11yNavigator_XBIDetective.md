# 三篇论文结构化笔记：ReFLAIR (FSE'26) / A11yNavigator (ASE'25) / XBIDetective (ICSE-SEIP'26)

我把三个 TXT 文件都从头读到了尾，包括参考文献。A11yNavigator 最后约 16 行是参考文献续页，内容是标准书目。

引用规则：英文引号里的内容是原文照抄。PDF 跨行断开的连字符（如 "multi-\nmodal"）已合并，跨行空格也按正常英文排版合并，其余一字不改。"原文未见"表示我在全文里没找到这项内容。凡是我自己算出来的数字，都会标"我算的"。

---

## 论文 A：ReFLAIR: Detecting Responsive Layout Reflow Issues using Multimodal Generative AI（He, He, Huq, Malek, UCI；PACMSE FSE 2026, FSE129）

### A1. 研究问题与定位
- **一句话**：网页从 1280 缩到 320 CSS px 做响应式重排（reflow）时，原页上的信息控件或功能控件在重排页上不见了。ReFLAIR 用"抽取控件 → 跨布局匹配 → 滚动 + LLM 引导展开"的动态探索来判断控件是真丢了，还是只是被藏起来了。
- **类型**：工具/方法论文，带对比实验、消融实验和泛化实验，不是实证研究，也不是基准论文。数据集 24/36 个网页只是评测用的，不算贡献。

### A2. 摘要原文（verbatim）
> "With over 60 percent of global Internet traffic originating from mobile devices, Responsive Web Design (RWD) has become essential for ensuring seamless user experiences across diverse screen sizes and resolutions. The Web Content Accessibility Guidelines require that both information and functionality remain accessible when reflow occurs. However, existing checkers or research tools have limitations: they either employ static analysis that fails to capture how content is actually displayed to users or focus on only one accessibility aspect, such as keyboard operation. Consequently, no prior study has comprehensively addressed both information and functionality loss during reflow for Graphical User Interfaces (GUIs). This paper introduces ReFLAIR (Reflow Fault Localization using AI-based Responsive analysis), a multimodal generative AI–driven approach for dynamically detecting reflow issues that cause loss of information or functionality in the GUI. ReFLAIR systematically extracts informative and actionable widgets, compares their presence and behavior across original and reflowed layouts, and employs both scrolling and large language model–guided expansion to uncover hidden interface widgets. We evaluate ReFLAIR on a dataset of 24 diverse webpages drawn from popular sites, prior benchmarks, and newly released webpages. Results show that ReFLAIR outperforms five state-of-the-art techniques, achieving precision improvements of at least 20.49% and recall improvements of at least 55.40%, while maintaining reasonable computational and runtime cost. An ablation study confirms that dynamic exploration (i.e., scrolling and expansion) is essential for high accuracy. We evaluated scalability and generalizability by extending the dataset to 36 webpages, covering 28 domains and higher complexity, and experimenting with alternative models and viewports. The results reinforce ReFLAIR's consistency across diverse subjects and configurations. In summary, our approach contributes to accessibility testing by providing an effective, scalable, and cost-efficient solution for identifying reflow issues in RWD."

**逐句功能拆解（共 12 句）**

| # | 功能 |
|---|---|
| 1 | 动机：移动流量占比超过 60%，所以 RWD 很重要 |
| 2 | 规范：WCAG 要求重排后信息和功能都可访问 |
| 3 | 现有方法的缺陷，两类：静态分析，或只覆盖单一方面（键盘） |
| 4 | gap 句："no prior study has comprehensively addressed…" |
| 5 | 提出 ReFLAIR，一句话定义 |
| 6 | 机制：抽取、比对、滚动 + LLM 展开 |
| 7 | 评测设置：24 个网页，来自三个来源 |
| 8 | 结果：赢 5 个 SOTA，P 至少 +20.49%，R 至少 +55.40%，成本合理 |
| 9 | 结果：消融说明动态探索必不可少 |
| 10 | 结果/设置：扩展到 36 个网页、28 个领域，换模型、换视口 |
| 11 | 结果：表现一致 |
| 12 | 总结贡献 |

- **结果部分**：第 8–11 句，共 4 句，占全文三分之一。
- **数字**：7 个（60 percent、24、five、20.49%、55.40%、36、28）。
- **一处写法风险**：所谓 "improvements of at least 20.49%" 实际是百分点。我算的：80.49−60.00=20.49，95.31−39.91=55.40。不是相对提升。

### A3. 引言结构（Sec 1，逐段）
1. **P1 背景**：网页已经成为日常基础设施（"as powerful and convenient as traditional desktop applications"）。
2. **P2 RWD 的重要性**：60% 移动流量、181 名从业者调查、SEO、单一代码库省成本。这一段只铺重要性，没有缺陷。
3. **P3 规范要求 + 现有缺陷 + gap**：
   - 缺陷表述："most tools that check WCAG compliance are static, ignoring the dynamic nature of webpages and how content is actually displayed to users."
   - **Gap 句原文**："While prior research has studied responsive web design from various perspectives [43, 49, 70, 71], none have comprehensively detected both information and functionality loss from the Graphical User Interface (GUI) during reflow from a dynamic analysis perspective."
4. **P4 本文做法 + 问题定义 + 数据 + 头条结果**：
   - 问题定义："any information or functionality that appears on the original page but is absent from the reflowed page is counted as missing, indicating a reflow issue."
   - 头条结果："ReFLAIR achieves 80.49% precision and 95.31% recall, outperforming the second-best baselines by 20.49% in precision and 55.40% in recall while maintaining reasonable cost."
5. **贡献列表**（见 A5）+ 章节路线图。
6. **动机例子不在引言里**，放在 Sec 2.2：Mailinator 汉堡菜单里少了 FAQ 和 API。论证句是 "Static analysis tools [13, 23, 49, 71] struggle with detecting this issue because they cannot simulate the necessary interactions to reveal the hidden content."

### A4. RQ 原文（Sec 4）
> "• RQ1: What is ReFLAIR's effectiveness in terms of precision and recall.
> • RQ2: What is ReFLAIR's cost in terms of API token usage and runtime?
> • RQ3: To what extent does each component contribute to the overall performance?
> • RQ4: To what extent does ReFLAIR generalize?
> – RQ4.1: To what extent does ReFLAIR generalize and scale with increasing dataset sizes across different domains?
> – RQ4.2: To what extent is ReFLAIR adaptable to variations in LLM backends and viewport configurations?"

| RQ | 数据 | 指标 / 结论 |
|---|---|---|
| RQ1 | 主数据集 D_p，24 个网页；SALAD 只能比子集 | Precision / Recall（Table 2），另按信息类和功能类控件分开报告；Finding 1 |
| RQ2 | 24 个网页 × 3 次运行 = 72 次 | token 用量（均值/最小/中位/最大）、美元成本、各阶段运行时间，以及串行/并行估算 |
| RQ3 | D_p | 三种消融（No Exploration / Scroll Only / Expansion Only）相对 P/R 的变化 |
| RQ4.1 | D_e = 36 个网页、28 个领域，每页跑 2 次 | P/R，token、成本、运行时间相对 D_p 的倍数 |
| RQ4.2 | D_xconf：按控件数分两层，每层各取 3 个网页，共 6 个 | 换 Gemini-3-Pro、换 768px 平板视口后的 P/R；"each configuration was evaluated once" |

### A5. Contributions 原文
> "• We introduced ReFLAIR, a dynamic approach for detecting reflow issues in GUIs.
> • We evaluated ReFLAIR's effectiveness by comparing it against seven baselines. The results demonstrate that ReFLAIR outperforms existing methods in both precision and recall metrics with reasonable cost.
> • We further validated ReFLAIR 's generalizability and scalability on an extended dataset comprising 36 webpages across 28 distinct domains [45], and demonstrated ReFLAIR 's adaptability to an alternative LLM backend and an additional tablet viewport configuration.
> • We made the implementation of ReFLAIR available publicly [14] ."

注意前后口径：摘要说 "five state-of-the-art techniques"，贡献说 "seven baselines"。差的两个是 GPT-4.1-Base 和 GPT-4.1-PE。

### A6. 范围 / 边界
- **只看两类信息控件**："ReFLAIR focuses on two types of informative widgets: visible text and icons/images accompanied by non-empty alt attributes." 以及 "Using the criterion of filtering out images without alt attributes, ReFLAIR also excludes decorative images and icons"。
- **排除只有高亮效果的可点控件**："we exclude actionable widgets that exhibit only visual highlighting effects without revealing additional information or providing navigation to other sections or pages"。
- **用可见性过滤，只评估真正显示出来的控件**：
  - 三重验证：is_displayed()、视口检查、红/白框截图对比。
  - "This multi-stage filtering process was implemented because confirmation using bounding boxes is time-consuming."
- **把规范当标注依据，防止范围漂移**："we referenced WCAG SC 1.4.10 Reflow [20] and its associated Failure F102 [5]"。
- **固定视口**："We selected 320-CSS-pixel, because it aligns with the WCAG evaluation protocol for detecting SC 1.4.10 violations [20] and is consistent with prior work [43]."
- **明确不做**："While complex event-driven behaviors (e.g., multi-step workflows) are not explicitly modeled, such cases were rare in our dataset… Prior work likewise identifies highly dynamic content as challenging and often excludes it [53, 61, 62]. Handling richer interactions and fully dynamic interfaces is beyond the current scope and remains future work."
- **探索预算上限**："the query count exceeds the maximum configurable limit (e.g., 3 in our experiments)."

### A7. 数据 / 基准构造（Sec 4.1.2–4.1.3、4.4）
- **来源**："Our dataset comprised of webpages from three distinct sources: popular webpages, webpages from prior datasets, and newly registered webpages."
  - 热门站来自 Semrush。
  - 前人数据集来自 SALAD、ReDeCheck、KAFE，并用 Wayback Machine 核实版本。
- **防数据泄漏**（对我们有参考价值）："to avoid information leakage issues, we added webpages published after the release date of our model… We verified their publication dates using Wayback Machine [38], confirming that no archives existed before the model's release."
- **纳入标准与规模**："(1) majority of content was in English, (2) page was rendered properly… (3) webpages functioned properly with Firefox [4] and Selenium [17]. Applying these criteria, we finalized our dataset with 12 popular webpages, 7 webpages from prior work and 5 newly registered ones, totalling to 24 webpages."
- **离线快照，保证可复现**："we downloaded copies of the webpages rather than relying on live versions… live webpages frequently change their content and layout, which would compromise the stability and reproducibility of our evaluation."
- **懒加载处理**："Prior to downloading, we scrolled to the bottom of each webpage and waited for all content to render, thereby capturing lazy loading elements."
- **标注方式**："The first author conducted the initial inspection, with two others independently verifying the resulting annotations. We used Roboflow [16] to record and compare our labeling across authors."
- **真实 vs 合成**：全部是真实网页，没有合成或注入数据，所以真实性/代表性的论证只靠"三个来源 + 领域多样性"：
  - "we employed a systematic project selection strategy… that exhibit diversity across multiple dimensions: functionality domains and webpage complexity."
- **划分**：没有 train/test 划分，因为方法本身不训练。D_p 是主集，D_e 在其上加 12 个网页，D_xconf 是分层抽的 6 个。
- **扩展集选取**："we examined the domains covered by 𝐷𝑝 to identify underrepresented domains. We then selected 12 webpages based on Semrush [45] for those domains."
- **新视口要重新标注**："reflow issues are re-annotated for the selected viewport, resulting in a newly constructed ground-truth version specific to this configuration."

### A8. 基线
- **选择与适配**："We selected five state-of-the-art tools for our comparative analysis: GenA11y [49], SALAD [43], ReDeCheck [70, 71], WAVE [23] and QualWeb [13]… Since none of the five state-of-the-art tools directly detect general reflow issues in terms of information and functionality loss, we adapted their outputs to best match our scenario in identifying reflow issues. In addition, we implemented two baselines using OpenAI GPT-4.1 [54], prompting the model to identify any reflow issues."
- **改造 ReDeCheck**："we modified the tool to focus exclusively on the 320-pixel viewport width corresponding to the reflow breakpoint"。
- **加强版 LLM 基线**：GPT-4.1-PE 是 "Baseline incorporating prompt engineering strategies (structured prompt patterns described in Section 3.3) while following the same implementation as the Base version."
  - 结果："Through prompt engineering strategy (i.e., GPT-4.1-PE), we found that the LLM's effectiveness in detecting reflow issues improved significantly."
- **基线拿不到时**："As SALAD is not publicly available, we relied on the results reported on the SALAD project website [3]. To enable a fair comparison, we evaluated our approach on the same dataset used by SALAD and selected a subset of that dataset for direct comparison against our ground truth."（Table 2 中带 * 的列）
- **没拿到也不比的**："Due to the unavailability of the VFDetector, we exclude it from our evaluation."
- **按输出格式对齐结果**："For image-based outputs (GenA11y [49]), we compared annotated screenshots against the ground truth. For structurally rich outputs… we leveraged available XPath information… For text-based outputs (GPT-4.1-Base and GPT-4.1-PE), we manually interpreted the descriptions… For QualWeb and WAVE, we assessed the number of widgets that violated reflow-related success criteria, specifically SC 1.4.10."
- **候选 / 定位是否给定**：不给定，检测和定位是一体的。工具自己抽取候选控件，再报告 XPath："The tool reports XPath selectors for affected widgets on the original page."
- **Table 2 主结果（P / R）**：

| 方法 | Precision | Recall |
|---|---|---|
| ReFLAIR | 80.49% | 95.31% |
| GenA11y | 60.00% | 8.45% |
| GPT-4.1-PE | 57.82% | 39.91% |
| ReDeCheck | 7.29% | 4.23% |
| GPT-4.1-Base | 6.67% | 0.47% |
| QualWeb | 0% | 0% |
| WAVE | 0% | 0% |
| ReFLAIR*（SALAD 子集） | 74.90% | 96.41% |
| SALAD* | 27.85% | 67.69% |

### A9. 指标与统计
- **选指标的理由**："We chose precision and recall because reflow issue detection involves a trade-off between avoiding false positives (reporting layout changes that are benign) and avoiding false negatives (missing genuine reflow violations)."
- **重复次数**："we set the temperature parameter to 0… each experiment of ReFLAIR is repeated three times, and we report the average performance across three runs"。D_e 每页 2 次，D_xconf 1 次。
- **显著性检验 / 置信区间**：原文未见。没有方差，也没有标准差。
- **标注者一致性**：用分歧率，不是 Cohen's κ。"The disagreement rate was 9.09% and 12.29% on 𝐷𝑝 and 2.43% on 𝐷𝑒−𝐷𝑝."（脚注定义："Number of Reflow Issues with Discrepancy / Total Number of Reflow Issues"）
- **结果核验靠人工抽查**："Another author reviewed a stratified subset of results, based on page complexity, to verify the annotation. After achieving full agreement with the primary assessment, the remaining cases were subsequently verified by the first author."
- **成本口径**："each webpage incurs an average processing cost of $1.18"；"the average cumulative runtime is 11,610 seconds (3.23 hours)"。

### A10. 真实世界评估
- 评测对象本来就是真实网页，没有单独的"真实应用里找新缺陷"环节。
- 开发者确认数、修复数：原文未见，没有向网站报告。
- 报的是 P/R，并配了几个定性的成功例子（ESPN 社交面板、NIH 图片丢失）。

### A11. 失败分析 / Discussion / Threats 要点
失败分析写在 RQ1 里，三类失败。**第 2、3 类和我们的"滚动露头 / 跑马灯"看起来像截断的情况直接对应**：
1. **多步交互探索不够深**："insufficient exploration can miss information that requires multi-step interactions"
2. **磁吸轮播的瞬时露出**（误报）："false alarms may arise in scenarios where sliding windows employ magnetic snapping behavior… once the gesture is released and the carousel snaps to align the nearest card, these elements disappear and are no longer visible or interactable in the final layout state. Consequently, ReFLAIR treats such content as inaccessible and reports it as a reflow issue."
3. **自动滚动横幅造成时序依赖**（误报）："Since this banner scrolling is automatic and not user-controllable, it creates a timing-dependent detection problem… the system fails to find the Sony logo and incorrectly reports it as a reflow issue, even though the logo is present but temporarily out of view."

Threats：
- **离线快照的效度辩护**："Although offline execution modifies HTTP-level settings (e.g., CSP) and may impair interactivity, internal validity is preserved because both ground truth and ReFLAIR were evaluated under identical constraints on the same offline copies."
- **用小样本做跨浏览器检查**："We manually inspected 5 webpages (42 reflow issues) in both Firefox and Chrome. All issues were consistently observed across both browsers"。
- **动态内容用抽样检查兜底**："Manual inspection of five randomly sampled widgets from the 13 pages affected by dynamic loading showed that four were successfully extracted during Stage 1"。

### A12. 对我们的启示
1. **把"滚动露头 / 跑马灯"当成交互类基线的已知误报，并引用 FSE 论文作佐证。**
   - 依据：Sec 4.1.6 Fig.9/Fig.10 原文——"temporary text visibility can occur during horizontal scrolling"，以及 "timing-dependent detection problem"。
   - 用法：ReFLAIR 风格的滑动检查对磁吸轮播和自动滚动会误报，这正好是我们 RQ3"证据误用"的现成外部证据。也能支持我们把 fixed region 和 node tracking 两种做法分开报告。
2. **基线不必是原工具一比一复现，但要写清每个基线怎么改、为什么改、拿不到的怎么处理。**
   - 依据：Sec 4.1.4 "we adapted their outputs to best match our scenario"；ReDeCheck 只看 320px；SALAD 用公开结果比子集；VFDetector 拿不到就排除并说明。
   - 用法：我们的 "UI-Lens style / dVermin-style / ReFLAIR-style" 叫法完全可以这样写。另外他们特意加了一个提示工程加强的 LLM 基线（GPT-4.1-PE），对应我们的"流水线辅助 GPT 双裁剪判别"——**把 LLM 基线补强**本身就是加分项。
3. **消融的写法正好对应我们"交互证据为什么重要"的叙事。**
   - 依据：Sec 4.3 Table 4，去掉探索后 "precision drops substantially by 40.08%, even though recall increases slightly by 3.28%"。
   - 用法：我们可以把"只用截图 → 加布局树 → 加交互"做成逐层加证据的消融，用 P 和 R 的反向变化说明交互证据主要是在**排除看起来像截断的情况**。
4. **防数据泄漏 + 离线快照，可借来回应"合成注入是否太简单 / 模型见过"。**
   - 依据：Sec 4.1.2 新注册域名配合 Wayback 核实；Threats 里 "identical constraints on the same offline copies"。
   - 用法：注入页的源码是我们自己改的，模型训练时不可能见过，可以按"零泄漏"来论证。要强调真实集和注入集在同一套设备、同一个冻结状态下评测。
5. **报告的口径要小心。** 他们把百分点写成 "%" 提升，审稿人可能会挑。小样本配置（6 个网页）他们也明确写了 "Owing to the exploratory nature of this feasibility study, each configuration was evaluated once."——这种"把可行性实验说成可行性实验"的措辞，适合我们报 15 个真实页面、16 处截断这类小数字。

---

## 论文 B：Automated Detection of Web Application Navigation Barriers for Screen Reader Users（A11yNavigator；Jain, Huq, He, Malek, UCI；ASE 2025）

### B1. 研究问题与定位
- **一句话**：静态无障碍检查器查不出"屏幕阅读器用户找不到 / 激活不了"的交互控件。A11yNavigator 驱动真实的 NVDA，用 Tab、Down Arrow、Quick Key 三种导航方式加 Enter/Space 激活，检测可定位性（locatability）和可操作性（actionability）问题。
- **类型**：工具论文，加一个小型用户预研（5 名盲人）和问题特征分析（RQ3）。

### B2. 摘要原文（verbatim）
> "An estimated 43.3 million people worldwide live with blindness and rely on screen readers (SRs) to access the web. To support accessible development, software teams often rely on automated tools like WAVE and Lighthouse to detect accessibility issues. However, these tools primarily rely on static rule-based analysis and are largely limited to detecting labeling errors relevant to screen reader users. They fail to capture dynamic accessibility issues—specifically, whether user interface (UI) elements can be located and activated using a screen reader, which is essential for accessing core webpage functionality. To address this gap, we present A11YNAVIGATOR, an automated accessibility testing tool that simulates screen reader navigation to detect UI elements that cannot be either (1) located or (2) activated via the screen reader. A11YNAVIGATOR leverages NVDA, one of the most widely used screen readers, and supports three common navigation strategies: Tab, Arrow, and Quick Navigation keys. We evaluate A11YNAVIGATOR across 26 real-world websites and demonstrate its effectiveness in uncovering issues missed by existing tools. Our results highlight its high precision and recall in detecting barriers that go beyond static analysis."

**逐句功能拆解（共 8 句）**

| # | 功能 |
|---|---|
| 1 | 动机：43.3M 盲人用户 |
| 2 | 现状：业界依赖 WAVE、Lighthouse |
| 3 | 缺陷：静态规则，只能查标签类错误 |
| 4 | 缺陷 / gap：查不到能否定位、能否激活 |
| 5 | 提出工具，并给出两类问题定义 |
| 6 | 机制：NVDA + 三种导航策略 |
| 7 | 评测 + 结果：26 个真实网站，能发现现有工具漏掉的问题 |
| 8 | 结果："high precision and recall" |

- **结果部分**：第 7–8 句，共 2 句。**摘要里没有给出 P/R 数字**；数字只出现在引言（93.24% / 98.97%）。
- **数字**：3 个（43.3 million、three、26）。另有枚举编号 (1)(2)。

### B3. 引言结构（Sec I）
1. **P1 无障碍现状**：WHO 16%、43.3M、WebAIM 95.9% 的首页有错、每页平均 56.8 个问题，"only a 1.9% improvement"。
2. **P2 政策和诉讼压力**："a wave of high-profile lawsuits [12]… pushed accessibility into the spotlight"。
3. **P3–P5 三种评测方式，逐一指出短板**：
   - 用户测试 "costly, time-intensive, and difficult to scale"；
   - 人工测试 "labor-intensive"；
   - 自动工具 "focus on static, rule-based evaluations, which fail to address dynamic accessibility issues that arise during real-world user interactions."
4. **P6 量化缺陷 + 微型例子**："Studies show that such tools may miss nearly 50% of the accessibility barriers experienced by real users [26]." 后面接"按 Enter/Space 没有可见变化，就是不可操作"的例子。
5. **P7 Gap 句 / 本文做法原文**："In this work, we address that gap by introducing A11YNAVIGATOR —an automated accessibility navigator that simulates real-time interactions using NVDA, a widely used open-source screen reader [6], to detect accessibility barriers that only appear during real-time use." 同时说明三种策略来自预研。
6. **P8 机制 + 两类问题定义**："locatability issues—elements that are not reachable through standard navigation paths—and actionability issues—elements that fail to respond when activated."
7. **P9 头条结果**："A11YNAVIGATOR can detect around 200 accessibility issues that remain undetected by existing accessibility testing tools with a precision of 93.24% and recall of 98.97%."
8. **贡献 + 路线图。** 动机例子放在 Sec II-C（Stack Overflow、MakeMyTrip、IRCTC），每个例子都补一句"WAVE 不报"。

### B4. RQ 原文（Sec IV）
> "• RQ1: How effectively does A11YNAVIGATOR identify accessibility barriers?
> • RQ2: How does A11YNAVIGATOR compare with existing static tools such as WAVE?
> • RQ3: What are the characteristics of the accessibility issues identified by the tool, and how do they impact user interaction and task completion?
> • RQ4: What is the performance of A11YNAVIGATOR?"

| RQ | 数据 | 指标 / 回答方式 |
|---|---|---|
| RQ1 | 26 个网站 × 桌面 / 紧凑（400% 缩放 ≈ 320px）两种模式 | Precision：对每条报告人工复核，Table I 按网站、模式、问题类型列 Total/TP。Recall：只在 6 个网站（大中小各 2）上算。另报按键次数中位数（Quick 28.5 / Tab 41.5 / Down Arrow 100.5） |
| RQ2 | 同一批网站跑 WAVE | Table I 的 WAVE 列，只给数量（合计 1767）。**没有做重叠的量化分析**，只做了定性论证："static and dynamic methods detect complementary sets of issues rather than overlapping ones" |
| RQ3 | 检出的问题 | 定性归因：非可聚焦的 div/li、`<a>` 缺 href、role="dialog" 误用、复合控件角色冲突；button 没有 handler、listbox 没有键盘监听；外加 SEO 影响 |
| RQ4 | 26 个网站 | 平均耗时：Tab 43 分钟、Quick 39 分钟、Down Arrow 92 分钟、可操作性 60 分钟，合计约 234 分钟 |

### B5. Contributions 原文
> "• A novel, high-fidelity, and fully automated approach to accessibility evaluation that simulates real-time screen reader interactions to detect dynamic accessibility issues that are often missed by static tools.
> • A publicly available implementation of this approach for Windows environments, called A11YNAVIGATOR [27], which integrates directly with the NVDA screen reader.
> • An empirical evaluation on a diverse set of real-world websites, demonstrating that A11YNAVIGATOR detects around 200 accessibility issues that remain undetected by widely used automated tools.
> • An analysis of the locatability and actionability failures uncovered by A11YNAVIGATOR, offering insights that can inform future research on dynamic accessibility testing and repair."

### B6. 范围 / 边界
- **只看交互元素，并锚定一条规范**："A11YNAVIGATOR focuses primarily on interactive HTML elements—such as links, buttons, form controls, and widgets—in alignment with WCAG 2.2 Keyboard Accessibility (2.1.1) [48]… However, the framework is designed to be extensible and can be adapted to analyze non-interactive content like static text and headings"。
- **主动排除静态工具已经能查的问题**："For Down Arrow navigation, we also excluded elements missing accessible names or fallback properties (e.g., aria-label, alt, or value), as such issues are already detected by static tools."
- **过滤不可见元素**："we refine the ground truth set of clickable elements by filtering out those that are disabled, hidden via aria-hidden, not displayed (e.g., display: none), or visually hidden through zero dimensions."
- **导航策略用实证收窄**：通过 5 人预研确定三种策略。"Since our paper focuses explicitly on interactive elements, we conducted a preliminary study to better understand how screen reader users locate and operate such elements"。
- **和移动端前作划清边界**："to the best of our knowledge, all existing work that incorporates assistive technologies has been limited to mobile platforms."

### B7. 数据 / 基准构造
- **来源与规模**："we followed the website selection strategy proposed by Tafreshipour et al. [26]… we selected websites with monthly traffic exceeding 10 million visits… In total, our dataset includes 26 websites spanning 19 categories"。
- **两种视口**：桌面，以及按 WCAG 1.4.10 设置 400% 缩放的紧凑模式。
- **"ground truth"的特殊含义**：工具自己从 DOM 抽出所有可点元素，作为应该可达的基线集合，再和导航实际到达的元素做差集——"forming a ground truth"。评测意义上的真值则来自人工复核：
  - "we conducted a manual review involving three authors and one external evaluator… simulated each navigation strategy—Tab, Down Arrow, and Quick Key—using NVDA to confirm whether the flagged elements were unreachable."
- **真实 vs 合成**：全部真实网站，没有合成数据，没有划分。
- **代表性论证**：只有"沿用前人选站策略 + 高流量 + 多类别 + 两种视口"。

### B8. 基线
- **只比 WAVE，理由是不存在同类工具**："To the best of our knowledge, no other fully automated dynamic testing tools currently exist for a one-to-one comparison (as discussed in Section VI). While previous research explored aspects of dynamic evaluation… these efforts do not provide an automated, end-to-end solution for detecting unreachability and inoperability during screen reader navigation, as A11YNAVIGATOR does."
- **把对比定位为"互补"而不是"胜负"**："This comparison matters because, in practice, developers should ideally use both approaches together to achieve a comprehensive accessibility evaluation."
- **公平性、补强基线**：原文未见。
- **候选是否给定**：候选集由工具自己从 DOM 抽取（ClickElement Extractor），检测是在给定候选集上做逐元素判定。这在结构上和我们的"给定目标做候选级验证"相近。

### B9. 指标与统计
- **Precision**：Table I 汇总 "Total Issues: 90/85, 93/86, 9/7, 15/15, 207/193"，P 分别为 94.44%、92.47%、77.78%、100.00%，总体 93.24%。
- **Recall**：只在 6 个站上算，98.97%，漏了 2 个，都在 ScienceDirect 的 Down Arrow 模式。
- **效率指标**：按键次数、成功率、耗时。
- **重复次数 / 显著性 / 置信区间**：原文未见。
- **标注一致性数值**：原文未见。只写了 "three authors and an external reviewer independently verified and discussed the results"。

### B10. 真实世界评估
- 26 个真实网站，193 个 TP（约 200）。**Table I 把 0 问题的网站也列出来了**，例如 Progressive、Microsoft、YouTube、Wikipedia 都是 0。
- 报 precision（全量）和 recall（子集）。
- 开发者确认 / 修复数：原文未见。RQ3 只说 "This can be fixed by removing the role="dialog" attribute"，属于修复建议，不是开发者确认。

### B11. 失败分析 / Threats 要点
- **误报来自动态内容**（和我们的跑马灯 / 轮播情况相似）："One recurring source of error was carousels, which periodically cycles through a list of cards… by the time the navigation proxy would reach that region, the card would change, the XPath now pointing to a different element. As a result, the original element appeared unreachable."
- **漏报来自重复的 DOM 结构**："nested containers reused identical classes and ARIA roles, which made multiple elements expose nearly indistinguishable accessible properties. Because of this ambiguity, A11YNAVIGATOR extracted the XPath for the wrong element"。
- **为只在子集上算 recall 辩护**："unlike precision, which can be verified directly against tool-reported results, recall requires establishing the complete set of accessibility issues on a page through exhaustive manual verification… validating a single site across three navigation modes and two issue types can take more than three hours… To address this, we focused our recall evaluation on six representative websites, selecting two from each size category (large, medium, small)."

### B12. 对我们的启示
1. **把"真值候选集"和"判定"拆开写，名正言顺。**
   - 依据：Sec III-A1 的 ClickElement Extractor "forming a baseline for evaluation"，后面所有判定都是对这个集合做差集或逐个判定。
   - 用法：可以支撑我们"给定目标做候选级验证、和检测解耦"的设定。可以写成"candidate set is fixed; methods differ only in verification evidence"。
2. **找不到同类工具时，只比一个最常用的基线，并把对比定位为"互补"，在 ASE 是被接受的。**
   - 依据：Sec IV-D 原文 "no other fully automated dynamic testing tools currently exist for a one-to-one comparison"。
   - 用法：我们的"自主 GUI agent 还没跑"可以写成：现在没有针对截断的端到端 agent oracle，所以只把 agent 作为探索性对比，或者放进 Threats。
3. **小规模的 recall 和小规模的真实数据都可以显式写成"代表性子集 + 分层"。**
   - 依据：Threats 和 RQ1-Recall 里的 "two from each size category"。
   - 用法：我们 15 个页面、16 处截断可以按"来源 / 截断类型"分层来写，并给出每页人工成本作为理由。
4. **把 0 问题的对象也列进表里，并主动解释误报来源。**
   - 依据：Table I 中 0 行完整列出；Sec IV-C1 里的轮播误报和 Google "I'm Feeling Hungry" 误报。
   - 用法：我们 RQ4 的 84 对折叠/展开页面应当列出完整分布，包括没问题的页面，不要只挑有截断的。
5. **用户预研决定交互策略的覆盖范围。** 他们用 5 名盲人的预研来确定三种导航方式。我们的交互基线（滑动、等待）同样可以引用真实问题单或框架 issue 中"开发者如何复核"的证据，说明为什么只覆盖滑动和等待这两种操作。依据：Sec II-B。

---

## 论文 C：XBIDetective: Leveraging Vision Language Models for Identifying Cross-Browser Visual Inconsistencies（Grewal, Graham, Muizelaar, Odvarko, Mujahid, Castelluccio, Bezemer；Univ. of Alberta + Mozilla；ICSE-SEIP 2026，arXiv:2512.15804）

### C1. 研究问题与定位
- **一句话**：能不能用 VLM 对比同一网站在 Firefox 和 Chrome 下的截图，识别跨浏览器视觉不一致（XBI），并先识别广告和动态元素、把它们排除，以减少误报。
- **类型**：工业经验 / 工具论文（SEIP），包括一个动机研究、一个工具、在 1,052 份 bug 报告上的评测，以及在 1,695 个网站上的经验教训。**没有显式 RQ。**

### C2. 摘要原文（verbatim）
> "Browser rendering bugs can be challenging to detect for browser developers, as they may be triggered by very specific conditions that are exhibited on only a very small subset of websites. Cross-browser inconsistencies (XBIs), variations in how a website is interpreted and displayed on different browsers, can be helpful guides to detect such rendering bugs. Although visual and Document Object Model (DOM)-based analysis techniques exist for detecting XBIs, they often struggle with dynamic and interactive elements. In this study, we discuss our industry experience with using vision language models (VLMs) to identify XBIs. We present the XBIDetective tool which automatically captures screenshots of a website in Mozilla Firefox and Google Chrome, and analyzes them with a VLM for XBIs. We evaluate XBIDetective's performance with an off-the-shelf and a fine-tuned VLM on 1,052 websites. We show that XBIDetective can identify cross-browser discrepancies with 79% accuracy and detect dynamic elements and advertisements with 84% and 85% accuracy, respectively, when using the fine-tuned VLM. We discuss important lessons learned, and we present several potential practical use cases for XBIDetective, including automated regression testing, large-scale monitoring of websites, and rapid triaging of XBI bug reports."

**逐句功能拆解（共 8 句）**

| # | 功能 |
|---|---|
| 1 | 问题：渲染 bug 难发现 |
| 2 | 概念：XBI 可以当作线索 |
| 3 | 现有缺陷：视觉 / DOM 方法对动态、交互元素不行 |
| 4 | 定位：工业经验 |
| 5 | 工具一句话描述 |
| 6 | 评测设置：1,052 个网站，现成 VLM + 微调 VLM |
| 7 | 结果：79% / 84% / 85% |
| 8 | 经验教训 + 应用场景 |

- **结果部分**：只有第 7 句，1 句。
- **数字**：4 个（1,052、79%、84%、85%）。

**全文内部数字不一致（引用时要小心）**：
- 摘要说的是 "79% accuracy"，引言却写成 "XBIDetective achieved precision scores of 77% and 79%"。按 Table 2，77% 和 79% 是 accuracy，precision 是 69% 和 72%。
- 正文写 base "achieving a precision of 42%"，Table 2 里 base 的 Accuracy 是 42%、Precision 是 57%。
- 结论写 "both the base and fine-tuned versions… achieving an accuracy of 77% and 79%"，但 77% 对应的是 thinking 版。

### C3. 引言结构（Sec 1）
1. **P1 XBI 的定义与价值**：XBI 可以当作发现渲染 bug 的信号；"Catching these bugs before a browser update can significantly reduce post-release issues"。
2. **P2 现有方法缺陷 + 机会**："computer vision approaches face challenges with variable element detection [30], and DOM model analysis may not capture all elements of a website such as HMTL5 <canvas> elements [20]. Most XBI detection techniques are relatively dated, likely due to their limitations in handling variable or interactive elements"。
   - **Gap / 机会句原文**："With recent advances in vision language models (VLMs), it may now be possible to revisit XBI detection in ways that overcome prior limitations, particularly with variable and dynamic elements, and make the techniques more practical for use on real-world websites."
3. **P3 本文做法**："XBIDetective takes two screenshots of the same website in Mozilla Firefox and Google Chrome, and then prompts a VLM to identify XBIs."
4. **P4 结果**：1,052 份报告；"In a larger-scale analysis of 1,695 websites, XBIDetective correctly ignored changing advertisements but struggled with dynamic elements that changed on each reload and with pop-up elements." 引言里就主动承认了短板。
5. **P5 意义 + 贡献。** 引言里没有动机例子，取而代之的是 Sec 3 的动机研究，检验 VLM 能不能识别广告和动态元素。
6. 相关工作 2.1 末尾的定位句："To the best of our knowledge, our study is the first to explore the use of visual language models as a tool for identifying content and structural XBIs."

### C4. RQ
- **显式 RQ：原文未见。** 文章按"Motivational Study → Experimental Results → Lessons Learned"组织。
- **隐含的研究目标**（Sec 2.1）："The objective of this study is to evaluate whether a tool with current state-of-the-art VLMs can replace traditional XBI detection techniques and serve as a viable tool for finding XBIs linked to underlying rendering bugs. We also evaluate XBIDetective on real-world websites to assess its usability and effectiveness in practical scenarios."

| 部分 | 数据 | 指标 |
|---|---|---|
| 动机研究（广告 / 动态元素检测） | 1,052 个网站的截图；微调用 88 份 | Accuracy / P / R（Table 1），按 Yes/No 判定 |
| 实验结果（XBI 影响等级） | 1,052 份过滤后的报告（243 份含 XBI，538 份截图已一致，271 份不可用）；三个 VLM | 对 4 个影响等级做宏平均 P/R + accuracy（Table 2），配混淆矩阵 Fig 4–6；另有消融（去掉广告检测 / 去掉动态元素检测）；thinking 版的文本定位与真值吻合 92% |
| 经验教训 | 1,695 个网站，**不建 ground truth** | 只报检出数量（78 个 XBI）和定性教训 |

我按 Fig 4–6 的格子求和：三个混淆矩阵分别约 691（base）、679（thinking）、694（fine-tuned）。原文没有说明为什么不是 1,052，也没有说明和 243/538/271 怎么对应。**这是我算的**，原文未解释。

### C5. Contributions 原文
> "• A demonstration of how VLMs can capture XBIs by comparing website renderings.
> • The XBIDetective tool to capture and identify XBIs in websites loaded in different browsers available at [9].
> • A discussion of the lessons learned of running XBIDetective in a large-scale analysis of 1,695 websites."

### C6. 范围 / 边界
- **故意排除广告和动态元素，并写进构造效度威胁**："Our approach intentionally ignores advertisements or dynamic elements to reduce false positives in XBI identification. While this reduces noise from expected content variability, it may also omit genuine XBIs in these elements. As a result, our approach currently misses XBIs that occur in dynamic elements or advertisements. This choice was intentional to reduce false positives in the generated reports."
- **用枚举定义"动态元素"**："sliders, carousels, progress bars, videos, dynamic graphs or charts, personalized recommendations, location-based recommendations, and real-time content"。
- **为什么这些不算 XBI**："These elements are excluded from XBI detection because, while they may change during website rendering, such changes do not reflect inconsistencies between two websites."
- **数据过滤边界**："bug reports collected from WebCompat were filtered to exclude mobile browsers, and all browsers except Mozilla Firefox… we also excluded reports referencing Firefox versions older than 100"。
- **不和前人做实验对比的理由**："comparing our work with prior research experimentally is difficult, since the expected output of the approaches is different."

### C7. 数据 / 基准构造
- **来源**：Bugzilla（已分诊的 Web Compatibility 报告）+ WebCompat（GitHub 上 'fixed' 里程碑）。"By selecting triaged Bugzilla bugs and WebCompat bugs marked as fixed, we ensured that all collected reports corresponded to verified XBIs."
- **漏斗**："In total, we collected 4,725 web compatibility bug reports"；过滤后 "1,052 bug reports remain"。人工复核后 "there were screenshots from 243 websites that contained an XBI. 538 screenshots were the same across browsers, likely because the underlying XBIs had been resolved, and 271 screenshots were deemed unusable, e.g., due to being blocked by bot detectors."（Fig 3 把漏斗画了出来）
- **复现尝试**："For bug reports for older Firefox versions, we reverted Selenium to that version to capture the screenshot to increase the chances of reproducing the bug."
- **标注**：第一作者一人完成。审查项包括加载是否正常、是否有报告里没提到的 XBI、是否有广告和动态元素、影响等级。"The impact scoring process was calibrated in consultation with Mozilla developers."
- **划分（微调）**："we used a statistically representative sample of 88 randomly selected bug reports (with 90% confidence and a 10% margin of error)… We omitted the bug reports used for fine-tuning during the rest of the experiments for the fine-tuned model." 是按样本随机划分，**不是按网站或应用不重叠划分**。
- **动态元素的输入工程**："Five screenshots of each site are taken and overlaid to differentiate dynamic elements (e.g., image carousels) from static elements"，间隔一秒。
- **真实 vs 合成**：全部真实，没有合成数据。代表性论证：原文未见专门论证，只在外部效度里承认偏向 Firefox。
- **大规模二级集**："1,695 websites consisting of the top 1,000 websites with the highest number of reported bugs and 695 bug reports from WebCompat. For this dataset, we did not manually filter screenshots or establish a ground truth."

### C8. 基线
- **没有外部基线**，只比自身变体：base、thinking、fine-tuned 三个 VLM，加去掉广告检测和去掉动态元素检测两种消融。
- 理由见 C6（"the expected output of the approaches is different"）。
- **候选 / 定位是否给定**：不给定。输入整页截图对，输出页面级影响等级（四分类），外加文本描述哪个元素受影响。定位只做了一个附带检查："XBIDetectivethinking's textual output identifying the XBI, correctly matched 92% of XBIs labelled in the ground truth."

### C9. 指标与统计
- **宏平均 P/R**："Precision = 1/N Σ TP_i/(TP_i+FP_i)… Where 𝑁 is the 4 impact labels"，再加 accuracy。
- **Table 2 主结果**：

| 版本 | Accuracy | Precision | Recall |
|---|---|---|---|
| base | 42% | 57% | 54% |
| thinking | 77% | 69% | 48% |
| fine-tuned | 79% | 72% | 59% |

- **消融**：去掉广告检测，thinking 降到 68%，fine-tuned 降到 76%；去掉动态元素检测，分别降到 73% 和 76%。
- **按用途合并类别**："if we combine the minor-visual and no-XBIs categories… achieving an accuracy of 85% for both versions"。同时声明："Nevertheless, it is important to consider the non-combined metrics"。
- **重复次数 / 显著性 / 置信区间**：原文未见。唯一的统计学表述是微调样本量那句 "90% confidence and a 10% margin of error"。

### C10. 真实世界评估
- 在 1,695 个网站上，"XBIDetective identified 78 XBIs (55 significant-visual, 10 minor-visual, and 13 blocked-unsupported). Note that these are realistic results, as the normal assumption is that most websites do not contain XBIs."
- **这一部分既不报 precision 也不报 recall**，因为没有 ground truth。
- 开发者确认 / 修复数：原文未见。
- 回归测试场景："allowing an extra 180 screenshot sets (998 for the regression test vs 818 for the cross browser test) to be compared."

### C11. 失败分析 / 经验教训 / Threats 要点
- **主要错误是漏报，并按类别计数**："The false negatives primarily involve missed XBIs in layout differences (34 instances), the presence of pop-ups (24 instances), the dynamic elements themselves (15 instances), an image not rendering (13 instances), and the site failing to load (7 instances)."
- **单帧静态截图缺少判断动态性的证据**（直接支撑我们"缺证据"这一类失败）："Because XBIDetective processes a single static instance of the page, it often lacks sufficient context to recognize that these elements are dynamic."
- **弹窗遮挡造成误报**（对应我们的遮挡类情况）："In some cases, a pop-up may appear in one rendering but not in another, leading XBIDetective to falsely interpret this variation as an XBI." 他们的处理办法是把含弹窗的结果单独列表；并且 "We also preliminarily explored the use of web agents to automate the task of closing pop-ups. This approach appears promising"。
- **标注者偏差**："the ground truth… was manually verified by the first author. This process may introduce bias in labelling the impact of each bug report, a task that is already inherently ambiguous. To mitigate this risk, we verified a sample of the training data for fine-tuning with Mozilla developers."
- **模型版本漂移**："New models are released at a rapid pace… newer models may perform either better or worse than the ones used with XBIDetective in this study."

### C12. 对我们的启示
1. **"看起来像截断"在相邻领域的对应物就是"动态元素 / 广告 / 弹窗"，而且单张截图天然缺证据。**
   - 依据：Sec 7.4 "processes a single static instance of the page, it often lacks sufficient context"；Sec 7.3 弹窗误报；Sec 3 用 5 帧叠加。
   - 用法：可以直接支撑我们 13 对像素完全相同、标签相反的诊断样本，以及 RQ3"缺证据 vs 误用证据"的划分。截图类方法在像素相同的情况下理论上限就是随机猜。
2. **真实问题报告的复现漏斗要完整报出来，"复现不了"本身就是结果。**
   - 依据：Sec 5.1–5.3 的 4,725 → 1,052 → 243 / 538 / 271，以及 Fig 3 的漏斗图。
   - 用法：我们的 125 份商用问题单 → 15 个页面复现 → 16 处截断，也应该画成漏斗，标明每一步排除的原因（已修复、缺 URL 或路径、设备不符等）。这样数字小反而显得诚实。
3. **没有 ground truth 的大规模运行，只报检出数量 + 教训也能发表（SEIP）；但 ISSTA 研究赛道最好补上人工核验的 precision。**
   - 依据：Sec 7 的 "78 XBIs… realistic results, as the normal assumption is that most websites do not contain XBIs"。
   - 用法：我们 RQ4 如果走"在真实应用里找新缺陷"，至少要报"报出 N 条 / 人工确认 M 条"，最好加上开发者反馈。这三篇都没有开发者确认，所以如果我们有，就是区分点。
4. **用排除式的流水线消融说明每一步证据的价值。**
   - 依据：Table 2 下半部分 "Without advertisement detection / Without dynamic element detection"，原文 "prompting the model to identify advertisements and dynamic elements, then ignore them is an essential step within the pipeline"。
   - 用法：我们的 GPT 双裁剪判别可以做"有 / 无布局树线索""有 / 无滑动后截图"的消融，并用代码判分。
5. **划分方式是个反面教材。** 他们微调集是随机抽 88 份，没有按网站隔离，也没有讨论泄漏。我们按应用不重叠划分（dev 107 / test 24），可以在方法部分明确对比"按应用 vs 随机"划分，作为严谨性卖点。依据：Sec 5.3 微调段。

---

## 三篇对照：直接针对我们的 Open questions

| Open question | ReFLAIR | A11yNavigator | XBIDetective | 建议 |
|---|---|---|---|---|
| **候选区域怎么给** | 工具自己抽控件，报告 XPath；检测和定位一体 | 工具从 DOM 抽"应可达"的候选集，再逐个判定（最接近我们的设定） | 页面级分类，定位只做附带检查（92%） | 引用 A11yNavigator 的"baseline set → per-element verdict"结构，说明解耦是合理的评测设计；端到端检测放到讨论里 |
| **基线要多完整** | 5 个工具 + 2 个 LLM 基线；拿不到的用公开结果比子集，或直接排除；明确写 "adapted" | 只比 WAVE，理由是没有同类工具 | 没有外部基线，只比自身变体 + 消融 | 用 "X-style" 命名 + 写清适配说明是被接受的；**LLM 基线要做提示工程补强版**（ReFLAIR GPT-4.1-PE） |
| **要不要完善我们自己的树 / 交互规则** | 三篇都是工具论文，只能当反例参考 | 同左 | 同左 | 我们以基准为主线时，自有规则只需证明"证据充分时可以做到"，不必追求最优 |
| **关键指标** | P/R + 成本 + 运行时间 + 消融 | P（全量）+ R（子集）+ 按键次数 + 耗时 | 宏平均 P/R + accuracy + 混淆矩阵 + 合并类别口径 | 建议报：P/R/F1 + 在看起来像截断的样本上的误报率 + 13 对诊断样本上的准确率 + 混淆矩阵；三篇**都没有显著性检验**，我们加 bootstrap CI 或 McNemar 检验就是加分项 |
| **合成注入真实性** | 三篇都没有合成数据；ReFLAIR 用新注册域名防泄漏 | — | — | 要自己补论证：注入算子对齐真实案例的根因分布（RQ1），并用 84 对真实折叠/展开页面验证失败模式是否成立 |
| **真实世界小数字怎么报** | 对 6 页的小样本，原文明说 "feasibility study, each configuration was evaluated once" | recall 只在 6 站上算，并给出人工成本理由，把 0 问题的站也列出 | 漏斗 + 只报数量 + "realistic results" | 漏斗图 + 分层 + 列出完整分布 + 明说是可行性实验 |
| **自主 agent 怎么评** | LLM 生成 Selenium 代码做展开，最多 3 轮，三种终止条件 | — | "preliminarily explored the use of web agents" 关弹窗 | 给 agent 设固定动作预算和终止条件（照 ReFLAIR 的三条），用代码判分；没跑就放进讨论或威胁 |
| **看起来像截断的情况** | 磁吸轮播、自动滚动横幅造成误报（Sec 4.1.6） | 轮播、聚焦后标签变化造成误报（Sec IV-C1） | 动态元素、弹窗造成误报，单帧缺上下文（Sec 7.3–7.4） | **三篇顶会论文都独立报告了"可滚动 / 动态 / 遮挡"造成的误判**，这是我们核心区分点（真截断 vs 看起来像截断）最有力的外部动机证据，可以放进引言或相关工作 |
