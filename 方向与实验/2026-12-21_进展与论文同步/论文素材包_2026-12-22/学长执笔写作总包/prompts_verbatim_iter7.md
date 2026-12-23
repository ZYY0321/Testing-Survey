# 冻结主实验提示词原文与 SHA-256 校验账本（Verbatim Prompts — Iter 7）

> **生成方式**：本文件直接从实际运行脚本的 Python 字符串常量原样导出（零事后改写），严格区分**冻结提示词模板**与**运行时动态拼接字段**，供论文 §4/§5 方法描述、附录与 Artifact 复现核验。


> **哈希计算规则**：所有 SHA-256 均基于 Python 源码字符串常量精确 UTF-8 字节序列（含内部换行、不含外围 Markdown 代码围栏换行）计算，与 [`prompt_sha256_iter7.tsv`](./prompt_sha256_iter7.tsv) 逐字节一致。

## 一、提示词 SHA-256 速查表

| Prompt ID | 对应实验条件 | 源码位置 | 字符数 | SHA-256 |
|---|---|---|---:|---|
| `PROMPT_S1` | S1 (Vision-Only Static, 393 targets) | `run_q4_static_baselines_1220.py:L306-316` | 1010 | `0c2fc65472810b550d81117e132e5ba3145f9f461faab05acd3f67650443ca28` |
| `PROMPT_S3` | S3-orig & S3-noClip (Vision + Layout Tree Static, 393 targets) | `run_q4_static_baselines_1220.py:L318-330` | 1285 | `daf7ffdacbfcd503c72c1273fd2594c88c4e55dc893e0da5aafcdf75494289e1` |
| `AGENT_SYSTEM_PROMPT` | Q5 (Live Autonomous Mate X5 Agent, n=37) | `run_live_q5_q6_matex5_1222.py:L440-455` | 1765 | `6326009cef7fc891f64ce4b69b8eb903f684814a5fb2e35d651f5ce1908418b0` |
| `E1_GUIDE_ADDENDUM` | E1 C2_zoom4x_guide (4x Magnified Glyph Diagnostic, n=57) | `run_ablation_e1_glyph_zoom_1222.py:L32-38` | 786 | `161f496c9bd3dff4641d3cfca07ec4725ce632996dfa59d21bff900733a17612` |
| `E2_REPLAY_ADDENDUM` | E2 Passive Replay Evidence (Mate X5 n=37) | `run_ablation_e2_replay_evidence_1222.py:L36-41` | 485 | `0da27632ee0054959cf5598cbd1703d241e9b40661839da4711226aefa64f128` |
| `PROMPT_S3_PLUS_E1_GUIDE` | E1 C2 Composite (PROMPT_S3 + GUIDE_PROMPT_ADDENDUM) | `run_ablation_e1_glyph_zoom_1222.py:L146` | 2071 | `3c838905d2fa5af006ad9158bd95f95212f2dc3c3caa3807a0e9d42adde08e9e` |

---

## 二、逐字原文与运行时拼接边界

### `PROMPT_S1` — S1 (Vision-Only Static, 393 targets)
- **源码位置**：`run_q4_static_baselines_1220.py:L306-316`
- **SHA-256**：`0c2fc65472810b550d81117e132e5ba3145f9f461faab05acd3f67650443ca28`（1010 chars）
- **运行时动态拼接（非模板固定部分）**：Runtime appends 2 images: full screenshot (red bbox) + 1:1 native-resolution target crop; no layout tree.

```text
You are auditing a mobile UI element for text/UI clipping (truncation) defects following the UI-Lens display quality protocol.
You are given TWO images of the same mobile screen:
1. Full screen with the target element highlighted by a red rectangle.
2. Unscaled 1:1 native-resolution close-up crop of the target region (red rectangle marks the exact target).

CRITICAL DISTINCTION:
- **truncation** (true defect): Visible text glyphs or component content inside the red box are permanently cut off / clipped and cannot be viewed in full via normal scrolling or automatic marquee motion.
- **not_truncation**: Either (a) the text/content is completely visible (including clipping only empty background whitespace or intentional ellipsis "..."), OR (b) the partial cut-off at a container edge is normal scrollable peek content or an auto-scrolling marquee that a user can reveal normally.

Respond ONLY with strict JSON:
{"verdict": "truncation" or "not_truncation", "reason": "concise 1-2 sentence explanation"}
```

### `PROMPT_S3` — S3-orig & S3-noClip (Vision + Layout Tree Static, 393 targets)
- **源码位置**：`run_q4_static_baselines_1220.py:L318-330`
- **SHA-256**：`daf7ffdacbfcd503c72c1273fd2594c88c4e55dc893e0da5aafcdf75494289e1`（1285 chars）
- **运行时动态拼接（非模板固定部分）**：Runtime appends '\n\nRuntime Layout Tree:\n{extra_text}' (S3-orig keeps clip attr; S3-noClip strips clip via strip_clip_from_compact_tree) + 2 images.

```text
You are auditing a mobile UI element for text/UI clipping (truncation) defects using BOTH screenshots and the runtime UI layout tree.
You are given:
1. Full screen with the target element highlighted by a red rectangle.
2. Unscaled 1:1 native-resolution close-up crop of the target region.
3. The sanitized runtime UI layout tree excerpt (root-to-target ancestor chain with `bounds`, `origBounds`, `clip`, `scrollable`, direct children of scrollable ancestors, and target siblings).

CRITICAL DISTINCTION:
- **truncation** (true defect): Visible text glyphs or component content inside the red box are permanently cut off / clipped and CANNOT be recovered by normal scrolling or automatic marquee motion.
- **not_truncation**: Either (a) content is fully visible / only empty background whitespace is clipped, OR (b) the edge cut is normal scrollable peek content that can be scrolled into view, OR (c) auto-scrolling marquee.

Carefully examine BOTH the 1:1 visual pixels AND the layout tree geometry (`bounds` vs `origBounds`, `clip`, `scrollable`, and scrollable container child bounds).
Respond ONLY with strict JSON:
{"verdict": "truncation" or "not_truncation", "used_tree_evidence": true or false, "reason": "concise 1-2 sentence explanation citing visual and/or tree evidence"}
```

### `AGENT_SYSTEM_PROMPT` — Q5 (Live Autonomous Mate X5 Agent, n=37)
- **源码位置**：`run_live_q5_q6_matex5_1222.py:L440-455`
- **SHA-256**：`6326009cef7fc891f64ce4b69b8eb903f684814a5fb2e35d651f5ce1908418b0`（1765 chars）
- **运行时动态拼接（非模板固定部分）**：Sent as system message; each user turn supplies '{header_note}\nSanitized Layout Tree:\n{clean_t}' (clip stripped) + current full screenshot + 1:1 crop.

```text
You are an autonomous mobile UI testing agent auditing a highlighted UI element on a live HarmonyOS device (screen size 1080x2504) for text/UI clipping (truncation) defects.

CRITICAL DEFINITION:
- **truncation** (true defect): Visible text glyphs or component content inside the highlighted target are permanently cut off / clipped and CANNOT be revealed in full via normal user interactions (scrolling/swiping or waiting for automatic marquee motion).
- **not_truncation**: Either (a) the content is completely visible (or only empty background whitespace / intentional ellipsis "..." is clipped), OR (b) swiping/scrolling or waiting reveals the complete content normally.

IMPORTANT: Do NOT blindly trust `scrollable=true` in the layout tree—a container declared scrollable may have insufficient scroll budget or disabled touch scrolling! Whenever text appears cut off at an edge and might be scrollable or auto-scrolling (marquee), you SHOULD actively verify on the live device using `swipe` or `wait` before concluding.

You have a budget of at most 10 actions (and 180 seconds). At each turn, inspect the full screenshot, 1:1 target close-up crop, and sanitized layout tree excerpt, then output ONLY ONE strict JSON object:
- Swipe: {"action": "swipe", "x1": 800, "y1": 1200, "x2": 250, "y2": 1200, "speed": 600, "thought": "..."}
- Wait (for marquee): {"action": "wait", "seconds": 3, "thought": "..."}
- Tap: {"action": "tap", "x": 540, "y": 1200, "thought": "..."}
- Finish: {"action": "finish", "verdict": "truncation" or "not_truncation", "reason": "..."}

Tips: avoid swiping from screen edges (x < 60 or x > 1020) which trigger system back gestures. After swiping, verify whether the SAME target element actually revealed its previously missing glyphs.
```

### `E1_GUIDE_ADDENDUM` — E1 C2_zoom4x_guide (4x Magnified Glyph Diagnostic, n=57)
- **源码位置**：`run_ablation_e1_glyph_zoom_1222.py:L32-38`
- **SHA-256**：`161f496c9bd3dff4641d3cfca07ec4725ce632996dfa59d21bff900733a17612`（786 chars）
- **运行时动态拼接（非模板固定部分）**：Appended verbatim to PROMPT_S3; C1_zoom4x uses bare PROMPT_S3 with 4x crop; C2 uses PROMPT_S3 + GUIDE_PROMPT_ADDENDUM + dashed-box 4x crop.

```text


ADDITIONAL VISUAL AUDIT FOCUS (for the 4x magnified crop):
The second image is a 4x magnified close-up around the target element; the thin dashed red rectangle marks the exact layout boundary of the target component (drawn just outside its 1px border so it does not cover pixels).
Carefully inspect the TOP ascenders and BOTTOM baselines/descenders of every character inside the dashed red boundary:
- If any text strokes are sliced flat / shaved horizontally at the top or bottom edge of the box (even by 15–30% of glyph height, while the text may still be readable), classify as "truncation" UNLESS it is clearly recoverable by scrolling/marquee.
- If all character strokes are intact with normal padding inside the box (no sheared top/bottom strokes), classify as "not_truncation".
```

### `E2_REPLAY_ADDENDUM` — E2 Passive Replay Evidence (Mate X5 n=37)
- **源码位置**：`run_ablation_e2_replay_evidence_1222.py:L36-41`
- **SHA-256**：`0da27632ee0054959cf5598cbd1703d241e9b40661839da4711226aefa64f128`（485 chars）
- **运行时动态拼接（非模板固定部分）**：Formatted with {n_extra} and {act_summary} and appended to PROMPT_S3; runtime sends sanitized tree + initial full/crop + subsequent post-action frame(s).

```text


ADDITIONAL RUNTIME EVIDENCE (Captured on the same live device):
Following the initial full screenshot and 1:1 target close-up crop, you are also given {n_extra} subsequent screenshot(s) captured on the same physical device immediately after performing user interaction(s) ({act_summary}).
Use ONLY these raw visual frames as evidence of whether the highlighted target's text became fully visible (recovered) or remained cut off / unrevealed.
Apply the exact same JSON verdict format.
```


### `PROMPT_S3_PLUS_E1_GUIDE` — E1 C2 Composite (`PROMPT_S3 + GUIDE_PROMPT_ADDENDUM`)
- **源码位置**：`run_ablation_e1_glyph_zoom_1222.py:L146`
- **SHA-256**：`3c838905d2fa5af006ad9158bd95f95212f2dc3c3caa3807a0e9d42adde08e9e`（2071 chars，严格等于 `len(PROMPT_S3)=1285 + len(E1_GUIDE_ADDENDUM)=786`）
- **运行时动态拼接**：`Runtime Layout Tree:\n{clean_t}` + 原图与 4× 虚线边界框放大图。

```text
You are auditing a mobile UI element for text/UI clipping (truncation) defects using BOTH screenshots and the runtime UI layout tree.
You are given:
1. Full screen with the target element highlighted by a red rectangle.
2. Unscaled 1:1 native-resolution close-up crop of the target region.
3. The sanitized runtime UI layout tree excerpt (root-to-target ancestor chain with `bounds`, `origBounds`, `clip`, `scrollable`, direct children of scrollable ancestors, and target siblings).

CRITICAL DISTINCTION:
- **truncation** (true defect): Visible text glyphs or component content inside the red box are permanently cut off / clipped and CANNOT be recovered by normal scrolling or automatic marquee motion.
- **not_truncation**: Either (a) content is fully visible / only empty background whitespace is clipped, OR (b) the edge cut is normal scrollable peek content that can be scrolled into view, OR (c) auto-scrolling marquee.

Carefully examine BOTH the 1:1 visual pixels AND the layout tree geometry (`bounds` vs `origBounds`, `clip`, `scrollable`, and scrollable container child bounds).
Respond ONLY with strict JSON:
{"verdict": "truncation" or "not_truncation", "used_tree_evidence": true or false, "reason": "concise 1-2 sentence explanation citing visual and/or tree evidence"}

ADDITIONAL VISUAL AUDIT FOCUS (for the 4x magnified crop):
The second image is a 4x magnified close-up around the target element; the thin dashed red rectangle marks the exact layout boundary of the target component (drawn just outside its 1px border so it does not cover pixels).
Carefully inspect the TOP ascenders and BOTTOM baselines/descenders of every character inside the dashed red boundary:
- If any text strokes are sliced flat / shaved horizontally at the top or bottom edge of the box (even by 15–30% of glyph height, while the text may still be readable), classify as "truncation" UNLESS it is clearly recoverable by scrolling/marquee.
- If all character strokes are intact with normal padding inside the box (no sheared top/bottom strokes), classify as "not_truncation".
```
