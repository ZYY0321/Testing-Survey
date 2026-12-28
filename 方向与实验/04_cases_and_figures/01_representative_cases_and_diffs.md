# 代表性案例手册、ArkTS 源码差异与配图索引

本文件汇总论文中反复引用的全部真实与受控代表性案例，涵盖问题动机、三层观测盲区、静态失效机理、动态动作偏离、未修改自然修复以及跨屏态回归，并给出同目录 `assets/` 中的对应截图路径。

---

## 1. 核心反事实与动机案例

### 1.1 `vela` — 初态逐像素一致、滑动结果分叉（论文首图 `01_paper/figs/toolbar.pdf`）
- **机制**：零外包原生 `Scroll` 容器内的 `Row` 宽度受限，按钮 `"Network: off"` 在初态右边界（$x=1080$）被切开。两版初态截图逐像素一致（$\text{MAE}=0.0$），且树中均导出 `scrollable="true"`。
- **物理 Mate X5 实测结果**：正常对照版一次水平滑动即完整露出按钮（终态可见框 `[719, 220, 1055, 333]`）；短行程缺陷版滑动 204 px 触顶后仍有 63 px（含末尾字母 `"f"`）停留在视口外（两次滑动后可见框保持 `[807, 220, 1080, 333]`，第二次像素差值为 0）。
- **代表性 ArkTS 变异代码（`HtmlPreview.ets`）**：
```ts
Scroll() {
  Row({ space: 8 }) {
    Button('Back to editor')...flexShrink(0)
    Button(this.network ? 'Network: on' : 'Network: off')...flexShrink(0)
  }.padding({ left: 8, right: 8, top: 4, bottom: 8 }).width(410.96).clip(false)
}.scrollable(ScrollDirection.Horizontal).width('100%')
```
- **配图**：[Hero_FullPhone_Counterfactual_Vela.png](assets/Hero_FullPhone_Counterfactual_Vela.png) · 论文首图 [../01_paper/figs/toolbar.pdf](../01_paper/figs/toolbar.pdf)

### 1.2 `Linys Browser`（`ab385ee1`）— 真实开源滚动修复动机案例
- **机制**：真实开源鸿蒙浏览器中长文本/工具栏发生溢出裁切，开发者通过在外部包裹 `Scroll` 容器完成修复。修复后初始画面边缘依然可见局部裁切，若静态回归测试只查初始单帧，会将已生效的修复误报为截断缺陷。

---

## 2. 两类检查树盲区代表案例

### 2.1 `dailynews` — 代码禁滚但检查树仍报 `scrollable="true"`（Gap 1）
- **机制**：容器显式设置 `.enableScrollInteraction(false)` 禁用手势滚动，但 `uitest dumpLayout` 依然导出 `scrollable="true"`。
- **表现**：在 16 例 `scroll-viewport-clip` 上，加树后 4 款静态多模态模型召回跌至 `0/16`，`Opus-5.5` 跌至 `1/16`；而物理真机自主智能体（`GPT-6.2`、`Qwen4-Max`、`Opus-5`）与模拟器动态均在实滑零位移后 100% 检出。
- **ArkTS 片段（`NewsListView.ets`）**：
```ts
Scroll() {
  Row({ space: 20 }) { ForEach(this.categories, (c) => Text(c)) }
}.scrollable(ScrollDirection.Horizontal).width(209.54)
 .enableScrollInteraction(false)
```
- **配图**：[Case1_DisabledScroll_DailyNews_MateX5.png](assets/Case1_DisabledScroll_DailyNews_MateX5.png)

### 2.2 `accounting`（“统计”）— 绘制层自裁切致 `origBounds == bounds`（Gap 2）
- **机制**：在 Mate X5 真机 A/B 探针中，仅限制 `Text.height(9.96vp)` 且 `clip=false` 时，“统计”底部笔画完整溢出；开启 `.clip(true)` 后底部笔画被画布切平，但布局树双框保持 `origBounds == bounds`（零几何越界）。
- **ArkTS 片段（`MainPage.ets`）**：
```ts
Row() {
  Text(title).fontSize(10).lineHeight(14).height(9.9556).clip(true)
}.width(20.15).height(13.93).alignItems(VerticalAlign.Top)
```
- **配图**：[Case4_HeightClip_WithVsWithoutClip_MateX5.png](assets/Case4_HeightClip_WithVsWithoutClip_MateX5.png)

### 2.3 `Distiller`（“取消” / “绑定”）— 固定几何阈值双向失效反例
- **机制**：逻辑高度 55 px 的真实弹窗按钮，在 $\tau=4$ px 规则与 56 组候选框/取整扰动下：
  - 自收缩至 42/42 px（`origBounds == bounds`）：切除 13 行含 185/250 非背景像素（146/172 前景笔画），几何规则检出 **0/56**（漏报）；
  - 保持逻辑高 55 px、可见高限至 50 px：仅切 5 行纯背景留白（0 前景像素损），几何规则触发 **56/56** 误报；可见高仅增 1 px 至 51 px 后，字形完全相同而告警翻转为 **0/56**。

### 2.4 `personalasset` 与独立 `Marquee()` 探针
- **滚动预算不足**：[Case2_ScrollBudget_PersonalAsset_MateX5.png](assets/Case2_ScrollBudget_PersonalAsset_MateX5.png)
- **跑马灯不导出播放状态**：[Case3_StandaloneMarquee_MateX5_Probe.png](assets/Case3_StandaloneMarquee_MateX5_Probe.png)（静态五模型在 10 例 `marquee-recovery` 上 10/10 全部误报）。

---

## 3. 动态交互中的关键机制案例

### 3.1 `HomeNapod` — 自主智能体动作偏离（改变周围布局掩盖滚动缺陷）
- **涉及目标**：主基准 5 对逐字节同图同树配对中的 2 个禁滚图标正例 `892860da8c3577cefd32`（配对键 `9d044dd2eb4b81524f65`）与 `ac6f7a1b50ddbc155bad`。
- **行为分化**：
  - `GPT-6.3-Astra`（模拟器）：两次上滑均见零位移后，转而点击图标上方不相关的折叠栏标题（“通过 RSS 地址添加播客”），面板收起使图标整体上移 554 px 并露出原先缺失的 23 行像素，遂判为 `not_truncated`（在严格滚动预言下漏检）。
  - `Claude Opus-5.5`（模拟器跨家族探针，0 `tap`）：在配对 `9d044dd2eb4b81524f65`（正例 `892860da8c3577cefd32` + 负例 `ccb152d3538f6eb651c7`）上两版各上滑一次即整对判对；在第三个图标 `245208e3dc8143fe8c20` 上 `GPT-6.3`、`Opus-5.5` 与 `Qwen4-Max` 均仅凭滑动判对。

### 3.2 `pdftool` — 固定屏幕坐标框外层平移漂移
- **机制**：在物理 Mate X5 真机 `Q6` 对比中，滑动导致外层列表整体平移、无关文字移入原固定屏幕坐标框（`fixed_diff = 0.325`），使固定框规则误以为目标已恢复（F1 仅 69.8%）；升级节点追踪后 F1 升至 93.1%，但因缺乏视觉语义在无越界负例上产生 4/10 FP。

---

## 4. 未修改野生应用与跨屏态案例

- **4 组未修改开源缺陷→修复配对（Wild-30）**：
  - `CampusFlow`（滚动截断）：仅 `Gemini-4` 同时判对修复前后；`S2+`、`GPT-6.3`、`Opus-5.5`、`Qwen4-Max` 在修复后可滚版本上误报。
  - `WUST-Helper`（内部双框重合裁切）：规则 `S2/S2+` 漏检，五款多模态模型全部判对修复前后。
  - `Zhihu++`（内部双框重合裁切）：`Opus-5.5`、`Gemini-4`、`Qwen4-Max` 判对修复前后；`S2/S2+`、`GPT-6.3`、`Qwen4-35B` 漏检修复前版本。
  - `NeriPlayer`（溢出截断）：全部规则与模型均判对修复前后。
  - 另 1 组仅裁背景负例配对 `Petrelgram`（圆角按钮仅裁切背景、文字完整）：`S2+` 与四款商用模型均误报较早版本，仅 `S2` 与 `Qwen4-35B-A3B` 正确排除。
- **跨屏态折叠/展开真实案例（Corpus B & 附录 92 屏前瞻扫描）**：
  - `harmonygames`：展开后启用双栏 `Navigation`，左侧列表宽从 956 px 缩至 626 px，状态文字右端被切 49 px 且实滑位移 0 px。配图：[Case5_WildOpenSource_HarmonyGames_MateX5.png](assets/Case5_WildOpenSource_HarmonyGames_MateX5.png) · [FullPhone_Wild_HarmonyGames_MateX5.png](assets/FullPhone_Wild_HarmonyGames_MateX5.png) · [harmonygames_single.png](assets/harmonygames_single.png) / [harmonygames_dual.png](assets/harmonygames_dual.png)
  - `cqufinal`（92 屏前瞻扫描确认样例）：配图 [cqufinal_single.png](assets/cqufinal_single.png) / [cqufinal_dual.png](assets/cqufinal_dual.png)
  - `hibikiplayer`：展开态下欢迎语下移至屏底，出现 88 px 裁切。
