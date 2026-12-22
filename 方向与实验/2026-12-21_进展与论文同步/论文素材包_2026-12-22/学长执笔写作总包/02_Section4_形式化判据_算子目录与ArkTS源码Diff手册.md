# Section 4 形式化判据、算子目录与真实 ArkTS 源码片段手册（学长执笔直接复用）

---

## 一、可执行形式化标签判据（Section 4.1 Executable Ground-Truth Oracle）

> 严格补齐 GPT-6.2 指出的 5 个边界规则，确保任何第三方复审者无需询问作者即可对任意案例得出唯一标签。

### 1. 协议规格（Bounded Replay Protocol $\mathcal{P}$）
- **输入**：固定设备屏态下的运行态页面 $S_0$、待判目标文本组件 $u$（目标字符串 $T(u)$、初始裁剪框 $B_0(u)$）。
- **步骤 1（初态缺失识别）**：检查 $S_0$ 中 $B_0(u)$ 内的可见字形。若全部字符笔画完整（含四周正常内边距、无硬边界平切、无缺失字符），直接判为 **`not_truncation`（Normal Baseline）**；若为开发者显式声明的 `TextOverflow.Ellipsis`（末尾呈现规范省略号 `"..."` 且无残字笔画），判为 **合法省略号排除类（`not_truncation`）**；若仅裁切空白内边距（无任何字符墨迹受损），判为 **合法留白排除类（不计入正式可恢复负例）**。
- **步骤 2（有界交互回放）**：
  - **触摸滑动（Swipe）**：沿目标所在最近可滚动祖先容器主轴方向执行**最多 3 次常规滑动**（单次行程覆盖容器可视长度 50%–60%，避开系统边缘返回热区 `x < 60` 或 `x > W - 60`），每次滑后静置 `2.0–3.0s` 等待惯性/回弹稳定后采帧；换方向不额外增加超过总预算的次数。
  - **跑马灯等待（Wait）**：若目标未通过滑动恢复，在无触摸输入下自 $S_0$ 静置等待 **`3.0s`** 并采帧，检验是否存在自动跑马灯滚出隐藏字符。
- **步骤 3（恢复判定粒度）**：
  - **跨帧可分时读完**：对于长于视口的文本，允许不同字符单元在回放序列的不同帧中分别完整呈现（不要求整串同时出现在同一帧）；
  - **单字形不可拼接**：但**同一个字符（单个汉字或字母）必须在至少一帧中完整露出全部笔画**，不能靠两帧各露出左半边和右半边拼凑算作恢复；
  - **回放异常处理**：若编译/安装/导航失败或目标节点在回放中匹配丢失，标记为 **`env_fail` / `inconclusive`** 并从有效分母中透明排除，**绝不静默转为正例或负例**。
- **步骤 4（独立性声明）**：基准全部真假标签均经独立回放采帧与人工核验确定，不依赖任何待测规则或 MLLM 预测。

---

## 二、为何采用源码级 AST 变异而非直接改 UI 树/P 图（Section 4.2 直接复用）

> **Why Source-Level AST Mutation?**
> 1. **Pixel–Tree Synchronization:** Post-hoc screenshot cropping or JSON perturbation breaks layout-engine consistency between rendered glyph pixels and `bounds`/`origBounds`.
> 2. **Physical Executability:** Only compiled `.hap` binaries respond to real touch gestures, scroll physics (inertia, bounce, snap, budget exhaustion), and marquee timers on physical hardware.
> 3. **Authentic Framework Clipping Physics:** As proven by our Mate X5 hardware probe (§2.1), shrinking `Text.height()` in ArkUI leaves glyphs intact unless `clip=true` is active—framework-specific paint semantics that synthetic pixel/tree edits cannot faithfully reproduce.
> 4. **Fix Traceability:** Every operator maps directly to a concrete, fixable ArkTS layout pattern observed in real-world issues.

---

## 三、10 类核心算子目录与真实提取的 ArkTS 源码片段（全部来自本地 `prepared-source.zip`）

| 算子类别（按 UI 布局根因） | 代表 App | 真实源码变异特征（注入方向） | 是否新增外层容器 | 布局树可观测特征 | 对应正/负例数 (`N=393`) |
|---|---|---|---|---|---:|
| **1. 固定/非滚动容器越界** (`fixed-parent-clip` / `window-edge-clip` / `row-width-competition` / `child-overflow-clip` / `ancestor-translate-clip` / `content-scale-clip`) | `notebook`, `markdown-editor`, `mymemories`, `harmonygames` | 缩窄父 `Row`/`Column` 宽度、增大同行兄弟控件挤占、平移/放大子内容超出容器或窗口边界 | 部分（固定框包裹或原容器改宽） | `origBounds > bounds`，无 `scrollable=true` 祖先（`S2` 可见） | **109 正** |
| **2. 原容器滚动预算不足** (`existing-scroll-budget-clip`) | `vela`, `personalasset` | **零包装层**：直接复用 App 原有 `Scroll`，使子内容微超最大可滚行程（如 `vela` 仅差 63px 露不出 `"Network: off"` 的 `'f'`） | **否（零包装层！）** | `scrollable="true"` 且 `origBounds > bounds`（**诱发 Opus-5/Qwen4-Max 崩塌至 0%–5.6%**） | **18 正** |
| **3. 嵌套滚动预算不足** (`scroll-content-budget-clip`) | `pdftool`, `beichengyu` | 在 `Text` 外层套可滚动 `Scroll` 但将内容子容器宽/高锁定至不足以滚出完整尾字（如 `pdftool` `"PDF 工具"` 预算 0px） | 是（内层 `Scroll`） | `scrollable="true"` 但 `child.origBounds == viewport` | **36 正** |
| **4. 压矮容器 + 绘制裁剪** (`height-clip` / `parent-clip` / `paint-top-clip` / `width-clip`) | `accounting`, `pdftool`, `wavecast`, `hibikiplayer` | 显式压矮 `Text.height(h)` 并启用 `.clip(true)`（或顶部偏移绘制裁切），字形升部/基线被水平平切 | 否 / 局部等高 `Row` | **`origBounds == bounds`（0px 几何越界，`S2/S2+` 0/33）** | **59 正** |
| **5. 声明可滚但代码禁滚** (`scroll-viewport-clip`，诊断边界探针) | `dailynews`, `personalasset`, `llmhelper` | 在 App 原有横向/纵向 `Scroll` 上追加 `.enableScrollInteraction(false)` | **否（原 `Scroll`）** | 树仍导出 `scrollable="true"`（所有静态方法 **0/12**） | **12 正** |
| **6. 受控可恢复滚动** (`scroll-recovery` / `bounce` / `inertia` / `snap` / `budget-recovery`) | `dailynews`, `hipdaoh`, `ledger`, `accounting` | 保留充足滚动行程，初态故意滚动到边缘露边位置，常规滑屏可完整恢复 | 否 / 滚动容器 | `scrollable="true"` 且 $B_{\max} \ge \Delta$ | **80 负** |
| **7. 跑马灯时间恢复** (`marquee-recovery`) | `todolist` | `.maxLines(1).textOverflow({ overflow: TextOverflow.MARQUEE }).marqueeOptions({ start: true, loop: -1 })` | 否 | `Text` 节点不导出跑马灯状态；独立 `Marquee()` 不导出 `start/loop` | **5 负** |
| **8. 未修改原生对照** (`native_scroll_peek` 45 + `native_whitespace_1px` 10) | 34 款开源 App | **零代码修改（Unmodified）**，真实打开即存在的列表/标签栏露边或 1px 空白 | **否（原生）** | 真实生产布局树（单列汇报，不与变异负例混报） | **55 负** |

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

#### Listing 3：零包装层原容器滚动预算不足（`vela` — `HtmlPreview.ets:L76-78`）
```ts
// App's original horizontal toolbar Scroll — NO artificial wrapper added
Scroll() {
  Row({ space: 8 }) {
    Button('Back to editor').fontSize(13).height(36).flexShrink(0)
    // ... sibling toolbar buttons push "Network: off" 63px past the Row's 1284px scroll limit (viewport 1080px, B_max=204px)
  }
}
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
