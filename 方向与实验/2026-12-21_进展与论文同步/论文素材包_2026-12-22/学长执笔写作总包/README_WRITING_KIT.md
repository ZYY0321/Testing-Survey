# ISSTA 2027 论文执笔总包导航索引（Co-Author Writing Kit — Iter 8 Final Signoff Edition）

> **一键核验状态（Iter-8 终审封箱）**：全部 131 条数字与 47 条实证 Commit 表由 CLI 可移植脚本 [`recompute_all_tables.py`](./recompute_all_tables.py) 从原始 JSON 冷启动字节级重算一致（详见 [`coldstart_verification_iter6.log`](./coldstart_verification_iter6.log)）；5 张 ACM 双栏 LaTeX 主表（[`tables_latex_iter3.tex`](./tables_latex_iter3.tex)）与 5 张出版级矢量主图环境（[`figures_latex_iter7.tex`](./figures_latex_iter7.tex)）均经 `tectonic` 实编验证 **0 `Overfull \hbox`、0 错误**；全部主实验冻结提示词原文与 UTF-8 SHA-256 已原样导出（[`prompts_verbatim_iter7.md`](./prompts_verbatim_iter7.md) + [`prompt_sha256_iter7.tsv`](./prompt_sha256_iter7.tsv)）；参考文献模板 [`references_iter7.bib`](./references_iter7.bib) 严格遵守“未核实条目标注并注释隔离，不把占位符排进正文 PDF”。

---

## 一、按论文章节直接取料索引（全部为仓库相对路径，GitHub 可直接点击）

| 论文章节 | 执笔素材 Markdown | 对应 LaTeX 表格 / 图环境 / 文献 | 对应出版级矢量图（PDF / PNG） | 对应机器可读账本（TSV） |
|---|---|---|---|---|
| **Abstract & §1 Intro / §2 Background & RW** | [`01_Section1-2_背景动机与相关工作精写素材.md`](./01_Section1-2_背景动机与相关工作精写素材.md) | [`tables_latex_iter3.tex`](./tables_latex_iter3.tex) (`tab:frameworks`) · [`figures_latex_iter7.tex`](./figures_latex_iter7.tex) (`Fig1–2`) · [`references_iter7.bib`](./references_iter7.bib) | [`Fig1_Counterfactual_Teaser_v1.pdf`](../vector_plates/Fig1_Counterfactual_Teaser_v1.pdf) · [`Fig2_ThreeLayer_BlindSpots_v2.pdf`](../vector_plates/Fig2_ThreeLayer_BlindSpots_v2.pdf) | [`counterfactual_pairs_iter3.tsv`](./counterfactual_pairs_iter3.tsv) |
| **§3 Empirical Study (47→16 Public Commits)** | [`05_Section3_实证研究漏斗与真实开源Issue修复卡片.md`](./05_Section3_实证研究漏斗与真实开源Issue修复卡片.md) | [`figures_latex_iter7.tex`](./figures_latex_iter7.tex) (`Fig3`) · 6 张 Commit 卡片见正文 | [`Fig3_Empirical_Funnel_and_Grounding_v2.pdf`](../vector_plates/Fig3_Empirical_Funnel_and_Grounding_v2.pdf) | [`empirical_47_commits_iter3.tsv`](./empirical_47_commits_iter3.tsv) |
| **§4 Oracle Protocol & Executable Benchmark** | [`02_Section4_形式化判据_算子目录与ArkTS源码Diff手册.md`](./02_Section4_形式化判据_算子目录与ArkTS源码Diff手册.md) | [`tables_latex_iter3.tex`](./tables_latex_iter3.tex) (`tab:benchmark`) · [`prompts_verbatim_iter7.md`](./prompts_verbatim_iter7.md) | 4 组真实 ArkTS 源码 Diff（含 `vela` 真实 diff） | [`oracle_5cases_iter5.tsv`](./oracle_5cases_iter5.tsv) · [`prompt_sha256_iter7.tsv`](./prompt_sha256_iter7.tsv) |
| **§5 Static & Live Mate X5 Evaluation** | [`03_Section5_定性误差分析_四大旗舰原话库与案例配文.md`](./03_Section5_定性误差分析_四大旗舰原话库与案例配文.md) | [`tables_latex_iter3.tex`](./tables_latex_iter3.tex) (`tab:static-main`, `tab:live-37`, `tab:s2-attrib`) · [`figures_latex_iter7.tex`](./figures_latex_iter7.tex) (`Fig4–5`) | [`Fig4_Static_Failure_Cases_v3.pdf`](../vector_plates/Fig4_Static_Failure_Cases_v3.pdf) · [`Fig5_Dynamic_Trace_Breakdown_v3.pdf`](../vector_plates/Fig5_Dynamic_Trace_Breakdown_v3.pdf) · [`Fig_E2_FourFamily_Evidence_Lift.pdf`](../Fig_E2_FourFamily_Evidence_Lift.pdf) | [`paper_numbers_iter3.tsv`](./paper_numbers_iter3.tsv) (131 行) |
| **§6 Threats to Validity & Artifact** | [`04_Section6_Threats证据表_复现清单与5条交稿红线.md`](./04_Section6_Threats证据表_复现清单与5条交稿红线.md) | 4 维 Threats 证据表 + 冻结提示词账本 | 全图 12 面板 64 字符十六进制 SHA-256 溯源表见右列 | [`figure_provenance_iter4.tsv`](./figure_provenance_iter4.tsv) · [`prompt_sha256_iter7.tsv`](./prompt_sha256_iter7.tsv) |
| **全局总览、编译预览与汇报完整手机首图** | [`../论文必备信息与核心素材总包_2026-12-22.md`](../论文必备信息与核心素材总包_2026-12-22.md) | 表格预览：[`tables_latex_iter3_preview.pdf`](./tables_latex_iter3_preview.pdf) · 图预览：[`figures_latex_iter7_preview.pdf`](./figures_latex_iter7_preview.pdf) | 汇报完整手机首图：[`Hero_FullPhone_ProblemOverview.png`](../Hero_FullPhone_ProblemOverview.png) · [`Hero_FullPhone_Counterfactual_Vela.png`](../Hero_FullPhone_Counterfactual_Vela.png) · [`FullPhone_Wild_HarmonyGames_MateX5.png`](../FullPhone_Wild_HarmonyGames_MateX5.png) | 一键重算：[`recompute_all_tables.py`](./recompute_all_tables.py) |

---

## 二、Artifact 打包输入与快速核验清单（供匿名复现包准备）

1. **离线重算脚本与预期输出（已通过 `/tmp` 隔离冷启动验证）**：
   - 运行命令：
     ```bash
     python3 recompute_all_tables.py \
       --scratch-dir <path_to_raw_prediction_jsons> \
       --live-dir <path_to_matex5_live_json> \
       --pairs-csv <path_to_16pairs_manifest_csv> \
       --out-dir ./recomputed_out
     ```
   - 必需离线输入 JSON（待匿名打包时归档至 `artifact/data/`，严禁包含任何华为内部商业记录或 `.env`）：
     - `benchmark350_all_targets_s2_1221.json`、`q4_static_all393_1220.json`、`h2_350_all393_s3_noclip_1221.json`、`qwen4max_all393_s1_s3_s3nc_1222.json`、`test134_3runs_summary_1221.json`、`ablation_e1_glyph_zoom_1222.json`、`ablation_e2_replay_evidence_1222.json`、`live_q5_q6_sub60_results_1222.json`、`q7_47_coded_1220.json`（均在本地实验目录已核验）。
   - 校验日志：[`coldstart_verification_iter6.log`](./coldstart_verification_iter6.log)（字节级 SHA-256 一致）、[`tectonic_compile_iter4.log`](./tectonic_compile_iter4.log)（5 张表 0 Overfull）、[`tectonic_figures_iter7.log`](./tectonic_figures_iter7.log)（5 张图 0 Overfull）。
2. **真机最小复现 4 工程清单（面向 01-07 匿名包打包）**：
   - `vela`（`existing-scroll-budget-clip`）、`dailynews`（`scroll-viewport-clip`）、`accounting`（`height-clip` `.clip(true)` vs `false` 双探针）、`todolist`（独立 `Marquee()` 探针）——4 个开源源码 `.zip` 与回放脚本在本地构建机就绪，匿名化清理后于 `01-07` 封包上传。
3. **投稿前仍待人工完成的两项收口（明确不造假）**：
   - `references_iter7.bib` 中标有 `% TODO-VERIFY` 的作者名/页码/DOI 字段，由一作合稿时从 ACM DL / IEEE Xplore 直接粘贴补全；
   - 30 道分层样本的双人独立盲标复核与仲裁前 Cohen's $\kappa$（本地盲标工作台 `127.0.0.1:8787` 已就绪，节点 `01-05`）。
