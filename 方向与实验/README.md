# Mobile UI Text and Icon Clipping: Paper, Data, Rationale, and References

本目录集中存放**移动界面文字与图标截断检测**研究的最新单一权威稿件、全部原始实验数据与可复算脚本、研究设计取舍说明、代表性案例与源码差异，以及相关顶会写作对照材料。根目录的 [catalog.md](../catalog.md)、[field.md](../field.md)、[notes/](../notes/)、[reproduction/](../reproduction/) 与 [reviews/](../reviews/) 提供更广范围的 60+ 篇 GUI Testing 文献调研背景。

## 快速导航（按阅读或检索需求直达）

| 需求 | 直接查看 |
|---|---|
| **首次进入 / Agent 改稿必读总指南** | [REPO_USAGE_AND_REVISION_GUIDE.md](REPO_USAGE_AND_REVISION_GUIDE.md)（逐节顶会对照、全部实验/案例定位与改稿红线） |
| 阅读最新中英文论文（PDF / Markdown / LaTeX） | [01_paper/](01_paper/README.md)（[ISSTA_English.pdf](01_paper/ISSTA_English.pdf) · [ISSTA_中文.pdf](01_paper/ISSTA_中文.pdf) · [ISSTA_English.md](01_paper/ISSTA_English.md) · [ISSTA_中文.md](01_paper/ISSTA_中文.md) · `E.tex` / `Z.tex`） |
| 核对任意实验数字或运行复算脚本 | [02_experiments/](02_experiments/README.md)（`python3 02_experiments/scripts/recompute_all.py`） |
| 了解研究定位、边界与为什么这样设计 | [03_design_rationale/01_research_positioning_and_scope.md](03_design_rationale/01_research_positioning_and_scope.md) · [02_benchmark_and_oracle_design.md](03_design_rationale/02_benchmark_and_oracle_design.md) |
| 核查计分口径、分母隔离与已知局限 | [03_design_rationale/03_evaluation_methodology_and_caveats.md](03_design_rationale/03_evaluation_methodology_and_caveats.md) |
| 对照 ISSTA/FSE/ICSE 先例的论证与贡献尺度 | [03_design_rationale/04_issta_precedents_alignment.md](03_design_rationale/04_issta_precedents_alignment.md) |
| 查找具体应用案例、源码 Diff 与真机截图 | [04_cases_and_figures/01_representative_cases_and_diffs.md](04_cases_and_figures/01_representative_cases_and_diffs.md) · [02_operator_grounding_and_reinjection.md](04_cases_and_figures/02_operator_grounding_and_reinjection.md) |
| 查论文逐段依据与 25 篇顶会对照笔记 | [03_design_rationale/05_paragraph_evidence_map.csv](03_design_rationale/05_paragraph_evidence_map.csv) · [05_writing_references/](05_writing_references/README.md) |
| 执行独立双人盲标计算 Cohen's $\kappa$ | [02_experiments/blind_annotation_pack/](02_experiments/blind_annotation_pack/) |

## 目录结构

```text
方向与实验/
├── 01_paper/                  # 最新 acmsmall 中英文 PDF、LaTeX 源码、BibTeX 与矢量图
├── 02_experiments/            # 全部原始 CSV/JSON、冻结提示词、盲标包与便携复算脚本
├── 03_design_rationale/       # 研究主线、预言与基准设计、评测口径与 ISSTA 先例对照
├── 04_cases_and_figures/      # 代表性案例手册、29 算子回注证据与高清截图素材
└── 05_writing_references/     # 软工顶会表达手册与 12 篇核心相关论文结构化精读
```

## 核心数据口径速查（单一口径，各分母严格隔离）

- **真实世界实证**：47 条公开开源鸿蒙 UI 截断提交（15–16 条核心文字截断样本中约六成通过新增滚动修复；有双框记录样本中 5 例零几何越界）；37 款未修改开源应用折叠/展开配对（366 对标签，另含 28 款 46 对页面复查）；`Distiller` 按钮高度扫描双向阈值反例。
- **主可执行基准（HarmonyOS API 23 模拟器）**：140 款开源应用、435 个页面状态、**493 个配对评测目标**（313 正 + 180 负；423 文字 + 70 图标；含 45 个折叠屏态切换文字目标、56 个未修改原生滚动负例、10 个受控留白控制、20 对初态逐像素一致对照与 5 对完整静态输入逐字节一致对照）。
- **静态到动态核心结果（$N=493$，严格二分类计错）**：静态布局规则 $S_2$ 59.33% / $S_2^+$ 78.21% F1；五款静态图树模型 63.82%–94.96% F1（GPT-6.3-Astra 静态 94.96%，31 错）；GPT-6.3-Astra 自主交互 99.04% 严格 F1（99.20% g2 口径，6 错，140 应用聚类 Bootstrap 95% CI $[+2.40, +6.08]$ pp）。
- **属性干预与动态拆解**：74 个可滚动祖先目标上的 `scrollable` 属性变化实验（原属性 / 删除 / `unknown` / `false`；已撤回非实测剩余行程条件）；65 目标滚动/跑马灯子集（含 14 对行程不足 + 5 对手势失效）多范式对比（0-LLM 节点追踪 81.08%、单次被动回放 84.38%–86.96%、自主 93.33%）；模拟器跨家族自主探针（Opus-5.5 $n=18$ 94.12%、Qwen4-Max $n=16$ 93.33%，均 0 `tap`）。
- **外部与跨设备集合（严禁与 493 合并计分）**：21 款未修改开源应用 **30 个自然目标**（19 正 + 11 负，含 4 组缺陷→修复配对 + 1 组仅裁背景对照，仅静态评测，最高 83.33% F1）；物理华为 Mate X5 **37 个跨设备复测文字目标**（21 款应用均见于主基准，三家完整自主 `Q5`：GPT-6.2 92.0%、Qwen4-Max 80.0%、Opus-5 68.3%，均 0/10 FP，25/26 漏检为 0 动作）。
