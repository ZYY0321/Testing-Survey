# Section 4 形式化判据、算子目录与真实 ArkTS 源码片段手册（学长执笔直接复用）

---

## 一、可执行形式化标签判据（Section 4.1 Executable Ground-Truth Oracle）

> 严格补齐 GPT-6.2 指出的 5 个边界规则，确保任何第三方复审者无需询问作者即可对任意案例得出唯一标签。

### 1. 协议规格（Bounded Replay Protocol $\mathcal{P}$ — Iter-2 冻结补丁）
- **输入与坐标系声明**：固定设备屏态下的运行态页面 $S_0$、待判目标文本组件 $u$（目标字符串 $T(u)$、初始裁剪框 $B_0(u)$）。**坐标系规范**：静态基准采集分辨率为模拟器 `1224 × 2776` px，物理真机 Mate X5 折叠直屏态为 `1080 × 2504` px；截图与 `dumpLayout` 坐标均采用对应设备的原生物理像素坐标系，跨设备复现时按 `target_id` / 文本内容 / 相对层次路径匹配目标节点，不跨分辨率直接比较像素绝对值。
- **步骤 1（初态缺失识别）**：检查 $S_0$ 中 $B_0(u)$ 内的可见字形。若全部字符笔画完整（无硬边界平切、无缺失字符），直接判为 **`not_truncation`（Normal Baseline）**；若同时满足样式配置（如 `TextOverflow.Ellipsis`）**且**实际渲染呈现规范省略符号且无残字笔画平切，判为 **合法省略号排除类（`not_truncation`）**；若仅裁切空白内边距（无任何字符墨迹受损），判为 **`native_whitespace_1px` 辅助对照（`not_truncation`）**。
- **步骤 2（有界交互回放 — Oracle 协议 vs 被测 Agent 预算分离）**：
  - **最近祖先选择与滑动方向**：定位 $u$ 沿祖先链向上首个 `scrollable="true"` 的容器；先沿其主轴缺失侧反向滑动（右侧缺失则向左滑、底侧缺失则向上滑），若主轴未知则按容器宽高比选主轴。
  - **触摸滑动（Swipe）**：在目标最近可滚动祖先可视区域中心带执行**最多 3 次常规滑动**（单次行程覆盖容器可视长度 50%–60%，避开系统边缘返回热区 `x < 60` 或 `x > W - 60`），每次滑后静置 `2.0–3.0s` 等待惯性/回弹稳定后采帧；换方向不增加总预算。*诚实标注（UNVERIFIED 参数）*：历史批量采集日志未统一记录固定手势速度（ms/px）与高频连续录屏帧率（仅记录起止稳定帧），因此仅采滑停帧与 `t=3.0s` 帧存在漏掉瞬态回弹/极慢跑马灯的已知协议边界（见 §6）。
  - **跑马灯等待（Wait）**：重置回 $S_0$ 后，在无触摸输入下静置等待 **`3.0s`** 并采帧，检验是否存在自动跑马灯滚出隐藏字符。
  - **协议与被测方法预算分离**：上述“≤3 次滑动 + 3s 等待”是**基准人工定标协议（Oracle）**；被测动态 Agent（如 `Q5`，上限 10 步交互，允许点击/滑动/等待）的动作预算属于方法配置，不反向定义基准标签。
- **步骤 3（逐字形跨帧恢复判据 — 明确限定在实际采样帧集合内）**：
  - **统一口径**：**每个初态缺失的字形，必须在协议采集到的稳定帧集合（初始帧 $S_0$、每次滑停稳定帧与 $t=3.0\text{s}$ 等待帧）的至少一帧中完整呈现全部笔画；允许不同字符在不同帧分别完整出现，不允许将同一个字形的两帧半字拼接为“已恢复”。** 若目标没有可滚动祖先，则跳过滑动仅执行等待；若存在多层嵌套可滚动祖先，默认沿最近可滚动祖先主轴滑动，不越层操作。
  - **目标暂时离屏 vs 身份匹配丢失**：外层列表滑动导致目标滚出视口后可滑回重新匹配属于正常离屏；仅当编译/安装/页面导航失败或页面发生意外跳转导致节点不可找回时，标为 **`env_fail` / `inconclusive`** 并从有效分母透明排除（见真机漏斗 7 例排除清单），**绝不静默转正/负例**。
- **步骤 4（独立性声明）**：所有基准真假标签均由回放截帧与人工逐条核验确定，源码变异参数仅作溯源记录、不单独作为标签依据；本地 30 条双人盲标工作台（`http://127.0.0.1:8787`）已部署就绪，盲标 Cohen's $\kappa$ 将在人工标注完成后补充汇报（当前未提前宣称已测一致率）。

### 2. 五类边界案例验收表（Oracle Acceptance Walkthrough）

| 边界场景 | 初态 $S_0$ 观测 | 回放协议动作与结果 | 唯一标签与依据 |
|---|---|---|---|
| **1. 合法省略号** | 行尾显示规范省略符号（如 `TextOverflow.Ellipsis`），无半字笔画平切 | 无需滑动（属刻意省略策略） | **`not_truncation`**（边界排除类） |
| **2. 原生可滚露边** | 列表/标签栏边缘字形被视口切半（如 `accounting` `"吃饭"`） | 沿最近可滚动祖先单次常规滑动后，缺失字符完整露出 | **`not_truncation`**（交互可恢复负例） |
| **3. 滚动预算耗尽** | 容器可滑，滑至尽头后仍有字符滞留视口外（如 `vela` `"Network: off"` 滑 204px 后仍缺 `'f'`） | 3 次常规滑动均耗尽最大行程，至少 1 个初态缺失字形从未完整出现 | **`truncation`**（正例） |
| **4. 超长文本跨帧可读** | 单行文本宽于整屏，滑前露前半段、滑后露后半段 | 左侧与右侧各字符分别在不同帧中各自完整呈现，无单字仅靠半字拼接 | **`not_truncation`**（逐字跨帧完整） |
| **5. 编译/导航/匹配失败** | 未到达目标页或页面意外跳转，无法定位目标节点 | 标记 `env_fail` / `inconclusive` | **透明排除出分母**（绝不归为正/负例） |

---

## 二、为何采用源码级 AST 变异而非直接改 UI 树/P 图（Section 4.2 直接复用）

> **Why Source-Level AST Mutation?**
> 1. **Pixel–Tree Synchronization:** Post-hoc screenshot cropping or JSON perturbation breaks layout-engine consistency between rendered glyph pixels and `bounds`/`origBounds`.
> 2. **Physical Executability:** Only compiled `.hap` binaries respond to real touch gestures, scroll physics (inertia, bounce, snap, budget exhaustion), and marquee timers on physical hardware.
> 3. **Authentic Framework Clipping Physics:** As proven by our Mate X5 hardware probe (§2.1), shrinking `Text.height()` in ArkUI leaves glyphs intact unless `clip=true` is active—framework-specific paint semantics that synthetic pixel/tree edits cannot faithfully reproduce.
> 4. **Fix Traceability:** Every operator maps directly to a concrete, fixable ArkTS layout pattern observed in real-world issues.

---

## 三、9 类基准构成与算子目录（精确合计 `234 正 + 159 负 = 393`，源码片段全部来自本地 `prepared-source.zip`）

| 算子 / 场景类别（按 UI 布局根因） | 代表 App | 真实源码变异特征（注入方向） | 是否新增外层容器 | 布局树可观测特征（含 `S2`/`S2+` 命中数） | 目标数 (`N=393`) |
|---|---|---|---|---|---:|
| **1. 固定/非滚动容器越界** (`fixed-parent-clip` 27 / `window-edge-clip` 20 / `row-width-competition` 18 / `child-overflow-clip` 18 / `ancestor-translate-clip` 12 / `content-scale-clip` 12 / misc 2) | `notebook`, `markdown-editor`, `mymemories`, `harmonygames` | 缩窄父 `Row`/`Column` 宽度、增大同行兄弟控件挤占、平移/放大子内容超出容器或窗口边界 | 部分（固定框包裹或原容器改宽） | `origBounds > bounds`，无 `scrollable=true` 祖先（`S2` 命中 `97/109`，漏 10 `window-edge`+2 视口边缘；`S2+` `109/109`） | **109 正** |
| **2. 原容器滚动预算不足** (`existing-scroll-budget-clip`) | `vela`, `personalasset` | **零包装层**：直接复用 App 原有 `Scroll`，使子内容微超最大可滚行程（如 `vela` 仅差 63px 露不出 `"Network: off"` 的 `'f'`） | **否（零包装层！）** | `scrollable="true"` 且 `origBounds > bounds`（`S2` `0/18`，`S2+` `18/18`；`S3-orig` Qwen4-Max **`0/18 (0.0%)`**、`S3-noClip` Opus-5 **`1/18 (5.6%)`**） | **18 正** |
| **3. 嵌套滚动预算不足** (`scroll-content-budget-clip`) | `pdftool`, `beichengyu` | 在 `Text` 外层套可滚动 `Scroll` 但将内容子容器宽/高锁定至不足以滚出完整尾字（如 `pdftool` `"PDF 工具"` 预算 0px） | 是（内层 `Scroll`） | `scrollable="true"` 且 `child.origBounds == viewport`（`S2` `0/36`，`S2+` `36/36`） | **36 正** |
| **4. 压矮容器 + 绘制裁剪** (`height-clip` 33 / `parent-clip` 12 / `paint-top-clip` 11 / `width-clip` 1 / 混页 `paint-top` 2) | `accounting`, `pdftool`, `wavecast`, `hibikiplayer` | 显式压矮 `Text.height(h)` 并启用 `.clip(true)`（或顶部偏移绘制裁切），字形升部/基线被水平平切 | 否 / 局部等高 `Row` | **`58/59` 为 `origBounds == bounds`（双框越界信号不可用；仅 `1/11` `paint-top-clip` 伴随越界被 `S2`/`S2+` 命中，共漏 `58/59`）** | **59 正** |
| **5. 声明可滚但代码禁滚** (`scroll-viewport-clip`，诊断边界探针) | `dailynews`, `personalasset`, `llmhelper` | 在 App 原有横向/纵向 `Scroll` 上追加 `.enableScrollInteraction(false)` | **否（原 `Scroll`）** | 树仍导出 `scrollable="true"`（`S2`/`S2+` 均 **`0/12`**） | **12 正** |
| **6. 受控可恢复滚动** (`scroll-recovery` 19 / `bounce` 18 / `inertia` 18 / `budget-recovery` 13 / `snap` 12) | `dailynews`, `hipdaoh`, `ledger`, `accounting` | 保留充足滚动行程，初态故意滚动到边缘露边位置，常规滑屏可完整恢复 | 否 / 滚动容器 | `scrollable="true"` 且 $B_{\max} \ge \Delta$ | **80 负** |
| **7. 跑马灯时间恢复** (`marquee-recovery`) | `todolist` | `.maxLines(1).textOverflow({ overflow: TextOverflow.MARQUEE }).marqueeOptions({ start: true, loop: -1 })` | 否 | `Text` 节点不导出跑马灯状态；独立 `Marquee()` 不导出 `start/loop` | **5 负** |
| **8. 未修改原生对照** (`native_scroll_peek` 45 + `native_whitespace_1px` 10) | 34 款开源 App | **零代码修改（Unmodified）**，真实打开即存在的列表/标签栏露边或 1px 空白 | **否（原生）** | 真实生产布局树（10 个留白对所有模型均 `0/10 FP`，剔除后 `N=383` F1 差值 `0.0pt`） | **55 负** |
| **9. 正常完整呈现基准页** (`normal_baseline`) | `accounting`, `todolist`, `vela` 等 15 款 | **未受损对比正常页**（与变异页成对采集，用于验证正常页面零误报与反事实对照） | **否（正常对照）** | 无越界、无笔画裁切 | **19 负** |
| **合计** | **119 款开源 App** | 完整 `S2`/`S2+` 逐算子交叉表见 `tables_latex_iter3.tex` Table 4 | — | `S2` 98/234 TP (0 FP)；`S2+` 164/234 TP (0 FP, 70 FN) | **393 (234正+159负)** |

### 真实提取的 4 组代表性 ArkTS 源码片段（可直接贴进 Section 4 Listing）

#### Listing 1：声明可滚但禁滚（`dailynews` — `NewsListView.ets:L156-159`）
```ts
// Original horizontal category Scroll bar; mutation appends .enableScrollInteraction(false)
Scroll() {
  Row({ space: 20 }) {
    ForEach(this.categories, (cat: string) => { Text(cat) })
  }
}
.scrollable(ScrollDirection.Horizontal)
.scrollBar(BarState.Off)
.width(209.54)
.backgroundColor('#f5f5f5')
.enableScrollInteraction(false)  // <-- Mutated: touch scroll disabled, yet dumpLayout still exports scrollable="true"!
```

#### Listing 2：压矮高度 + 绘制裁剪（`accounting` — `MainPage.ets:L360-367`，对应 Mate X5 Probe A/B）
```ts
// Bottom tab label "统计" (fontSize 10, lineHeight 14) shrunk to height 9.96vp + clip(true)
Row() {
  Text(title)
    .fontFamily('HarmonyHeiTi-Medium')
    .fontSize(10)
    .lineHeight(14)
    .fontWeight(500)
    .height(9.9556)   // <-- Shrinks Layer 1 allocated height below 14vp glyph ink height
    .clip(true)       // <-- Layer 2 paint shear (Mate X5 probe: removing .clip(true) leaves glyphs 100% intact!)
}.width(20.15).height(13.93).alignItems(VerticalAlign.Top)
```

#### Listing 3：零包装层原容器滚动预算不足真实源码 Diff（`vela` — `HtmlPreview.ets:L75-85`，提取自 `prepared-source.zip`）
```diff
       Scroll() {
         Row({ space: 8 }) {
-          Button('Back to editor').fontSize(13).height(36)...
-          Button('Refresh').fontSize(13).height(36)...
-          Button(this.scripts ? 'Scripts: on' : 'Scripts: off').fontSize(13).height(36)...
-          Button(this.network ? 'Network: on' : 'Network: off').fontSize(13).height(36)...
+          Button('Back to editor').fontSize(13).height(36)....flexShrink(0)
+          Button('Refresh').fontSize(13).height(36)....flexShrink(0)
+          Button(this.scripts ? 'Scripts: on' : 'Scripts: off').fontSize(13).height(36)....flexShrink(0)
+          Button(this.network ? 'Network: on' : 'Network: off').fontSize(13).height(36)....flexShrink(0)
-        }.padding({ left: 8, right: 8, top: 4, bottom: 8 })
+        }.padding({ left: 8, right: 8, top: 4, bottom: 8 }).width(410.96).clip(false)
       }.scrollable(ScrollDirection.Horizontal).scrollBar(BarState.Off).width('100%')
// Zero synthetic Scroll wrapper added: constraining original Row to width(410.96vp) (=1284px on Mate X5)
// with clip(false) leaves "Network: off" 63px past the 204px scroll budget on Mate X5 (viewport 1080px).
```

#### Listing 4：跑马灯时间恢复配置（`todolist` — `EnterPage.ets:L33-36`）
```ts
Text($r('app.string.welcome'))  // "欢迎使用待办清单"
  .fontSize(25).fontWeight(FontWeight.Bold).fontStyle(FontStyle.Italic)
  .width(185.19).maxLines(1)
  .textOverflow({ overflow: TextOverflow.MARQUEE })
  .marqueeOptions({ start: this.marqueeStarted, loop: -1, fromStart: true, step: 0.5 })
// Layer 3 dumpLayout exports ONLY type="Text" with NO marquee/start/loop indicator!
```
