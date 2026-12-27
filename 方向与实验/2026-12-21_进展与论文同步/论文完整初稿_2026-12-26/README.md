# ISSTA 2027 论文完整初稿（2026-12-28 v3 交接版）

本目录可直接打包上传 Overleaf（`XeLaTeX`）或本地 `tectonic -X compile main.tex` 一键编译。

## 文件清单
- `main.tex` / `main.pdf`：完整英文稿源码与已编译 PDF（零编译报错、零未解析引用/标签、含全部 5 张矢量图与 9 张核心实验表）。
- `references.bib`：16 篇逐篇核对原文的 BibTeX 文献库（含 `AccessiText ESEC/FSE'22`、`GUIPilot ISSTA'25`、`ReFLAIR FSE'26`、`SUDFinder TSE'26`、`PinATA ISSTA'25`、`TIMESTUMP ICSE'25`、`A11yNavigator ASE'25`、`dVermin ASE'22` 等）。
- `论文完整初稿_中文版.md`：与 `main.tex` 逐节、逐表、逐数字 100% 对齐的中文完整稿。
- `figs/`：5 张通过 Chromium 几何审计的矢量图（`Fig1`–`Fig5`）。

## v3 核心升级（2026-12-28）
1. **统一主线与学术措辞收敛**：全篇收束至核心科学问题 *“When is static observation insufficient for detecting mobile UI clipping defects?”*，压缩摘要密度，移除所有推销式表述，修正中文摘要跑马灯笔误，将相关工作（Section 6）与效度威胁（Section 7）独立成章，并按 ISSTA 2027 CFP 增补 `Data Availability`。
2. **新增 6 组 `scrollable` 元数据因果干预实验（Table 5，$n=74$，888 次调用 0 报错）**：跨 `GPT-6.3-Astra` / `Claude Opus-5.5` / `Qwen4-Max` 因果证明 `scrollable="true"` 与 `type="Scroll"` 压制视觉推理，且补齐 Layer-3 运行时滚动物理字段后三款模型直接升至 `89.8%–100.0% F1`（负例特异度 100%）。
3. **新增单次脚本被动回放 $R_1$ vs 闭环自主 Agent 拆解（Table 7，$n=65$）+ 选择性分层分流（$N=493$）**：证明单次被动回放（4–8 s）已将三款模型收敛至 `84.4%–87.0% F1`（解开 4–5/5 字节全同对），自主规划再降 7 例误报（+6.4 pp F1 / +20.0 pp Spec）；`S2+` Tier-1 分流可零损失保持 `99.20%`（g2）/ `99.04%`（严格）F1 并省 45.2% 平均耗时与 43.3% Token。
4. **新增严格独立未修改开源野生验证集（Table 8，$n=30$，跨 21 开源仓库，0 报错）**：19 野生正例 + 11 野生负例（含 5 组官方修复前后配对），复现 0/7 内部裁切盲区并揭示 $S_2^+$ 在野生背景裁切上精确率跌至 73.3%。
5. **补齐应用级统计严谨性**：140 应用聚类 Bootstrap（$B=10,000$，$\Delta\text{F1}=+4.24\text{ pp}$ 95% CI $[+2.60,+6.15]\text{ pp}$）、按应用/算子宏平均、467/493（94.7% = 99.15% 静态 F1）vs 26/493（5.3% = 0.0% 静态）结构分解、双动态 F1 口径（99.20% / 99.04%）、双耗时口径（3.7× / 6.8×）及 Mate X5 跨设备重叠透明披露。

## 截稿前仍需人工配合项（1 月 11 日前）
- **独立双人盲标一致性（Cohen's $\kappa$）**：建议优先对 20 对同图对（40 目标）+ 70 图标 + 26 禁滚/跑马灯 + 静动分歧目标完成独立盲标并填入 Section 7。
