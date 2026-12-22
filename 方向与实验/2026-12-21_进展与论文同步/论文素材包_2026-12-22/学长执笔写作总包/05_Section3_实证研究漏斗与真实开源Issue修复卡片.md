# Section 3 实证研究漏斗、真实开源 GitHub Commit 卡片与算子映射（学长执笔直接复用）

> **核心用途（Iter-3 唯一实证口径）**：本文件将 **47 例开源鸿蒙真实 GitHub Commit（完整 47 条结构化编码表已导出至 [empirical_47_commits_iter3.tsv](file:///Users/zhangyingying/UX-Agent/docs/汇报/论文素材包_2026-12-22/学长执笔写作总包/empirical_47_commits_iter3.tsv)）→ 16 条严格文字字形裁切缺陷** 锁定为 Section 3 的**唯一主实证语料**；`125` 条商业问题单仅作脱敏工业界背景动机，不再与开源实证或受控基准混报；早期草稿中未建立逐例映射的 `108/18`、`5/18`、`14/16` 及 `45.1%` 重加权已在总账 [paper_numbers_iter3.tsv](file:///Users/zhangyingying/UX-Agent/docs/汇报/论文素材包_2026-12-22/学长执笔写作总包/paper_numbers_iter3.tsv) 置为 **`HOLD`** 并从正文草稿撤出。

---

## 一、全论文实证语料分母总账（绝不混用分母！）

| 语料来源 | 总量 | 严格筛选漏斗（严禁跳步） | 核心实证结论（精确限定在对应分母内） | 合规与公开状态 |
|---|---:|---|---|---|
| **语料 A：开源鸿蒙真实 GitHub Issue/PR/Commit** (`q7_47_coded_1220.json`) | **47** | 47 条经人工按统一判据分诊：<br>• **16 条**严格属于**范围内文字字形裁切**<br>• 31 条归为边界排除类（9 过早省略、6 遮挡/重叠、5 整控件推屏外、5 可恢复正常交互、3 非文字、3 仅背景溢出） | • 在 16 条严格文字截断真实 Commit 中：**10/16（62.5%）通过新增滚动/横滑可达路径修复**，4/16（25.0%）通过增大空间/改尺寸修复，2/16（12.5%）通过省略/换行修复；<br>• 在 16 条真实缺陷的布局树核查中：**5/16（31.3%）表现为 `origBounds == bounds`（树无越界痕迹）**，8/16 为树可见越界，1/16 节点未导出，2/16 无图树证据。<br>• 即使放宽至全部 47 条开源提交，**28/47（59.6%）**仍采用新增滚动路径修复。 | **100% 公开可查**（含 GitHub Commit 链接，可直接进正文与 Artifact） |
| **语料 B：真实商业多形态问题单（工业界背景调研）** | **125** | 73 款商业应用 125 条折叠/多屏截断问题单（文本初筛统计高频场景成因）→ 其中 **15 组**在物理 Mate X5 真机完成单/双屏实采复现 | 仅用于背景动机（展示弹窗/筛选框、列表边栏、开合重排等高频诱因）；**不与开源受控基准混报检出率**。 | 商业截图与内部单号严格本地脱敏，**不入开源仓库** |
| **语料 C：未修改开源 App 折叠屏双态实采** | **37 款** | 37 款一行未改开源鸿蒙 App 在 Mate X5 单屏 vs 展开双屏实测（74 屏态） | 刚性文字截断率从单屏 `2.7% (1/37)` 升至展开双屏 `8.1% (3/37)`，如 `harmonygames`（49px）与 `hibikiplayer`（88px）仅展开态触发。 | **100% 开源可公开**（已制 `Case5`） |

---

## 二、6 张代表性开源真实 Bug / Fix 映射卡（可直接写入 §3 并配 Fig. 3）

| 卡片 ID | 开源项目与公开 Commit 链接 | 真实缺陷症状 | 布局树可观测性 | 开发者真实修复方式 | 对应的基准变异机制（“同一机制”，非“同一 Bug”） |
|---|---|---|---|---|---|
| **D19** | **NeriPlayer** (`suyunxing/NeriPlayer-HarmonyOS`, commit `af4ca38d`) | 旧版 YouTube Music 标签尾字缺失，组件右侧越屏 66px | **`origBounds == bounds`**（树无越界痕迹） | **新增横向滚动路径（Scroll）** | `scroll-recovery`（论证：开发者常通过新增滚动路径而非改小字号修复截断；注：不直接推出原缺陷属于“已有容器预算耗尽”） |
| **D29** | **Ordo** (`hanser-yinlang/ordo`, commit `56cb9a9c`) | 设置面板底边 2487px，“切换完成 / 删除”项绘制到面板外被裁 | **`origBounds == bounds`**（树无越界痕迹） | **新增纵向 `Scroll` 容器** | `height-clip` / `scroll-content-budget-clip` |
| **D09** | **知乎++** (`zhuoyi233/zhihu-plus-plus-HMOS`, commit `e2afdab5`) | 主题色输入框尾部文字硬裁切不可见 | **`origBounds == bounds`**（树无越界痕迹） | **新增滚动/横滑路径** | `height-clip` / `scroll-recovery` |
| **D15** | **Linys Browser** (`awaLiny2333/LinysBrowser_NEXT`, commit `ab385ee1`) | 历史编辑操作栏按钮与文本过长，右侧硬边界裁切 | 树可见越界（`orig != bounds`） | **外层包裹横向 `Scroll`** | `row-width-competition` / `scroll-recovery` |
| **D23** | **Symbolu** (`awaLiny2333/Symbolu_NEXT`, commit `1d5dd2c9`) | 名称胶囊从右侧伸出视口，尾部文字硬裁不可见 | 树可见越界（`orig != bounds`） | **新增横向 `Scroll` 可达性** | `fixed-parent-clip` / `window-edge-clip` |
| **D07** | **武科大助手** (`gqy114/WUST-Helper-Harmony`, PR `#42`) | 校车线路标题尾部字形硬裁切 | **`origBounds == bounds`**（树无越界痕迹） | 改为显式省略/换行/限行策略 | 支撑“合法 `TextOverflow.Ellipsis` 必须作为排除边界类单列” |

---

## 三、§3 实证发现直接可用的英文段落（含精准漏斗与防攻击限定语）

> **Empirical Grounding in Open-Source HarmonyOS Commits (§3).**
> To ground our problem formulation and benchmark operators in real developer practice, we manually inspected **47** public HarmonyOS UI clipping commits/PRs across open-source GitHub repositories. Filtering out 31 boundary cases (9 premature ellipses, 6 widget occlusions, 5 off-screen widgets, 5 recoverable scroll states, 3 non-text assets, and 3 background-only overflows) yields **16** strictly in-scope text glyph-clipping defects. Two findings directly motivate our executable benchmark design:
> 1. **Adding Scroll Reachability Is the Dominant Fix (10/16 = 62.5%; 28/47 across the full corpus):** Rather than shrinking font sizes or deleting text, developers most frequently resolve clipping by wrapping overflowing rows/panels in a `Scroll` container (e.g., *NeriPlayer*, *Ordo*, *Linys Browser*, *Symbolu*). This directly motivates evaluating whether initially clipped text becomes reachable via bounded scrolling rather than relying solely on single-frame static screenshots. *(Writing caveat: claiming that a specific post-fix initial frame still clips requires verifying its post-fix runtime screenshot, rather than inferring solely from the `Scroll` diff.)*
> 2. **Observed Zero-Overflow Cases in Practice (5/16):** Five of the 16 in-scope real-world text clipping bugs were observed with `origBounds == bounds` in their inspected layout trees (e.g., *NeriPlayer*, *Ordo*, *Zhihu++*, *WUST-Helper*; among the remaining 11, 8 exhibit geometric overflow, 1 has an unexported node, and 2 lack runtime tree evidence). We report `5/16` strictly as the observed zero-overflow count in this curated corpus rather than a complete tree-invisibility rate or market-wide prevalence.

---

## 四、对应矢量图与 LaTeX `\caption{}`（[Fig3_Empirical_Funnel_and_Grounding_v2.pdf](file:///Users/zhangyingying/UX-Agent/docs/汇报/论文素材包_2026-12-22/vector_plates/Fig3_Empirical_Funnel_and_Grounding_v2.pdf)）
```latex
\caption{Empirical grounding of our problem formulation and mutation operators in 47 public HarmonyOS GitHub commits (\S\ref{sec:empirical}).
(a)~Filtering funnel from 47 coded UI commits to 16 strictly in-scope text glyph-clipping bugs, alongside observed developer fix strategies (62.5\% add scroll reachability) and layout-tree observability (31.3\% exhibit \texttt{origBounds == bounds}).
(b)~Representative public commits showing how real-world defects motivate each benchmark operator mechanism without claiming equivalence between controlled mutations and wild bugs.}
```
