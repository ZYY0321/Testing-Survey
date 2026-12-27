# ISSTA 2027 论文完整初稿交付包（2026-12-28 给共同一作）

本目录包含可直接上传 Overleaf 排版与修改的英文完整 LaTeX 稿、已编译 PDF 及逐节对应的中文完整稿。所有实验数字均统一基于终版 `452-20261225-icon-pairs-labels` 基准（统一计分主集 **$N=493$**，最新四旗舰 **GPT-6.3-Astra / Claude Opus-5.5 / Gemini-4 / Qwen4-Max** + 开源 **Qwen4-35B-A3B** + **GPT-6.3-Astra 动态 Agent**），物理 Mate X5 真机 37 题作为独立真机验证小节。

## 文件清单

- **`main.tex`** — 完整英文 LaTeX 稿（Abstract + §1–§7，零未定义引用、零 `Overfull \hbox`，可直接传 Overleaf 或切换 `acmart` 模板）。
- **`main.pdf`** — Tectonic 编译成品 PDF（内嵌 5 张矢量图与 6 张完整表格）。
- **`references.bib`** — 14 条核对过原 PDF 首页的规范 BibTeX 参考文献。
- **`论文完整初稿_中文版.md`** — 与 `main.tex` 逐节、逐表、逐数字严格对应的无废话中文完整稿，便于快速审阅与改稿。
- **`figs/`** — 5 张经 Chromium 几何自检（0 溢出、0 遮挡、最小字号 ≥10.5px）导出的矢量 PDF 插图：
  - `Fig1_Counterfactual_Teaser_v2.pdf`（初态同图反事实对照 `vela`）
  - `Fig2_ThreeLayer_BlindSpots_v3.pdf`（三层渲染管线与两个结构性观测缺口）
  - `Fig3_Empirical_Funnel_and_Grounding_v2.pdf`（47 条公开 Commit 分诊漏斗与算子依据）
  - `Fig4_Static_Failure_Cases_v4.pdf`（静态失败机制与旗舰模型原话案例）
  - `Fig5_Dynamic_Trace_Breakdown_v4.pdf`（物理 Mate X5 真机 37 题动态对比）

## 附注（详细材料索引，不占正文篇幅）

- 完整提示词与 SHA-256 校验、29 算子逐条回注测量档案、原始 CSV/JSON 账本与复现脚本均保存在同仓库 `论文素材包_2026-12-22/` 及 `harmony-truncator/docs/` 中，按需查阅。
