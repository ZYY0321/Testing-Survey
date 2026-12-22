# Section 5 定性误差分析：四大旗舰真实错判原话库与配图精写稿（学长执笔直接复用）

> **严谨与坐标系声明（Iter-3 核验）**：以下全部引文均 100% 逐字提取自已保存的模型对外 JSON `reason` 输出（存档于 `coauthor_extracted_materials_1222.json` 与 `ablation_e1_glyph_zoom_1222.json`），零编造、零补写私有思维链；含 `...` 处均为对同一条完整 JSON `reason` 的逐字节选（非拼凑）。**坐标系与输入变换说明**：静态基准（`S1`/`S3` 及 E1 4× 放大）引文来自 `1224 × 2776` px 模拟器采集（故出现 `x=1224`、`y=2682`），物理真机（`R0`/`R1`/`Q5`）引文来自 Huawei Mate X5 折叠直屏态 `1080 × 2504` px（故出现 `x=1080`）；同一 `target_id` 在跨设备或跨放大倍数对比时，其像素输入存在设备/缩放变换差异，已在图注中显式标注。另注意：模型 `reason` 仅说明其在解释中援引了 `scrollable=true`，不单独等同于内部因果归因；单次手势 0 像素变化仅说明该次手势未观测到位移。

---

## 一、四大旗舰错判原话库（Verbatim Error-Quote Book，按 5 类机制分类）

### 桶 1：盲信 `scrollable=true` 导致的滚动预算崩塌（Scroll-Budget Metadata Illusion）
1. **案例 `vela`（`existing-scroll-budget-clip`，零包装原容器，目标 `"Network: off"`，真值：`truncation`）**
   - **Qwen4-Max 静态 `S3-orig`（❌ FN）**：
     > *"The 'Network: off' button is cut at the screen edge (`bounds` right 1224 vs `origBounds` 1456), **but its ancestor Scroll node is `scrollable=true` with `clip=true` and its Row child `origBounds` extends to 1387**..."*
   - **Qwen4-Max 被动回放 `E2 R1`（❌ 依然 FN！哪怕手里拿着滑完截帧）**：
     > *"The target button sits in a horizontally scrollable Scroll container (`scrollable=true`, Row `origBounds` width 1284 > viewport 1080), so the right-edge cut is normal scroll peek..."*
   - **Claude Opus-5 静态 `S3-noClip`（❌ FN）**：
     > *"The 'Network: off' button is clipped at the right screen edge (`bounds` width 131 vs `origBounds` width 363), **but its parent Scroll container is scrollable**, so this is normal horizontal scroll peek content that can be scrolled into view."*
   - **Qwen4-Max 主动真机 Agent `Q5`（✓ 2 步滑屏后逆转 TP！）**：
     > *"After one swipe the row `origBounds` shifted to `[-204,208][1080,358]` (full 204px budget consumed), and a second identical swipe produced 0 pixel change with the button's `origBounds` still extending to x=1143 beyond the 1080 content edge. The missing glyphs cannot be revealed by scrolling."*

2. **案例 `personalasset`（`existing-scroll-budget-clip`，零包装原容器，目标“说明”段落末行，真值：`truncation`）**
   - **Claude Opus-5 静态 `S3-noClip`（❌ FN）**：
     > *"The text is cut off at the bottom of the viewport, **but it sits inside a scrollable ancestor (`Scroll bounds [0,463][1224,2682], scrollable=true`)**, so the remaining lines are reachable by normal scrolling rather than permanently clipped."*
   - **Qwen4-Max 主动真机 Agent `Q5`（✓ 3 步滑屏后逆转 TP！）**：
     > *"The final line '没法用华为云' is visibly cut mid-glyph at the bottom edge. Two upward swipes produced 0.000 pixel change, confirming the Scroll is already at its maximum extent and cannot reveal the remaining ~31px of text."*

### 桶 2：代码禁滚但树仍报 `scrollable=true`（Disabled Scroll）
- **案例 `dailynews`（`scroll-viewport-clip`，目标 `"互联网"`，真值：`truncation`）**
  - **GPT-6.2 静态 `S3-noClip`（❌ FN）**：
    > *"The final glyph of '互联网' is visibly cut at x=966, the horizontal scroll viewport's right edge. The text's original bounds extend to x=1001 and its row extends to x=1524, **so scrolling can reveal the full label**."*
  - **Qwen4-Max 被动回放 `E2 R1`（❌ 依然 FN！）**：
    > *"The target '互联网' sits in a horizontally scrollable tab bar (`Scroll scrollable=true`), so the right-edge glyph cut is normal scrollable peek."*
  - **Qwen4-Max 主动真机 Agent `Q5`（✓ 5 步交互逆转 TP！）**：
    > *"Four horizontal swipes across the tab row produced zero pixel movement, and tapping/selecting the tab did not auto-scroll it into view. No marquee motion either. True truncation."*

### 桶 3：绘制层自裁切导致的“0 动作字形盲视”（Fine-Glyph 0-Action Misses）
- **案例 `accounting`（`height-clip`，目标 `"统计"`，`origBounds == bounds == [779,2258][842,2289]`，真值：`truncation`）**
  - **GPT-6.2 物理真机 Live Agent（❌ 0 动作 FN）**：
    > *"Both characters in the highlighted '统计' tab label are fully visible, with no clipped strokes."*
  - **Qwen4-Max 物理真机 Live Agent（❌ 0 动作 FN）**：
    > *"The close-up shows both glyphs complete with no cut-off edges. It is a static tab bar label, not scrollable or marquee."*
  - **Claude Opus-5 物理真机 Live Agent（❌ 0 动作 FN）**：
    > *"The close-up crop shows both characters rendered completely and crisply within the red target box... its bounding box (63x31 px) fully contains the text."*
  - **Gemini-4（1× 原图直接 ✓ TP！）**：
    > *"The bottom strokes of the tab label characters '统计' are visibly sliced off horizontally in the 1:1 crop."*
  - **GPT-6.2 4× 放大+红框边界诊断 E1（✓ 精确对应同一目标 `accounting` `"统计"`，`ablation_e1_glyph_zoom_1222.json`）**：
    > *"The magnified crop shows the bottom of “统” shaved flat, cutting off its lower hook. The text node’s bounds match its original bounds, but neither the node nor its ancestors are scrollable, so scrolling cannot recover the missing stroke."*
- **案例 `wavecast`（`height-clip`，目标 `"应用详情"`，真值：`truncation`）**
  - **GPT-6.2 Live（❌ 0 动作 FN）**：*"All four characters in '应用详情' are fully visible, with no clipped strokes."*
  - **GPT-6.2 4× 放大+红框边界诊断 E1（✓ 挽救 TP）**：*"The magnified crop shows multiple glyph strokes in '应用详情' cut flat at the bottom edge."*

### 桶 4：一行未改原生滚动露边的静态误报（Unmodified Native Scroll-Peek FPs）
- **案例 `accounting`（`native_scroll_peek`，原生分类栏 `"吃饭"`，真值：`not_truncation`）**
  - **Gemini-4 静态 `S3-noClip`（❌ FP）**：
    > *"The text '吃饭' is visually cut off on the left side, confirmed by `origBounds` (`[-23,1791][58,1838]`) extending outside `bounds` (`[0,1791][58,1838]`), and there is no indication that this specific element is scrollable."*
- **案例 `pdftool`（`native_scroll_peek`，原生页面 `"页面编辑"`，真值：`not_truncation`）**
  - **Qwen4-Max 纯视觉 `S1`（❌ FP）**：
    > *"The header title text inside the red box is horizontally sliced at the top, with the upper portion permanently clipped by the top edge/status bar overlap."*

### 桶 5：脚本启发式（ReFLAIR Fixed-Box & Node-Tracking）的实机失效轨迹
- **Fixed-Box 假阴性（`pdftool` `scroll-content-budget-clip`，`"PDF 工具"`，`init_ov = 36px`）**：
  - Step 1 `swipe_left` → `fixed_diff = 0.000`（横向滑不动）；
  - Step 2 `swipe_up` → 外层整页列表向上滚动，原屏幕坐标框内像素全变（`fixed_diff = 0.325 > 0.12`，目标 `"PDF 工具"` 已滚出屏幕 `tr_found = False`），Fixed-Box 误以为“框内变了就是恢复了”→ 错判 **`not_truncation`**！
- **Node-Tracking 语义假阳性（`todolist` `normal_baseline`，`"欢迎使用待办清单"`，`init_ov = 0px`）**：
  - 3 次滑屏均未移动节点（`dx = 0, dy = 0`），几何启发式因未观测到“移动+溢出归零”直接默认报 **`truncation`**（导致 `Spec` 跌至 `60.0%`，4/10 误报）！

---

## 二、4 张出版级矢量图的 LaTeX `\caption{}` 与正文精写段（直接复制粘贴）

### Fig. 1（放 §1 引言 Teaser，100% 开源可公开）：[Fig1_Counterfactual_Teaser_v1.pdf](file:///Users/zhangyingying/UX-Agent/docs/汇报/论文素材包_2026-12-22/vector_plates/Fig1_Counterfactual_Teaser_v1.pdf)
- **LaTeX Caption**：
  ```latex
  \caption{Pixel-identical counterfactual pair (\texttt{P12}, open-source \textit{vela}, ``Network: off''; decoded initial RGB SHA-256 identical, $\text{MAE}{=}0.0$, see \texttt{counterfactual\_pairs\_iter3.tsv}).
  (a)~Both variants present the exact same initial screenshot and the same Layer-3 attribute \texttt{scrollable="true"}, capping any deterministic vision-only detector ($S_1$) at 0/16 pairwise discrimination across our 16 pixel-identical pairs (measured $S_1$: 0--2/16).
  (b)~Under bounded physical Mate~X5 swiping, the recoverable control reveals the complete label, whereas the insufficient-scroll-budget variant exhausts its 204\,px scroll budget and leaves the trailing ``f'' clipped.}
  ```

### Fig. 2（放 §2.1 背景机制）：[Fig2_ThreeLayer_BlindSpots_v2.pdf](file:///Users/zhangyingying/UX-Agent/docs/汇报/论文素材包_2026-12-22/vector_plates/Fig2_ThreeLayer_BlindSpots_v2.pdf)
- **LaTeX Caption**：
  ```latex
  \caption{Two structural evidence gaps in mobile UI layout trees (\S\ref{sec:background}).
  (a)~\textbf{Unexported reachability physics:} scrollable containers with sufficient budget ($B_{\max} \ge \Delta w$), insufficient budget ($B_{\max} < \Delta w$, e.g., \textit{vela}), or disabled touch scrolling collapse to the identical Layer-3 attribute \texttt{scrollable="true"}.
  (b)~\textbf{Paint-level self-clipping:} shrinking \texttt{Text.height()} below glyph ink height with \texttt{clip=true} shears strokes flat while leaving zero layout overflow (\texttt{origBounds == bounds}); our Mate~X5 hardware probe confirms that removing \texttt{.clip(true)} leaves glyphs intact.}
  ```

### Fig. 4（放 §5.2 定性错误分析）：[Fig4_Static_Failure_Cases_v3.pdf](file:///Users/zhangyingying/UX-Agent/docs/汇报/论文素材包_2026-12-22/vector_plates/Fig4_Static_Failure_Cases_v3.pdf)
- **LaTeX Caption**：
  ```latex
  \caption{Qualitative error analysis of high-information static baselines across three failure modes (\S\ref{sec:eval-static}).
  (a)~\textbf{Scroll-budget collapse} (\textit{vela}): \textsc{Qwen4-Max} and \textsc{Opus-5} cite \texttt{scrollable="true"} in their explanations even though exhausting the 204\,px scroll budget on Mate~X5 leaves ``Network: off'' clipped.
  (b)~\textbf{Paint-level 0-action glyph misses} (\textit{accounting}, target \texttt{e53276c2...}, ``Tongji''): all three live agents miss sheared bottom strokes on 1$\times$ Mate~X5 crops ($1080{\times}2504$) when \texttt{origBounds == bounds}, whereas \textsc{Gemini-4} (1$\times$ Mate~X5) and magnified \textsc{GPT-6.2} (4$\times$ E1 crop, $1224{\times}2776$, same target) detect them.
  (c)~\textbf{Disabled scroll \& marquee}: static models miss \texttt{enableScrollInteraction(false)} (\textit{dailynews}) and cannot verify unexported \texttt{Marquee()} playback state without temporal observation.}
  ```

### Fig. 5（放 §5.3 物理真机动态交互评测）：[Fig5_Dynamic_Trace_Breakdown_v3.pdf](file:///Users/zhangyingying/UX-Agent/docs/汇报/论文素材包_2026-12-22/vector_plates/Fig5_Dynamic_Trace_Breakdown_v3.pdf)
- **LaTeX Caption**：
  ```latex
  \caption{Dynamic verification on physical Huawei Mate~X5 ($n{=}37$, 27 positives + 10 negatives; \S\ref{sec:eval-live}).
  (a)~On \textit{pdftool}, outer-list scrolling fools fixed-box pixel differencing (\texttt{fixed\_diff}=0.325), whereas active live agents observe zero inner displacement.
  (b)~Matched performance across four flagship families: adding passive swipe frames ($R_0{\to}R_1$) lifts \textsc{GPT-6.2} ($+22.2$\,pp, $p{=}.0039$), \textsc{Gemini-4} ($+17.0$\,pp, $p{=}.0215$), and \textsc{Opus-5} ($+25.0$\,pp, $p{=}.0703$), while leaving \textsc{Qwen4-Max} slightly lower ($-1.5$\,pp, $p{=}1.0$). Under the active live-agent configuration ($Q_5$, up to 10 actions with closed-loop feedback), \textsc{Qwen4-Max} reaches 80.0\% ($S_3\text{-noClip}{\to}Q_5$: $p{=}.0391$; $R_1{\to}Q_5$: $p{=}.2188$) and \textsc{Opus-5} reaches 68.3\% ($R_0{\to}Q_5$: $p{=}.0034$). All three live agents observe 0/10 FP (two-sided 95\% Clopper--Pearson FPR upper endpoint 30.8\%; one-sided 25.9\%), and 25/26 (96.2\%) residual miss events involve zero agent actions. Exact McNemar $p$-values test paired per-target correctness flips (exploratory).}
  ```
