# 仓库使用与论文修订指南（面向协作者与 AI Agent）

本指南说明 `Testing-Survey/方向与实验/` 目录的组织逻辑、论文各节与软工顶会先例的对应关系、全部实验数据与案例的检索路径，以及改稿时必须遵守的口径与红线。建议协作者及其 AI Agent（如 Claude Code / Codex）在修改论文或核查证据前先通读本文。

---

## 一、快速上手：Agent 常用操作路径

1. **快速通读与检索全文**：直接读取无 LaTeX 宏残留的 Markdown 镜像 [01_paper/ISSTA_English.md](01_paper/ISSTA_English.md)（英文）与 [01_paper/ISSTA_中文.md](01_paper/ISSTA_中文.md)（中文）；最终修改统一落回 [01_paper/E.tex](01_paper/E.tex) 与 [01_paper/Z.tex](01_paper/Z.tex)。
2. **核对任意实验数字**：在仓库根目录运行零依赖复算脚本：
   ```bash
   python3 方向与实验/02_experiments/scripts/recompute_all.py
   ```
   如需按论文表格逐行核对，直接查 [02_experiments/data/verification_tables/](02_experiments/data/verification_tables/) 下的 31 张核验 CSV。
3. **追踪某一段话的数据来源**：查 [03_design_rationale/05_paragraph_evidence_map.csv](03_design_rationale/05_paragraph_evidence_map.csv)，可直接定位正文中各段落对应的原始日志、核验脚本与证据表。
4. **查某篇引用文献的上下文与原文页码**：查 [05_writing_references/citation_line_map.csv](05_writing_references/citation_line_map.csv)（14 条 BibTeX 引用在 `E.tex` / `Z.tex` 中的精确行号）、[05_writing_references/top_venue_25_papers_index.csv](05_writing_references/top_venue_25_papers_index.csv)（25 篇顶会论文公开链接与重点页码）与 [05_writing_references/top_venue_74_page_notes.csv](05_writing_references/top_venue_74_page_notes.csv)（74 条页级精读笔记）。
5. **编译与 18 页上限检查**：在 `01_paper/` 目录运行 `tectonic -r 3 E.tex`（与 `Z.tex`），确保英文版正文 + 附录 A + Data Availability **严格落在第 18 页内**，References 从第 19 页开始，且 PDF 中 `??` / `[?]` 均为 0。

---

## 二、论文各节与顶会写作先例的对照关系

以下映射表说明论文每一节参考了哪些软工顶会（ISSTA / ICSE / FSE / ASE / TSE）的结构与论证尺度，改稿时可直接翻阅对应笔记文件对齐口径：

| 论文位置 | 参考的核心顶会先例 | 学了什么写作与论证方式 | 仓库内对应对照文件 |
|---|---|---|---|
| **Abstract & §1 引言** | `DroidFixBench` (ISSTA '26)、`XBIDetective` (ICSE '26)、`PinATA` (ISSTA '25)、`Ma11y` (ISSTA '24)、`SetDroid` (ISSTA '21)、`Xiong et al.` (ISSTA '23)、`AccessiText` (FSE '22) | 第一句直切评测/技术缺口，不铺“移动应用很重要”套话；摘要零括号、不拿 99.04% 自我削弱，重点突出“静态基准掩盖的失效模式 + 基准可复现评测价值”；引言以 `vela` 双版本图 1 具象化核心矛盾 | [05_writing_references/04_issta_6papers_abstract_intro_alignment.md](05_writing_references/04_issta_6papers_abstract_intro_alignment.md)<br>[05_writing_references/01_se_top_venue_expression_guide.md](05_writing_references/01_se_top_venue_expression_guide.md) |
| **§2–§3 问题界定与实证研究** | `SUDFinder` (TSE '26)、`dVermin` (ASE '22)、`OwlEyes` (ASE '20) | 实证不是独立背景堆砌，而是直接推导出后续变异算子与真值规则（如 `Symbolu`/`xbot` 对比、`NeriPlayer`/`Zhihu++` 双框对照、`Distiller` 留白扫描）；跨屏态配对仅作机制例证，不做全生态流行率外推 | [03_design_rationale/01_research_positioning_and_scope.md](03_design_rationale/01_research_positioning_and_scope.md)<br>[05_writing_references/02_core_papers_structured_notes/B_OwlEyes_dVermin_Nighthawk.md](05_writing_references/02_core_papers_structured_notes/B_OwlEyes_dVermin_Nighthawk.md) |
| **§4 可执行基准与 29 算子** | `DroidFixBench` (ISSTA '26)、`MDroid+`、`Ma11y` (ISSTA '24) | 坦诚区分可控源码变异样本与未修改原应用样本，强调实时交互真值与首屏逐像素一致配对的诊断价值，并用 Table 2 回注敏感性分析论证算子现实保真度 | [03_design_rationale/02_benchmark_and_oracle_design.md](03_design_rationale/02_benchmark_and_oracle_design.md)<br>[05_writing_references/02_core_papers_structured_notes/A_DroidFixBench_PinATA_TIMESTUMP.md](05_writing_references/02_core_papers_structured_notes/A_DroidFixBench_PinATA_TIMESTUMP.md) |
| **§5–§6 实验设计与 RQ1–RQ4** | `PinATA` (ISSTA '25)、`ReFLAIR` (FSE '26)、`A11yNavigator` (ASE '25) | 效仿 `PinATA` 区分最终分类结果与动作/断言忠实度（如 `HomeNapod` 收起面板绕过滚动、真机零动作早停）；效仿 `ReFLAIR` 拆解固定手势脚本与自主智能体的收益与成本；每个 RQ 均以核心发现导语开头并以 `Answer to RQ` 收束 | [05_writing_references/03_issta_5papers_results_alignment.md](05_writing_references/03_issta_5papers_results_alignment.md)<br>[03_design_rationale/04_issta_precedents_alignment.md](03_design_rationale/04_issta_precedents_alignment.md) |
| **§7–§9 讨论、效度威胁与相关工作** | `Walsh et al.`、`Viser`、`TIMESTUMP`、`ReFLAIR`、`PinATA`、`DroidFixBench` 等 14 篇正式引用 + 25 篇对照库 | 讨论直接落到测试基础设施（导出 `enableScrollInteraction`/剩余行程）与智能体动作约束/防早停；效度威胁按外/构念/内/可靠性四维诚实交代局限 | [05_writing_references/05_related_work_literature_synthesis.md](05_writing_references/05_related_work_literature_synthesis.md)<br>[05_writing_references/top_venue_25_papers_index.csv](05_writing_references/top_venue_25_papers_index.csv) |

---

## 三、全部实验清单与数据定位

所有实验原始文件集中在 [02_experiments/data/](02_experiments/data/)，逐表核验快照在 [02_experiments/data/verification_tables/](02_experiments/data/verification_tables/)，冻结提示词原文与 SHA-256 在 [02_experiments/prompts/](02_experiments/prompts/)：

| 实验模块 | 正文位置与表格 | 样本规模与协议 | 原始数据文件 |
|---|---|---|---|
| **1. 真实开源修复与跨屏实证** | §3.1–3.4、Table 1、Table 2、Appendix A | 35 仓库 47 条记录；37 应用 366 对跨屏标签 + 28 应用 46 对复查（92 屏无框扫描）；`Distiller` 56 配置留白扫描 | `empirical_47_commits.csv`、`dual_posture_37apps_matched.csv`、`dual_posture_92_screens.csv` |
| **2. 主可执行基准（模拟器）** | §4.3、§6.1–6.2、Table 3–5、Table 7 | 140 应用 435 状态 **493 目标**（313 正 + 180 负，含 20 对首屏同图、5 对同图同树）；2 规则 + 5 模型（纯图 / 图树）+ GPT-6.3-Astra 自主交互 | `g2_493_cases.csv`、`g2_20_pairs.csv`、`expA_unified493_*.json` |
| **3. `scrollable` 属性干预** | §6.1、Fig. 5、Table 6 | **74 个可滚动祖先目标**（18 原容器行程不足 + 16 禁用触控 + 20 新增行程不足 + 20 正常）；三模型 5 组报告设定（A–E） | `expC_causal_scrollable_74.json`、`verification_tables/属性汇总.csv` |
| **4. 动态四层拆解（脚本 vs 自主）** | §6.2、Table 8 | **65 个滚动/跑马灯子集**（30 正 + 35 负，含 14 对行程不足 + 5 对禁滚）：节点追踪、单次脚本回放（三模型）与自主智能体对照 | `expP_passive_replay_65.json`、`verification_tables/12_脚本末帧节点复算65.csv`、`14_表8逐目标65.csv` |
| **5. 模拟器跨家族自主探针** | §6.2、§8 | Opus-5.5（$n=18$，94.12% F1）与 Qwen4-Max（$n=16$，93.33% F1）在同图对切片上的实时自主轨迹（因磁盘满重置中断，定位为补充探针） | `expD_emulator_cross_family.json` |
| **6. 物理 Mate X5 真机复测** | §6.2、Table 9 | 21 款主基准重叠应用的 **37 个文字目标**（27 正 + 10 负）：GPT-6.2、Qwen4-Max、Opus-5 静态 / 回放 / 完整自主与节点追踪对照 | `matex5_n37_live_q5_q6.json`、`matex5_n37_r0_r1_summary.json`、`matex5_n37_qwen4max_r0_r1.json`、`matex5_n37_controls.json` |
| **7. 未修改原应用与真实修复** | §6.3、Table 10 | 21 开源仓库 **30 个原应用目标**（19 正 + 11 负，含 4 组开发者修复前后配对 + 1 组仅裁背景对照，仅静态评测） | `expW_wild30_unmodified.json`、`verification_tables/02_原应用30.csv` |
| **8. 3 次重复稳定性检验** | §8 Reliability | GPT-6.3-Astra、Opus-5.5、Qwen4-Max 在 Wild-30 与 20 对上的 3 次独立重复均值与标准差 | `expM10_3run_stability.json` |
| **9. 离线分层路由与代价** | §6.4、Table 11 | 基于初始布局告警的离线策略组合（省去 201/493 = 40.8% 智能体执行、45.2% 模型时间，与原应用 4 例误报边界对照） | `g2_493_cases.csv`、`verification_tables/04_交互和成本493.csv` |

---

## 四、代表性案例、源码 Diff 与图片素材检索

如需替换、核对或补充正文案例与插图，按以下路径查找：

- **正文全部核心案例手册与源码 Diff**：[04_cases_and_figures/01_representative_cases_and_diffs.md](04_cases_and_figures/01_representative_cases_and_diffs.md)
  - 含 `vela`（图 1 同屏不同滚动终点）、`accounting`（图 2 双框一致绘制自裁切）、`dailynews`（图 4 禁用触控但 `scrollable=true`）、`HarmonyGames` & `OhRedisTool`（图 3 展开屏分栏裁切与滚动恢复）、`Symbolu` / `NextE` / `xbot`（开发者滚动修复对照）、`NeriPlayer` / `Zhihu++` / `WUST` / `CampusFlow` / `Petrelgram`（RQ3 真实修复与仅裁圆角背景反例）、`HomeNapod`（自主智能体收起 RSS 面板绕过滚动缺陷）、`HibikiPlayer`（真机上沿截断仍可读导致零动作早停）、`pdftool`（滚后节点漂移对比固定坐标）、`Distiller`（留白 vs 字形高度双向扫描）。
- **29 个变异算子的现实依据与回注复现记录**：[04_cases_and_figures/02_operator_grounding_and_reinjection.md](04_cases_and_figures/02_operator_grounding_and_reinjection.md)（对应 §4.3 Table 2）。
- **正文矢量图与高清原图素材**：论文正式插图在 [01_paper/figs/](01_paper/figs/)（`toolbar.pdf`、`i2-43.png`、`i2-41.png`、`observed.pdf`、`bygroup.pdf`）；额外备选真机与案例截图在 [04_cases_and_figures/assets/](04_cases_and_figures/assets/)。

---

## 五、修订核心考量与硬性红线（改稿前必读）

1. **论文立意红线：这是基准与预言实证论文，不拿 `99.04%` 当主卖点**
   - 摘要与结论不要突出“某闭源模型交互后达到 99.04% F1”，以免审稿人认为“问题已被现成模型解决、基准已饱和”。
   - 真正的核心卖点是**静态基准掩盖的三类反直觉失效模式**：（a）布局树并非单调有益（5 对同图同树硬上限 + 可滚动属性反向误导模型）；（b）更高自主性不等价于更可靠预言（固定脚本以极低耗时达到相当召回，自主智能体反而在 `HomeNapod` 绕过待测滚动或在真机零动作早停）；（c）未修改原应用中几何越界不等于内容丢失（留白/圆角背景误报）。
2. **分母严格隔离红线**
   - `493` 主集、`30` 原应用静态集、`37` 真机跨设备集、`65` 动态子集、`74` 属性干预集、`18/16` 跨家族探针各有独立协议与覆盖范围，**严禁将不同队列的分母相加或跨队列比较排名**。详见 [03_design_rationale/03_evaluation_methodology_and_caveats.md](03_design_rationale/03_evaluation_methodology_and_caveats.md)。
3. **已撤回实验红线（`F_oracle_budget` 臂）**
   - `expC_causal_scrollable_74.json` 原始日志中保留了 `F_oracle_budget` 臂的历史记录，但因其中剩余滚动行程来自真值/算子预设而非端侧实测，正文 Table 6 及所有说明均已正式剔除，**改稿严禁重新引用该臂数据（原 89.80%–100.00%）**。
4. **审慎外推红线**
   - 5 对同图同树硬上限仅限定在**当前静态观测接口**（截图 + 序列化脱敏布局树）下成立，不泛化为“结合源码分析或完整运行时属性也不可区分”；
   - 删除 `origBounds` 仅称作**单框表示消融**，不宣称完整等价模拟 Android/iOS；
   - 37 款应用跨屏态配对仅作机制展示，不宣称展开屏在全生态上具有统计显著的缺陷率上升；
   - 模拟器 GPT 静态（Codex，94.96%）与 REST（93.05%）接口差异、Opus-5.5/5.6 版本差异已在正文脚注与 §8 诚实披露，改稿时勿删去。
5. **格式与篇幅红线**
   - ISSTA 2027 `acmsmall` 模板限制正文 + 附录 + Data Availability **严格不超过 18 页**（References 不计入）。当前 `E.tex` 刚好压在第 18 页末，任何扩写都必须配等量精简，并在提交前复核页数与零未解析引用。
6. **待补开放项**
   - 独立双人盲标一致性 $\kappa$ 工具包已准备在 [02_experiments/blind_annotation_pack/](02_experiments/blind_annotation_pack/)（163 个高争议风险目标的去标签盲标表 + 隔离真值钥匙 + `compute_cohens_kappa.py`）。完成独立盲标后，可将初始一致率、Cohen's $\kappa$ 与裁决结果直接补充至 §8 Internal Validity。
