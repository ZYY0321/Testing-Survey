# Section 6 Threats to Validity 证据表、Artifact 复现清单与 5 条交稿红线（学长执笔直接复用）

---

## 一、Threats to Validity 结构化证据表（直接对应 §6 写作）

| 威胁类别 | 具体审稿质疑 | 我方最强现有证据 | 仍未完全排除的边界 | 论文必须写明的准确限定语（Caveat Wording） |
|---|---|---|---|---|
| **构念效度 (Construct)** | 有界回放协议（3 次滑动 / 3s 等待）是否可能把超长列表或慢速跑马灯误标为真截断？ | ① 所有基准正负例均按统一有界回放截帧与人工逐条复核定标（源码参数仅作溯源，不单作标签依据）；② 明确排除了合法省略号（`TextOverflow.Ellipsis`）、1px 空白留白与弹窗遮挡；③ 显式区分了定标协议（≤3 滑 / 3s）与被测 Agent 动作预算（`Q5` ≤10 步）。 | 极少数超过 3 秒才启动的延迟跑马灯、瞬态回弹或需 4+ 次长距离滑动的深页超出有界协议覆盖范围；且历史采集未记录固定手势速度与连续帧率（已标 `UNVERIFIED`）。 | 全文统一表述为 *“not revealed under our bounded replay protocol”*，而非绝对全称的 *“permanently unreachable”*。 |
| **内部效度 (Internal)** | 正例 100% 为源码 AST 变异注入，是否存在包装层或 `clip="true"` 侧信号泄露？ | ① 逐模型报告原始树 `S3-orig` 与去 `clip` 对照 `S3-noClip` 差值：GPT-6.2 `-1.3pt` ($p=.332$)、Opus-5 `-2.6pt` ($p=.311$)、Gemini-4 `-2.0pt` ($p=.265$)，而 **Qwen4-Max 为 `-5.7pt`（未校正名义配对检验 $p=.020$）**；② 在零包装层原容器 `existing-scroll-budget-clip`（18 例）上，Opus-5 / Qwen4-Max 同样出现漏检（`0%–5.6%`），说明无新增包装层时滚动预算崩塌依然发生。 | 未修改原生页面目前共贡献 **74 个负例**（55 原生单页 + 19 未受损正常对照页），但尚未贡献原生正例；去 `clip` 消融在 Qwen4-Max 上呈名义显著下降，且删单个字段不能排除所有其他变异结构痕迹。 | 正文坦诚声明正例均为基于真实开源 App 的受控变异，按模型与机制诚实汇报 `clip` 影响，不宣称排除所有变异痕迹；后续扩充优先补齐“走同一 AST 链路且带 `.clip(true)` 但完整可见”的配对难负例。 |
| **外部效度 (External)** | 全量基准均为 HarmonyOS/ArkUI，且物理真机动态评测仅在 Mate X5 单机型 `n=37` 上完成，结论能否泛化？ | ① 四大主流框架（Android / Flutter / RN / ArkUI）区分 API 文档核查与真机实测：在所核查的默认导出路径下，均不导出跑马灯启停，滚动余量在主流默认树中缺失（Flutter `scrollExtentMax` 常缺失或需定制），禁滚状态在 ArkUI/RN/Flutter 缺失、Android 仅部分支持；② 即便 HarmonyOS 导出了双坐标（`origBounds`+`bounds`），静态规则与前沿大模型仍暴露显著观测缺口，说明该问题为 Layer-3 树抽象的本征缺口而非单框工具特有瑕疵；③ Mate X5 `n=37` 覆盖全部 7 类机制。 | 跨框架核查为文档/接口级核查，未在 Android/iOS 真机上重跑全部 393 个目标（119 款 App）；不从 ArkUI 推出 Android/iOS 的定量分数；37 目标真机子集不能作为野生缺陷占比估计。 | 明确区分并严格隔离四个分母：全量受控基准（`393` 目标 / `119` App）、留出子集（`134`）、真机可执行子集（`37`）与公开 GitHub 实证语料（`47→16`），绝不跨口径外推。 |
| **结论效度 (Conclusion)** | 大模型 API 存在随机性与版本演进，且 `n=37` 样本量较小、同 App 存在多目标。 | ① 在 `n=134` 留出集上，GPT-6.2 / Gemini-4 / Opus-5（`S1`、`S3-orig`、`S3-noClip`）与 Qwen4-35B（`S1`、`S3-noClip`）均完成了 3 轮独立重复测算（F1 SD `0.5%–3.7%`，逐配置标明 `run_count`；`Qwen4-Max` 明确标为单轮 `R=1`）；② 在 `n=37` 真机上并列汇报 TP/FP/FN/TN、精确比较臂与 McNemar 逐目标配对正确性检验 $p$ 值（`R0→R1` GPT $p=.0039$、Gemini $p=.0215$；`S3-noClip→Q5` Qwen4-Max $p=.0391$；`R0→Q5` Opus-5 $p=.0034$），全部经 `recompute_all_tables.py` 一键重算。 | 闭源商用模型更新可能微调未来复现值；`0/10 FP` 对应单模型双侧 95% Clopper–Pearson FPR 上端点 `30.8%`（单侧 95% 上限 `25.9%`）；同 App 多目标存在轻度聚类，未做多重比较校正，显著性按探索性口径解释。 | 在 Artifact 中完整归档模型精确 ID、测试日期、提示词 SHA-256 与原始响应 JSON；将 `0/10 FP` 写为实测观察，并将 `Q5` 与 `R1` 明确界定为配置间比较而非单变量因果对照。 |

---

## 二、Artifact 复现最小闭环清单（供 Section 6 / Artifact Appendix）

> **三档交付范围透明区分**：全量 `393` 目标对应离线截图+布局树+预测重算包；其中 `44` 条具备本地可编译 `prepared-source.zip` 源码工程（最终 `37` 条在 Mate X5 零错误跑通）；面向第三方快速验收的公开 Artifact 另提供 **4 个精选端到端最小开源工程**。

1. **离线复现路线（零真机、一键重算脚本已就绪）**：
   - 输入：脱敏后的全量 `393` 开源截图（模拟器 `1224 × 2776`）+ `dumpLayout` JSON + 冻结提示词模板（SHA-256）+ 四大旗舰与规则的原始预测 JSON。
   - 一键脚本：[recompute_all_tables.py](file:///Users/zhangyingying/UX-Agent/docs/汇报/论文素材包_2026-12-22/学长执笔写作总包/recompute_all_tables.py)（直接从原始 JSON 断言队列包含关系，生成 [paper_numbers_iter3.tsv](file:///Users/zhangyingying/UX-Agent/docs/汇报/论文素材包_2026-12-22/学长执笔写作总包/paper_numbers_iter3.tsv) 131 条记录与 [empirical_47_commits_iter3.tsv](file:///Users/zhangyingying/UX-Agent/docs/汇报/论文素材包_2026-12-22/学长执笔写作总包/empirical_47_commits_iter3.tsv)，另附 [counterfactual_pairs_iter3.tsv](file:///Users/zhangyingying/UX-Agent/docs/汇报/论文素材包_2026-12-22/学长执笔写作总包/counterfactual_pairs_iter3.tsv) 16 对哈希与预测账本）。
2. **物理真机复现路线（HarmonyOS Mate X5 最小闭环）**：
   - 环境配置：Huawei Mate X5（HarmonyOS 7.0，折叠直屏态 `1080 × 2504`，默认系统字号，中文环境；与静态基准 `1224 × 2776` 模拟器分辨率已显式区分）、DevEco Studio `hvigorw` + `hdc` + `uitest`。
   - 最小可复现样例：打包提供 `vela`（`existing-scroll-budget-clip`）、`dailynews`（`scroll-viewport-clip`）、`accounting`（`height-clip` 带 vs 不带 `.clip(true)` 双探针）与 `todolist`（独立 `Marquee()` 探针）4 个开源 `.zip` 源码工程及一键构建回放脚本。
   - 合规隔离：所有华为内部商业问题单截图与内部 DTS 原始记录严格保留于本地离线，**绝不进入开源仓库或 Artifact 发布包**。

---

## 三、定时多模型自检的 5 条交稿红线（已写入每 3 小时定时审计任务）

每次定时审计只判 **PASS / FAIL**，任何一条 FAIL 立即补料重跑：
- [ ] **红线 1（定义可执行）**：复审者不问作者，也能凭 §4.1 逐字形跨帧协议与 5 类验收例唯一判定合法省略号、可滚露边、终点预算不足、跨帧可读与回放失败五个边界案。
- [ ] **红线 2（主论点双证据闭环）**：静态同输入异标签证据与 `origBounds == bounds` 真机等框缺笔证据均有原始截帧、原始 `dumpLayout` 与脚本校验支撑；移植基线均规范标注为 `-style` / `adaptation` 未冒充原工具。
- [ ] **红线 3（数字全账本可重算）**：`393`（及 `383` 敏感性）、`134` 留出集、`37` 真机配对（含嵌套 `32`）与 `47→16` 实证分母互不混用且 100% 对齐 `paper_numbers_iter3.tsv`（经 `recompute_all_tables.py` 一键重算）；四大旗舰（GPT-6.2 / Gemini-4 / Qwen4-Max / Claude Opus-5）每个 $p$ 值均显式标明比较臂与探索性口径。
- [ ] **红线 4（出版级案例图逐条可追溯）**：每张矢量案例图通过 DOM 几何 0 重叠/0 溢出审计与灰度可读性视觉复核，含真实 `target_id`、高亮树字段、源码/动作箭头与逐字可查的模型原话引文。
- [ ] **红线 5（第三方最小复现与边界诚实）**：离线重算脚本与真机最小复现说明齐全；§6 坦诚写出全正例受控、单机动态、有限预算与配对难负例后续补强计划。
