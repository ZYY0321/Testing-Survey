# ISSTA 2027 论文执笔总包导航索引（Co-Author Writing Kit — Portable Edition）

> **一键核验状态（Iter-5）**：全部数字由 [`recompute_all_tables.py`](./recompute_all_tables.py) 直接从原始 JSON 严格重算（零算术冲突）；5 张 ACM 双栏 LaTeX 主表经 `tectonic` 实编验证 **0 `Overfull \hbox`、0 错误**；5 张出版级矢量主图（Fig. 1–Fig. 5）全部 100% 开源、通过 DOM 0 重叠审计与灰度视觉复核，且每张图每个面板均可按 [`figure_provenance_iter4.tsv`](./figure_provenance_iter4.tsv) 逐项溯源。

---

## 一、按论文章节直接取料索引（全部为仓库相对路径，GitHub 可直接点击）

| 论文章节 | 执笔素材 Markdown | 对应 LaTeX 表格 | 对应出版级矢量图（PDF / PNG） | 对应机器可读账本（TSV） |
|---|---|---|---|---|
| **Abstract & §1 Intro / §2 Background & RW** | [`01_Section1-2_背景动机与相关工作精写素材.md`](./01_Section1-2_背景动机与相关工作精写素材.md) | [`tables_latex_iter3.tex`](./tables_latex_iter3.tex) (`tab:frameworks`) | [`Fig1_Counterfactual_Teaser_v1.pdf`](../vector_plates/Fig1_Counterfactual_Teaser_v1.pdf) · [`Fig2_ThreeLayer_BlindSpots_v2.pdf`](../vector_plates/Fig2_ThreeLayer_BlindSpots_v2.pdf) | [`counterfactual_pairs_iter3.tsv`](./counterfactual_pairs_iter3.tsv) |
| **§3 Empirical Study (47→16 Public Commits)** | [`05_Section3_实证研究漏斗与真实开源Issue修复卡片.md`](./05_Section3_实证研究漏斗与真实开源Issue修复卡片.md) | 漏斗与 6 张 Commit 卡片见正文 | [`Fig3_Empirical_Funnel_and_Grounding_v2.pdf`](../vector_plates/Fig3_Empirical_Funnel_and_Grounding_v2.pdf) | [`empirical_47_commits_iter3.tsv`](./empirical_47_commits_iter3.tsv) |
| **§4 Oracle Protocol & Executable Benchmark** | [`02_Section4_形式化判据_算子目录与ArkTS源码Diff手册.md`](./02_Section4_形式化判据_算子目录与ArkTS源码Diff手册.md) | [`tables_latex_iter3.tex`](./tables_latex_iter3.tex) (`tab:benchmark`) | 4 组真实 ArkTS 源码 Diff（含 `vela` 真实 diff） | [`oracle_5cases_iter5.tsv`](./oracle_5cases_iter5.tsv) |
| **§5 Static & Live Mate X5 Evaluation** | [`03_Section5_定性误差分析_四大旗舰原话库与案例配文.md`](./03_Section5_定性误差分析_四大旗舰原话库与案例配文.md) | [`tables_latex_iter3.tex`](./tables_latex_iter3.tex) (`tab:static-main`, `tab:live-37`, `tab:s2-attrib`) | [`Fig4_Static_Failure_Cases_v3.pdf`](../vector_plates/Fig4_Static_Failure_Cases_v3.pdf) · [`Fig5_Dynamic_Trace_Breakdown_v3.pdf`](../vector_plates/Fig5_Dynamic_Trace_Breakdown_v3.pdf) · [`Fig_E2_FourFamily_Evidence_Lift.pdf`](../Fig_E2_FourFamily_Evidence_Lift.pdf) | [`paper_numbers_iter3.tsv`](./paper_numbers_iter3.tsv) (131 行) |
| **§6 Threats to Validity & Artifact** | [`04_Section6_Threats证据表_复现清单与5条交稿红线.md`](./04_Section6_Threats证据表_复现清单与5条交稿红线.md) | 4 维 Threats 证据表见正文 | 全图溯源表见右列 | [`figure_provenance_iter4.tsv`](./figure_provenance_iter4.tsv) |
| **全局总览与核心数据大表** | [`../论文必备信息与核心素材总包_2026-12-22.md`](../论文必备信息与核心素材总包_2026-12-22.md) | 预览 PDF：[`tables_latex_iter3_preview.pdf`](./tables_latex_iter3_preview.pdf) | 编译日志：[`tectonic_compile_iter4.log`](./tectonic_compile_iter4.log) | 一键重算：[`recompute_all_tables.py`](./recompute_all_tables.py) |

---

## 二、快速核验命令（供作者与审稿复现）
1. **重算全部 131 条数字与 47 条实证 Commit 表**：
   ```bash
   python3 recompute_all_tables.py
   ```
2. **ACM 双栏 LaTeX 表格真编译与隔离冷启动校验（0 `Overfull \hbox` + 字节级重算一致）**：
   - 详见编译预览 PDF [`tables_latex_iter3_preview.pdf`](./tables_latex_iter3_preview.pdf)、编译日志 [`tectonic_compile_iter4.log`](./tectonic_compile_iter4.log) 与隔离冷启动总验日志 [`coldstart_verification_iter6.log`](./coldstart_verification_iter6.log)。
