# Section 1–2 背景、动机与相关工作精写素材（学长执笔直接复用）

> **目标**：彻底扫清非鸿蒙审稿人（主要背景为 Android / Web / 通用 GUI 测试）的阅读障碍，把“为什么 `origBounds == bounds` 会裁字”“什么是滚动预算不足”“为什么在导出双坐标的鸿蒙树上依然暴露本征观测缺口”“和 OwlEyes / dVermin / ReFLAIR 的本质边界”讲透。

---

## 一、Abstract / Section 1 措辞纪律（消除三模型指出的 3 个大坑）

1. **严格区分三个概念，绝不混用**：
   - **Initial content loss（初态视觉缺失）**：初始帧 $S_0$ 上观察到的字形残缺或边缘被切；
   - **Recoverable look-alike（可恢复负例）**：有回放证据证明在允许交互下可完整读出的负例（如正常可滚露边、自动跑马灯）；
   - **Clipping defect（真截断正例）**：按本文有界交互协议（§4.1）验收后，缺失字形仍无法完整呈现的缺陷。
   - **表述收紧**：把“permanently unreachable（全称命题）”收紧为 **“not revealed under our bounded replay protocol”**；把“static upper bound”收紧为 **“high-information static baseline”**；把 41.9% 写成 **“on our controlled benchmark positives”**（不写成“41.9% of all real-world bugs”）。
2. **严禁在 Abstract 里直接跳出未解释漏斗的小分母（如 `10/16`、`5/16`）**：
   - Abstract 用定性总述；把唯一公开实证语料 **`47 条开源鸿蒙真实 GitHub Commit → 16 条严格文字字形裁切缺陷`**（见 `05_Section3`）的完整筛选漏斗放在 Section 3 开头，小分母立刻变成“逐条人工源码+运行态核查”的加分项。（注：早期未建立映射的 `108/18`、`5/18`、`14/16` 与 `45.1%` 重加权已于 Iter-2 置为 `HOLD` 并从正文草稿撤出。）

---

## 二、Section 2.1 背景核心：移动端 UI 渲染与树导出的三层机制（Three-Layer UI Pipeline）

> **直接对应配图**：[Fig2_ThreeLayer_BlindSpots_v2.pdf](file:///Users/zhangyingying/UX-Agent/docs/汇报/论文素材包_2026-12-22/vector_plates/Fig2_ThreeLayer_BlindSpots_v2.pdf)

### 英文可直接复用段落（供 Section 2.1）
> **Why Exported UI Trees Miss Text Clipping: A Three-Layer Perspective.**
> Across modern mobile UI toolkits (Android Views/Compose, Flutter, React Native, and HarmonyOS ArkUI), text rendering and inspection span three decoupled layers:
> 1. **Layer 1 — Measure & Layout Pass:** Layout constraints propagate top-down to assign each node a logical unclipped rectangle (`origBounds` in ArkUI) and a parent-clamped visible rectangle (`bounds`). When a child exceeds a non-scrollable parent, Layer 1 records a positive geometric overflow (`origBounds > bounds`). However, when a developer explicitly constrains a `Text` node's own height (e.g., `.height(9.96vp)` vs.\ a declared `14vp` `lineHeight`), the layout engine allocates that shrunken height as the node's own logical box—yielding **`origBounds == bounds` (zero geometric overflow)**.
> 2. **Layer 2 — Canvas Paint & Glyph Clipping Pass:** The text rasterizer (e.g., Skia/Rosen) paints glyph strokes whose ink extent exceeds the `9.96vp` box. Crucially, our physical Huawei Mate X5 hardware probe confirms that in ArkUI, shrinking `Text.height()` alone allows glyphs to overflow intact when `clip=false`; strokes are sheared flat **only** when canvas clipping (`clip=true`) is active on the component or an ancestor—modifying rendered pixels **without altering Layer 1 node rectangles**.
> 3. **Layer 3 — Inspection & Accessibility Tree Serialization:** Testing inspectors (`uiautomator`, `uitest dumpLayout`, Flutter Semantics) project Layer 1 rectangles and coarse boolean flags (e.g., `scrollable="true"`) into JSON/XML. They export **neither Layer 2 glyph ink bounds nor runtime scroll physics** (remaining scroll budget $B_{\max}$, touch-scroll enablement, or marquee playback state).

### 三层对照速查表（学长可直接转 LaTeX）
| 渲染层级 | 决定什么 | 静态布局树**不能**据此推出什么 |
|---|---|---|
| **Layer 1：布局测量（Measure & Layout）** | 分配节点的逻辑框与可视框，决定父子几何越界 | 节点矩形不等于实际字形墨迹（Glyph Ink）覆盖范围 |
| **Layer 2：绘制裁剪（Paint & Compositing）** | 光栅化字形笔画并在 `clip=true` 边界处切掉溢出墨迹 | 切掉笔画不会改变 Layer 1 的 `origBounds` 或 `bounds` |
| **Layer 3：无障碍/测试树投影（Tree Export）** | 序列化节点坐标与粗粒度布尔标志（`scrollable="true"`） | `origBounds == bounds` 不代表笔画完整；`scrollable="true"` 不代表能滑出来或行程足够 |

---

## 三、Section 2.2 两大核心概念的通俗定义与“双坐标导出下仍存本征缺口”防守论证

### 1. 什么叫「滚动预算不足（Scroll-Budget Clipping）」？
- **一句话物理机制**：**“容器能滚，但滚不到头（Scrollable $\neq$ Fully Reachable）。”**
- **典型真实画面**：列表或工具栏确实声明了 `Scroll` 且支持触摸滑动，但受外层固定尺寸或底部悬浮栏挤压，当用户把容器滑到物理最大行程（$B_{\max}$ 耗尽）时，末尾的文字或按钮（如 `vela` 工具栏的 `"Network: off"`、或 `personalasset` 说明页的末行）依然超出视口 $\Delta > B_{\max}$ 而露不出来。
- **静态树为什么误导大模型**：Layer 3 布局树只导出 `scrollable="true"`，不导出 $B_{\max}$ 是否大于被裁切距离 $\Delta$，导致 Claude Opus-5（`63.0%→13.0%`）和旗舰 Qwen4-Max（`64.8%→25.9%`；去 `clip` 后 `5.6%`，原容器 `0/18`）在解释中高频援引 `scrollable=true` 而漏检。

### 2. 应对“只在鸿蒙上评测”的防守论证（Intrinsic Observability Deficit Even Under Dual-Bound Export）
> **英文可直接复用段落（供 Section 2.2 / Threats，已移除自相矛盾的 “Upper-Bound” 措辞）**：
> *Why Dual-Bound ArkUI Trees Reveal Structural Observability Gaps.* Unlike Android `uiautomator` and iOS `XCTest`—which serialize only a single clipped bounding rectangle per node—HarmonyOS `uitest dumpLayout` exposes **both** unclipped `origBounds` and clipped `bounds`. Demonstrating that dual-bound geometry rules still miss 58.1% of benchmark positives ($S_2$) and frontier MLLMs suffer scroll-budget metadata collapse even with dual-bound exports shows that these observability gaps persist even when inspectors export dual coordinates rather than being solely a quirk of single-bound inspectors. (Note: we do not infer quantitative Android/iOS detector scores from ArkUI results; the cross-framework API audit in `论文必备信息` Table 2 explicitly separates documentation inspection from physical HarmonyOS probes, and does not claim universal undecidability for all static features.)

---

## 四、Section 2.3 相关工作 4 维精准切分矩阵（防“换皮 OwlEyes / dVermin / ReFLAIR”）

> **切分原则**：不要按“他们静态、我们动态”粗暴划线，要按**判定单位、观测参照、动作用途、目标级恢复是否决定标签**精准切分；且凡未原样运行原作者工具的基线，均规范表述为 **screenshot-only baseline / dVermin-style geometric rule / ReFLAIR-style adaptation**。

| 相关工作 | 判定单位 | 观测与参照 | 是否执行动作及用途 | 与本文的本质边界 |
|---|---|---|---|---|
| **OwlEyes** (ASE'20) / **Nighthawk** (TSE'23) | 整屏/区域视觉异常 | 单帧静态截图 | 否 | 检验像素异常存在性，不建模“同一目标缺失内容经交互是否可恢复”，易把原生可滚露边误报为缺陷（本文截图基线 FP 35%–60%）。 |
| **dVermin** (ASE'22) | 组件显示异常 | 跨配置（如大字号）布局树/截图对比 | 切换全局配置（非目标级滑动恢复） | 关注跨配置变化检测；本文几何规则（`S2`）借鉴其越界思想，但固定起始配置下仍面临绘制层等框（`0/33`）与滚动预算/禁滚（`0/66`）双盲区。 |
| **A11yNavigator** (ASE'25) / **Xbot** | 无障碍焦点与控件可达 | 截图 + 无障碍树 | 用动作遍历页面或检验焦点导航 | 关注控件级焦点/点击可达性，不等价于组件内部**字形笔画级（Sub-node Glyph）**视觉完整恢复。 |
| **ReFLAIR** (FSE'26) | 响应式布局溢出/重叠 | 多视口快照与局部变更检测 | 网页/视口缩放或局部试探 | 移动原生嵌套滚动中，原屏幕固定框会把外层列表平移误判为目标恢复（本文适配版 `Q6 Fixed-Box` 召回 55.6%）；即便共享节点追踪（R 100%），该启发式实现因对 `init_ov=0` 正常页默认报错导致 Spec 跌至 60%（需结合视觉语义终验，而非代表所有几何方法的普遍下限）。 |
| **本文工作** | **目标级文本字形与可达性** | **可执行 `.hap` + 双坐标树 + 交互前后帧** | **目标级有界滑屏/等待以产生恢复证据** | 首次系统解耦“交互状态未导出”与“绘制层自裁切”两类静态证据缺口，并提供可真机编译回放的 393 目标基准与四大旗舰对比。 |
