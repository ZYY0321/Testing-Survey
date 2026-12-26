# ISSTA 2027 论文推进、实验对接与顶会写作参考总导航（2026-12-26 更新）

本目录汇总了面向 **ISSTA 2027（摘要 01-08，全文 01-11）** 的全部公开素材、提示词规范与 12 篇软工顶会全文精读对照（严禁含任何商业涉密数据）。

---

## 一、实验对接（跑 Codex Agent 基线直接看这里）
- **[2026-12-26_给学弟的实验设置审查与统一提示词规范.md](./2026-12-26_给学弟的实验设置审查与统一提示词规范.md)**：Codex 防泄漏红线、可直接复用的 `AGENT_SYSTEM_PROMPT` 与静态基线提示词、截图与树脱敏对齐口径。
- 详细 SHA-256 与三模型设置体检记录（给脚本/AI 对照）：[`prompts_verbatim_iter7.md`](./论文素材包_2026-12-22/学长执笔写作总包/prompts_verbatim_iter7.md) · [`2026-12-26_三模型实验设置与提示词统一专项审查报告.md`](./2026-12-26_三模型实验设置与提示词统一专项审查报告.md)

---

## 二、整体论文背景、实证→算子→基准与全部数据总包
总导航见 **[论文素材包_2026-12-22/学长执笔写作总包/README_WRITING_KIT.md](./论文素材包_2026-12-22/学长执笔写作总包/README_WRITING_KIT.md)**，按论文章节直接取料：
- **§1–§2 背景动机、三层渲染机制与相关工作切分**：[`01_Section1-2_背景动机与相关工作精写素材.md`](./论文素材包_2026-12-22/学长执笔写作总包/01_Section1-2_背景动机与相关工作精写素材.md)
- **§3 真实开源实证（47→16 筛选漏斗、修复分布与 Commit 卡片）**：[`05_Section3_实证研究漏斗与真实开源Issue修复卡片.md`](./论文素材包_2026-12-22/学长执笔写作总包/05_Section3_实证研究漏斗与真实开源Issue修复卡片.md) · [`empirical_47_commits_iter3.tsv`](./论文素材包_2026-12-22/学长执笔写作总包/empirical_47_commits_iter3.tsv)
- **§4 形式化 Oracle 判据、9 类算子目录与真实 ArkTS 源码 Diff**：[`02_Section4_形式化判据_算子目录与ArkTS源码Diff手册.md`](./论文素材包_2026-12-22/学长执笔写作总包/02_Section4_形式化判据_算子目录与ArkTS源码Diff手册.md) · [`oracle_5cases_iter5.tsv`](./论文素材包_2026-12-22/学长执笔写作总包/oracle_5cases_iter5.tsv)
- **§5 静态 393 + 真机 37 误差分析、模型原话与图表**：[`03_Section5_定性误差分析_四大旗舰原话库与案例配文.md`](./论文素材包_2026-12-22/学长执笔写作总包/03_Section5_定性误差分析_四大旗舰原话库与案例配文.md) · [`tables_latex_iter3.tex`](./论文素材包_2026-12-22/学长执笔写作总包/tables_latex_iter3.tex) · [`figures_latex_iter7.tex`](./论文素材包_2026-12-22/学长执笔写作总包/figures_latex_iter7.tex) · [`paper_numbers_iter3.tsv`](./论文素材包_2026-12-22/学长执笔写作总包/paper_numbers_iter3.tsv)
- **§6 Threats 证据表、Artifact 复现与已核实 BibTeX**：[`04_Section6_Threats证据表_复现清单与5条交稿红线.md`](./论文素材包_2026-12-22/学长执笔写作总包/04_Section6_Threats证据表_复现清单与5条交稿红线.md) · [`references_iter7.bib`](./论文素材包_2026-12-22/学长执笔写作总包/references_iter7.bib)

---

## 三、12 篇软工/视觉顶会全文精读与写作范文对照
- **[顶会参考与写作对照/软工顶会范文原文与表达对照手册_UI测试与截断方向.md](./顶会参考与写作对照/软工顶会范文原文与表达对照手册_UI测试与截断方向.md)**：提炼 ISSTA / ICSE / FSE / ASE / TSE 顶会高频结构与地道英文表达。
- **12 篇顶会全文逐篇结构化笔记**（含摘要拆解、实证→算子/Oracle 写法、实验设置与威胁效度模板）：
  - [`A_DroidFixBench_PinATA_TIMESTUMP.md`](./顶会参考与写作对照/12篇顶会全文精读结构化笔记/A_DroidFixBench_PinATA_TIMESTUMP.md)（ISSTA'26 草稿 / ISSTA'25 / ICSE'25）
  - [`B_OwlEyes_dVermin_Nighthawk.md`](./顶会参考与写作对照/12篇顶会全文精读结构化笔记/B_OwlEyes_dVermin_Nighthawk.md)（ASE'20 / ASE'22 / TSE'23）
  - [`C_ReFLAIR_A11yNavigator_XBIDetective.md`](./顶会参考与写作对照/12篇顶会全文精读结构化笔记/C_ReFLAIR_A11yNavigator_XBIDetective.md)（FSE'26 / ASE'25 / ICSE-SEIP'26）
  - [`D_SUDFinder_Trident_UILens.md`](./顶会参考与写作对照/12篇顶会全文精读结构化笔记/D_SUDFinder_Trident_UILens.md)（TSE'26 / TSE'25 / CVPR'26）

---

## 四、欢迎学弟及合作 Agent 重点帮忙把关的“软工顶会写作八股”核查点
对照上述 12 篇顶会（特别是 `SUDFinder`、`dVermin`、`DroidFixBench`、`TIMESTUMP`），目前最值得多视角把关的 4 个严谨度环节：
1. **§3 实证研究采集与编码规范**：47 条公开 Commit 的检索关键词、仓库池筛选标准、排除规则（31 条边界项如何不漏不重）与编码一致性流程是否写得足够细，能经得起 ISSTA 实证审稿人追问。
2. **§3 → §4「实证到算子、算子到 Benchmark」的逐一溯源闭环**：明确画出哪几类算子直接来自 47→16 真实提交（如固定容器越界、绘制自裁切、可滚露边），哪几类是依据框架物理机制补充的**受控诊断探针**（如代码禁滚 `scroll-viewport-clip`、跑马灯、回弹/惯性/吸附），绝不混称“全部来自真实 Commit”，并补齐每个算子的触发条件、AST 变换规则与过滤去重说明。
3. **§4 基准构造细节与独立判据（Oracle）**：119 款 App 的筛选标准、按 App 零重叠留出（74 vs 45）的防泄漏说明、30 例抽样双人独立盲标（Cohen's $\kappa$）协议是否与顶会基准论文对齐。
4. **§5–§6 指标与 Threats 表达**：对照 `PinATA` / `ReFLAIR` / `OwlEyes` 的写法，核对实验设置透明披露与相关工作边界切分是否干净无破绽。
