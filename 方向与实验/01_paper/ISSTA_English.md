# When Do Screenshots and UI Hierarchies Suffice to Detect Text and Icon Clipping in Mobile Apps?

## Abstract

Automated detection of text and icon clipping in mobile UIs is widely evaluated on static screenshots or layout snapshots, where partially cut content is treated as defective without checking whether user interaction or runtime display behavior reveals the rest.

Grounded in an empirical study of real-world display fixes and content visibility across screen sizes, we build an executable clipping benchmark spanning 493 targets across 140 open-source mobile apps alongside 30 targets from unmodified apps. Rather than labeling single frames by visual appearance, the benchmark defines ground truth through live execution, enabling systematic comparison of layout checkers, five multimodal models, fixed gesture scripts, and autonomous GUI agents on the same runnable apps.

Our evaluation exposes failure modes that static benchmarks conceal. Supplying richer UI hierarchies is not monotonically beneficial: while unclipped layout bounds resolve many overflows, working and defective builds can expose identical screenshots and serialized hierarchies, reaching an intrinsic static observability limit, and scrollability metadata can mislead multimodal models into missing true defects. Greater agent autonomy likewise does not ensure a stronger test oracle: a single fixed gesture script matches the recall of autonomous GUI agents at a fraction of the model latency, whereas autonomous agents often stop without acting on physical devices and can mask scrolling defects by altering unrelated layout elements to reveal the target. In unmodified apps, geometric overflow alarms also misfire when only background padding crosses a boundary. By making static observability limits, metadata pitfalls, and interactive oracle failures measurable on runnable apps, our benchmark enables reproducible evaluation of both static and interactive clipping detectors.

## 1 Introduction

Automated GUI testing techniques use screenshots to detect and localize display issues in mobile applications [1, 2]. For text and icon clipping, a difficulty arises when part of a component lies outside the viewport. In their evaluation of multimodal models, Xiang et al. [3] found that models reported clipping even on ordinary carousels where a swipe would reveal the rest of the content.

![Figure 1](figs/toolbar.pdf)

**Figure 1.** Two builds of *vela* with identical initial screenshots. After a swipe, the label is fully visible in (b) but the last letter is still clipped at the scroll limit in (c).

A natural response is to consult the UI hierarchy. For example, dVermin [4] uses view classes to identify scrollable views and excludes them from its cropping check. Consider what a regression test should do when a developer introduces scrolling to fix a defect. In *Symbolu*, a button displaying a symbol name extended 748 pixels beyond the right edge of the screen. The developer placed the row of controls in a horizontal scroll view. The button may still be partially visible in the initial screenshot. If the test now dismisses the report solely because the row is scrollable, the fix will pass even if the user cannot reach the end of the name.

Fig. 1 illustrates the problem with two builds of the editor *vela*. We varied the width of the row containing the toolbar buttons. Both builds display exactly the same initial screen and both toolbars move when swiped. In one build the user can read *Network: off*. In the other, the toolbar reaches its limit with the last letter still clipped. Even a test that scrolls the toolbar and checks for movement would accept both builds.

Other techniques exercise the interface to find content missing after a configuration change. AccessiText [5] scrolls to locate Android views displaced by an increase in font size. ReFLAIR [6] scrolls and expands widgets to check for loss of information or functionality after a Web page reflows. In Fig. 1, the button is already present in both builds. A test has to determine whether the last letter can come into view. A benchmark that supplies only the initial screenshot gives the test exactly the same image for two cases that require opposite verdicts.

When can a test decide this from the layout, and when must it exercise the application? A screenshot and the corresponding hierarchy can be reused to check many targets. Swiping or waiting for each target takes time and can change the state needed to test the next. We study this trade-off for text and icon clipping in mobile applications.

We first examined how developers changed the layout and scrolling behavior of mobile applications in 47 records from 35 open-source repositories. We also studied changes in text visibility across two screen sizes in 37 applications. Based on these observations, we developed 29 mutation operators for constructing executable tests. In particular, we can hold the initial appearance of a component fixed while changing the outcome of a swipe. By comparing the inputs available to a detector on such pairs, we can establish whether it had enough information to distinguish the two versions even when it failed to do so.

We compared two layout checks, five multimodal LLMs, scripted replay, and autonomous agents across 493 targets in 140 apps, supplemented by 30 targets from unmodified original apps and 37 text targets re-executed on a physical phone. Adding UI hierarchies substantially reduces false alarms on scrollable controls and lets static checks separate 14 of 19 swipe pairs whose logical parent widths differ, raising the top static model to 94.96% F1. Static checks still break down on paint-level clipping, disabled touch scrolling, and auto-scrolling text—including five pairs whose images and serialized hierarchies are byte-for-byte identical.

Exercising the application reduces the strongest static model's errors from 31 to 6, with 22 of the 25 net corrections coming from disabled scrolling and auto-scrolling text. On a 65-target scrollable and moving-text subset, single-shot scripted replay matches or approaches agent recall at roughly one-tenth the model time, while an autonomous agent removes additional false alarms yet misses two scrolling defects in *HomeNapod* by collapsing an unrelated panel to expose the clipped icons. We also test whether static verdicts track developer fixes in unmodified apps and evaluate when layout alarms can skip agent runs without changing benchmark verdicts.

This paper makes the following contributions.

- An empirical study of clipping in mobile apps that examines when a component extends beyond the screen without losing content and when text is cut off within its own bounds.
- An executable benchmark for testing text and icon clipping, including paired versions in which the same initial image leads to different outcomes after a swipe or a wait.
- A comparison of layout checks, multimodal models and interactive tests that identifies defects missed by static checks and measures the benefits and cost of interacting with the app.

## 2 What Constitutes a Clipping Defect?

In Fig. 1, only part of the N in *Network: off* is initially visible. Both builds report `scrollable=true`. In the build with the shorter row, the toolbar travels 204 pixels before reaching its limit, leaving 63 pixels of the button outside the viewport. What matters for the verdict is whether this region contains any of the label. A button can lose part of its background without losing a letter, and even a label wider than the screen can be read a few words at a time.

GUI testing frameworks typically expose a tree of components and their attributes. In the hierarchy we use, the *logical bounds* of a component describe the space allocated during layout. Its *visible bounds* take clipping by ancestors into account. The two builds of *vela* differ in the logical width of the enclosing row. From this width and the position of the button a test can estimate how far the button will travel without performing a swipe. We refer to techniques using only the initial screenshot, the corresponding UI hierarchy or both as *static* techniques.

![Figure 2](figs/i2-43.png)
![Figure 2](figs/i2-41.png)

**Figure 2.** The same navigation label in *accounting* with the same layout bounds. The dashed line marks the clipping edge.

While this estimate is useful for detecting an insufficient scroll range, the correspondence between the bounds of a component and its rendered content depends on how the component is drawn. Figure 2 shows two renderings of a navigation label in *accounting*, for which we set the height of the text component to 9.96 logical units and the line height to 14. When clipping is disabled, the lower strokes extend beyond the allocated space. Enabling clipping prevents the renderer from drawing these strokes, although the two rectangles reported for the label remain unchanged.

## 3 An Empirical Study of Clipping in Mobile Applications

### 3.1 Identifying Changes to Content Visibility

We collected reports and changes concerning display issues in open-source mobile applications from GitHub and Gitee between 2024 and 2026. Search terms included *clip*, *truncate*, *overflow*, *ellipsis* and their Chinese equivalents. After removing duplicate references, we obtained 47 records from 35 GitHub repositories. Of these, 35 link to commits, eight to pull requests and four to issues. For each record we examined the description of the change together with the available screenshots, UI hierarchies and interaction traces.

For each record we asked how the change affected access to the content and what evidence of the change a regression test could observe. We identified changes that added or removed scrolling, moved controls into or out of a scroll view, or altered the scroll range. Where both revisions were available, we compared the rendering and bounds of the same target before and after the change.

### 3.2 How Developers Restore Access to Content

**Table 1.** Changes affecting access to content by scrolling in the 47 records.

| Change | Applications | Effect of the change |
|---|---|---|
| Enable scrolling | Symbolu, OpenBitFun, | Scroll a row, a text field, |
|  | learnX, Ordo | a settings page or a panel |
| Modify a scroll view | Dictionareow, NextE | Change its children or their extent |
| Restrict scrolling | WUST, xbot | Fix actions in place or fit keys in a row |

*Changes to scrolling.* Table 1 summarizes the eight changes we identified. In four applications the developer enabled scrolling. In *Symbolu*, for example, the button containing the name extended to pixel 1,972 on a screen 1,224 pixels wide. Placing the row inside a horizontal scroll view allows the row to exceed the width of the screen by design. In *OpenBitFun* the change concerned a single text field. The developer enabled scrolling within a four-line input area in which the end of a long draft was missing.

Two other applications already used scroll views. In *NextE* the download button extended beyond the width reported by its parent to the scroll view. Swiping left did not move the button. The developer changed the fixed width of the content to a minimum width, allowing it to grow with the button. The missing 15 pixels at the right edge of the button belonged entirely to its background. A test for clipped text should have passed even on the earlier revision.

In the last two applications the content was already accessible. In *xbot*, four shortcut keys lay beyond the ends of two rows. Swiping each row once exposed all four. The developer removed horizontal scrolling and divided the available width among the keys. A comparison of initial screenshots would favor the new version even though users could reach the same keys in both. Together, *Symbolu* and *xbot* illustrate why a change in what fits on the initial screen is a poor proxy for a change in what users can access.

*Changes to the space allocated to text.* Consider two fixes that made the entire label visible on opening the page. In *NeriPlayer*, the right edge of the label YouTube Music lay 66 pixels beyond the screen. The developer allowed the row to wrap and the label moved to the next line. The logical and visible bounds differed before the change and coincided afterwards.

In *Zhihu++*, the hierarchy contained the complete color value `#0066FF`, but the screen showed only `#0066`. Reducing the padding and redistributing space between fields widened the input from 207 to 245 pixels and restored both Fs. Its logical and visible bounds coincided in each revision. A test comparing the two rectangles should therefore recognize the fix in *NeriPlayer* but miss the one in *Zhihu++*. We test this prediction on the original application versions in Section 6.3.

### 3.3 Text Visibility across Screen Sizes

![Figure 3](figs/observed.pdf)

**Figure 3.** Screen regions from two unmodified applications. The numbers give the visible width of the status label (a) and the visible height of the TLS label (b). The right column shows the labels after swiping horizontally in (a) and vertically in (b).

A wider screen can leave a label less space if the app adds a second pane. We examined how often the same label crossed a boundary when an unmodified application switched layouts. Unfolding our device increased its width from 1,080 to 2,224 pixels while the height changed from 2,504 to 2,496 pixels.

We collected both hierarchies for one page in each of 37 apps. We matched nonempty, unique `Text` nodes with positive area in both rectangles within the application subtree. Of 376 folded and 392 unfolded labels, 368 matched by text and 366 also shared the sequence of ancestor types, covering all 37 apps. We counted overflow when corresponding edges of the logical and visible bounds differed by more than four pixels.

Counting overflows alone would suggest that unfolding the device made no difference. Five labels crossed a boundary in each configuration (Table 2), but only three did so in both. Two overflows disappeared in *DigitalYellowRiver* and two appeared in other apps. The counts were unchanged at tolerances of zero and eight pixels. We examined the two newly affected labels to see what a user could read.

In *HarmonyGames* (Fig. 3(a)), opening a second pane on the wider screen narrowed the game list from 956 to 626 pixels. The status label retained its horizontal position and now extended past the right edge of the list. In *HibikiPlayer*, the welcome message shifted down until only a small part remained visible. Neither label moved in the recorded horizontal and vertical swipes.

We examined 46 additional page pairs from 28 of the applications. Of 533 pairs matched by text, 520 also matched by ancestor types. None of the labels excluded by this criterion in either collection overflowed. Three labels overflowed only after unfolding, including the same welcome message in *HibikiPlayer*. The other two illustrate the difficulty of interpreting Table 2. Scrolling the dialog in *OhRedisTool* revealed the entire TLS option (Fig. 3(b)). For *Timeline* in *NetNewsWire*, the available traces did not establish whether scrolling would reveal the text.

**Table 2.** Paired comparison of text bounds. The last four columns partition the matched labels by the screen configurations in which their bounds differ by more than four pixels.

| Collection | Pages (pairs) | Labels | Neither | Folded only | Unfolded only | Both |
|---|---|---|---|---|---|---|
| Initial | 37 | 366 | 359 | 2 | 2 | 3 |
| Further exploration | 46 | 520 | 511 | 1 | 3 | 5 |

### 3.4 Clipping and Text Padding

The preceding analysis uses four pixels as a tolerance for small differences in coordinates. The extent to which the component exceeds its visible bounds could be due entirely to padding. To examine this relationship we selected two buttons (Cancel and Bind) from a dialog in *Distiller*. Both labels were 55 pixels high, and the uniform background allowed us to identify foreground pixels in the original rendering. We varied the height available to the text in two ways, by clipping the enclosing view and by reducing the height of the text component itself. At each height we evaluated 56 configurations (two buttons, seven rounding offsets and four bounding box margins). We recorded an inconclusive result if the perturbation straddled the tolerance boundary.

When we clipped the enclosing view to a height of 50 pixels, the check reported an overflow in all 56 configurations, even though the five pixels removed from the bottom of each label contained only padding. Increasing the height by a single pixel eliminated all 56 reports.

The opposite occurred when we reduced the height of the text component itself to 42 pixels. Although the labels lost 146 of their 172 foreground stroke pixels, the logical and visible bounds shrank together, so that the check either reported no overflow (16 configurations) or was inconclusive (40 configurations).

These two errors have different implications for test design. Inspecting the rendering of each reported overflow could discard the alarms on padding. It would never bring the label with missing strokes to the tester's attention. We therefore included both kinds of cases in the benchmark and used the foreground of the original text to choose where to clip it. For scroll views, we also included controls in which the last character comes fully into view but some padding remains outside.

## 4 An Executable Benchmark for Clipping Detection

Static screenshot benchmarks cannot separate visual ambiguity from missing runtime information: when a real fix such as *Zhihu++* edits both padding and width, comparing two revisions still leaves confounded cues. We therefore design an executable benchmark around three goals: defining ground truth by live execution rather than single-frame appearance, constructing paired builds with identical initial screens and opposite swipe or wait outcomes to isolate static observability limits, and combining controlled source mutations with unmodified controls.

Each test case identifies a runnable build, the steps to reach a GUI state, a target in that state and its execution-verified verdict. We count targets because a single screen may contain several labels and icons with different verdicts.

### 4.1 Mutation Operators

Following prior work on mutation testing of mobile applications [7] and accessibility testing tools [8], we first identified the types of changes required to introduce instances of each defect. Our analysis of fixes involving adjustments to the size of a container suggested two ways in which the available space could be restricted. The first consists of modifying the constraints imposed by an enclosing component, e.g., by reducing the width of a row while maintaining the widths of its children. A similar effect can be achieved by modifying the position or scale of a child relative to its parent. The second consists of restricting the size of the target itself and enabling clipping during painting, as illustrated in Fig. 2.

Following the change to row width in *NextE*, we adjusted the content extent so that scrolling stopped just before or just after the last character came into view. We varied the range in both existing and newly added scroll views. A separate operator disabled touch scrolling without changing the layout (Fig. 4). Controls included content revealed after a bounce, inertial scrolling or snapping, and labels that moved without a gesture.

```ts
Scroll() {
  Row({ space: 20 }) { ForEach(this.categories, (c) => Text(c)) }
}.scrollable(ScrollDirection.Horizontal).width(209.54)
 .enableScrollInteraction(false)
```

**Figure 4.** Disabling touch scrolling in the category list of *dailynews*. The exported tree still identifies the container as scrollable.

When an application switches between one and two panes, a width computed before the change may no longer be appropriate. We model this behavior by retaining a previously computed dimension, margin, or grid configuration when the application handles a change in device posture. In the corresponding recoverable cases, a change to the viewport height or scroll offset initially hides content that the user can still reach.

We obtain candidate components by matching the UI declarations in the source code with the nodes recorded during an execution of the original application. We exclude components located outside the screen and those for which the corresponding declaration cannot be determined statically. To determine how much space to remove from a text component, we first estimate the foreground bounds using the screenshot of the original application. For instance, when reducing the height of a label, we account for the padding below the last line of text before removing 15–30% of the foreground height of that line. In cases where the foreground cannot be isolated, we use 25–45% of the corresponding dimension of the component. We use a separate control for components with at least four pixels of trailing padding, for which we remove 25–50% of the padding to preserve all foreground pixels.

Once the parameters have been determined, we apply the mutation to the syntax tree of the target declaration or its enclosing container. We then compile and install the resulting application and execute the steps required to reach the target state. As part of this process, we verify that the surrounding controls remain functional and that the application exhibits the intended behavior by inspecting the frames obtained using the procedure described below.

### 4.2 Reference Verdicts

A test of a long label should pass if the user can read it a few characters at a time. We therefore check each character separately. A target is positive if at least one character or icon never appears in full during the prescribed test. An intentional ellipsis with intact characters and a loss confined to padding are negative cases. The authors inspected the initial rendering of each target and, when necessary, the frames obtained as follows.

If a partially visible target has a scrollable ancestor, we swipe the nearest such ancestor up to three times along the known axis toward the missing content. We start near its center, avoiding the outer 60 pixels on either side of the screen, and capture the screen 2–3 seconds after each swipe. In a separate execution, we wait three seconds without touching the screen. The reference verdict records whether these operations reveal the content. We retain this verdict when evaluating an agent that can also tap other controls, since a tap may change the surrounding layout without exercising the scroll view.

### 4.3 Benchmark Composition

Our benchmark comprises 452 GUI states collected from 141 open-source applications, of which 436 states contain at least one annotated target, yielding a total of 495 targets. We omitted the 16 states without targets. In one further state, containing two icons, the application repeatedly failed to reach the required screen during navigation. To ensure that all techniques are evaluated on the same set of targets, we excluded both icons from our evaluation. Table 3 summarizes the distribution of the resulting 493 targets across 435 states in 140 applications. While all 313 positive instances were generated using mutation operators, our negative instances include 56 targets obtained directly from unmodified applications, in addition to 124 generated controls.

**Table 3.** Targets used in the paired evaluation, by source of clipping or recovery.

| Verdict | Source | Text | Icons | Total |
|---|---|---|---|---|
| Clipped | Overflow in a fixed layout | 105 | 29 | 134 |
|  | Insufficient scroll range | 54 | 0 | 54 |
|  | Clipping during painting | 59 | 17 | 76 |
|  | Touch scrolling disabled | 12 | 4 | 16 |
|  | Stale layout after posture change | 33 | 0 | 33 |
| Intact or recoverable | Unmodified scroll views | 48 | 8 | 56 |
|  | Padding only | 10 | 0 | 10 |
|  | Scrolling or marquee | 90 | 12 | 102 |
|  | Recovery after posture change | 12 | 0 | 12 |
| Total |  | 423 | 70 | 493 |

Table 3 includes 40 instances forming 20 pairs. Within a pair the initial screenshots are byte-for-byte identical, the target coordinates agree and the reference verdicts differ. In 19 pairs only one version reveals the missing content after a swipe. In the remaining pair we wait for a label to scroll automatically. The working version in each pair serves as a check on false alarms.

*Validation of the mutation operators.* We assessed the extent to which the 29 operators reproduce the behavior of the applications from which we obtained our examples of clipping and recovery. For each operator, we applied the mutation to a reference component, manually selecting the parameters of the operator for that component. The reference components included the verification code in *NJMUHelper*, the controls in the binding dialog of *Distiller*, and the toolbar of *LocalChat*. We compared the screenshot, the normalized UI subtree and the interaction trace obtained from the mutated application with those of the reference case. We excluded the auxiliary transformation that removes padding from this analysis.

We found agreement on all three criteria for six operators. Another 17 reproduced the mechanism and its visual effect with some differences in implementation, e.g., in the nesting of a scroll view. Among the six operators for which we observed only partial or weak agreement, three involved the use of dimensions or margins computed for a previous screen configuration. Table 4 reports a sensitivity analysis of the first two groups of operators taken together. Starting with the 23 operators that reproduced the mechanism and its visual effect, we successively imposed additional requirements on the location of the scroll view, the event triggering the issue and the availability of a corresponding developer fix. Nineteen of the 23 operators satisfied all the applicable requirements.

**Table 4.** Reproduction of the reference cases by the 29 operators. Each row retains all preceding requirements.

| r} Requirement | Matches |
|---|---|
| The mechanism and the visual effect agree. | 23 |
| The scroll view occurs at the same nesting depth. | 22 |
| Cases based on the same *Distiller* dialog have the same trigger. | 20 |
| For fixed-height clipping, a developer fix is available for the same target. | 19 |

## 5 Experimental Design

We first ask what a test can infer from the initial state and what it learns by acting. We then check whether changes in static verdicts track actual fixes, before considering when a test can rely on the initial state alone to save an agent run.

- **RQ1.** How accurately can static techniques detect clipping, and which cases are indistinguishable given their inputs?
- **RQ2.** Which errors does interaction correct, and how do verdicts differ between scripted replay and agent-driven testing?
- **RQ3.** How well do static techniques detect clipping in unmodified applications and distinguish faulty versions from developer fixes?
- **RQ4.** How much interaction can a test avoid using the initial layout? Which verdicts change as it skips more runs?

### 5.1 Static Techniques

Both rules compare logical and visible bounds (`origBounds` and `bounds`). Starting at the target, we find the nearest ancestor whose visible bounds the target's logical bounds exceed by more than two pixels on any side. The first rule reports this overflow unless the ancestor is a scroll view or the affected edge is within six pixels of the corresponding edge of an enclosing scroll view. In these two cases the second rule checks for overflow beyond the logical bounds of the scroll view's immediate child, e.g., the row in Fig. 1. If no ancestor clips the target, both rules compare the target's own bounds. All overflow checks use the same two-pixel tolerance.

Both model settings use a screenshot highlighting the target (JPEG, quality 90, at most 1,024 pixels on the longer side) and a full-resolution crop (PNG, 120 pixels of context). In one setting we also supply the root-to-target path, the target's siblings and the children of its scrollable ancestors. We omit runtime identifiers, application and page names and the clipping attribute, which could reveal the mutation.

### 5.2 Interaction with the Application

An agent can both choose an action and interpret its effect on the target. Starting with the same images and hierarchy as the static model, it may swipe, wait (0.3–15 seconds on the emulator), tap or issue a verdict. We record each action and resulting state, allowing at most ten actions and 180 seconds. To examine what a detector can infer without choosing the actions, we also give it the results of scripted executions.

We selected all 40 paired instances, the remaining targets with disabled scrolling, moving text or insufficient range in existing views, and 25 more stratified by operator. Of these 100 targets, 65 had recorded executions (30 defects and 35 controls), including all 19 swipe pairs. We examined the final frame of the first recorded swipe or wait sequence in two ways.

*Node tracking.* Among nodes matching the original type and text, we select the one closest to the original center. We report clipping if its logical bounds extend more than two pixels beyond its visible bounds. This check requires no model.

*Single model call.* The model receives the screenshots, target crops and UI hierarchies from the initial and final states and must issue a verdict without requesting further actions.

### 5.3 Applications and Execution Environment

For RQ3 we returned to the applications in Section 3. We selected 30 targets from 21 repositories, retaining their original implementations. Of 19 defects, 11 had unequal bounds and eight had coincident bounds. The 11 controls included four developer fixes, three targets revealed by scrolling and four with clipped backgrounds but intact content. We ran the static tests on each revision separately. To recognize a fix, a test had to report the defect on the earlier revision and accept the repaired one.

We built the applications from ArkTS source using hvigor and ran the paired evaluation on a HarmonyOS API 23 emulator. On a physical Mate X5 (1080×2504), we attempted to exercise 44 text targets from 25 applications. (Five builds failed and two targets could not be reached.) We compared the techniques on the remaining 37 targets (27 defects and ten controls) from 21 applications.

The five models are listed in Table 5. We used GPT-6.3-Astra through Codex for static testing with the hierarchy and for agent runs, with medium reasoning effort and a 2,000-token output limit. Image-only tests used REST. The output limit over REST was 2,000 tokens for GPT and 8,000 for other static models. (In separate static runs with the tree, GPT-6.3-Astra over REST obtained an F1 of 93.05%, compared with 94.96% through Codex. We report the better of the two Opus versions tested (85.62% for 5.5 and 64.99% for 5.6).) For scripted replay on the emulator, all models used REST, with output limits of 2,000 tokens for GPT and 6,000 for Opus and Qwen. 

To examine whether the results of autonomous testing extended to other models, we also ran Opus-5.5 and Qwen4-Max on the emulator, starting with the screenshot pairs. On the phone, GPT-6.2, Qwen4-Max and Opus-5 each ran on the same 37 targets with waits limited to 1–5 seconds. The additional emulator runs allowed 4,096 output tokens per turn, compared with 900 for GPT and 2,000 for the other models on the phone.

### 5.4 Metrics

We compute precision, recall and F1 with clipped targets as positives. We count invalid responses as errors on the corresponding class, including one parsing failure in each static setting for Gemini-4 and one invalid swipe on a control for GPT-6.3-Astra. A pair is correct only if both verdicts are correct. We computed paired differences in F1 by resampling applications with replacement 10,000 times.

For RQ4 we combined the recorded verdicts, action sequences, model times and token counts offline, selecting a test for each target from its initial hierarchy alone. We count one agent run even if the agent decides immediately. Each swipe, tap or wait it requests counts as one action.

## 6 Results

### 6.1 RQ1. What Can Be Detected from the Initial GUI State?

**Table 5.** Detection results on the same 493 targets. Precision (P), recall (R), and F1 are percentages. The last column counts pairs for which both verdicts were correct.

| Input | Technique | P | R | F1 | Pairs |
|---|---|---|---|---|---|
| Layout | Ancestor bounds | 100.00 | 42.17 | 59.33 | 1 |
|  | With scroll range | 100.00 | 64.22 | 78.21 | 15 |
| Images | GPT-6.3-Astra | 80.65 | 87.86 | 84.10 | 0 |
|  | Claude Opus-5.5 | 74.77 | 77.64 | 76.18 | 0 |
|  | Gemini-4 | 72.58 | 71.88 | 72.23 | 0 |
|  | Qwen4-Max | 66.79 | 56.55 | 61.25 | 0 |
|  | Qwen4-35B-A3B | 60.32 | 48.56 | 53.81 | 1 |
| Images and tree | GPT-6.3-Astra | 96.69 | 93.29 | 94.96 | 14 |
|  | Claude Opus-5.5 | 93.56 | 78.91 | 85.62 | 9 |
|  | Gemini-4 | 94.74 | 74.76 | 83.57 | 5 |
|  | Qwen4-Max | 94.24 | 57.51 | 71.43 | 1 |
|  | Qwen4-35B-A3B | 87.71 | 50.16 | 63.82 | 4 |
| Interaction | GPT-6.3-Astra | 99.04 | 99.04 | 99.04 | 18 |

Static evaluation reveals a sharp divide (Table 5): exported logical bounds resolve many scroll-range overflows, yet paint-level clipping and unexported runtime behaviors remain systematically hidden, and scrollability metadata can actively mislead multimodal models. The ancestor check reported 132 of 313 defects without false alarms, but passed every faulty scroll view in the 19 swipe pairs. In Fig. 1, for example, the check stops at the edge of the viewport even though the two toolbars allow different amounts of movement.

Accounting for the scroll range increased recall from 42.17% to 64.22% without introducing false alarms. Of the 69 additional detections, 54 involved insufficient range, including all 18 cases in existing scroll views and all 36 in newly added views.

For defects introduced during painting, both checks detected only three of 76. They missed all 39 cases in which we reduced the height of the text component itself. As in the button experiment in Section 3.4, the reference rectangle shrank along with the visible one. A test could account for every pixel of the new rectangle and still miss the loss of a stroke.

*Which differences are visible in the hierarchy?* In 14 of the 19 swipe pairs, only the logical bounds of the immediate parent differed. The range check correctly classified both versions of all 14 pairs. It also distinguished the two versions of the automatically scrolling label in *todolist*, whose hierarchies differed in structure. This accounts for the 15 pairs in Table 5.

In the other five swipe pairs, drawn from three apps, we compared the prompt, both images and the serialized hierarchy byte for byte. All were identical within each pair. A deterministic detector given these inputs must return the same verdict twice, although only one version responds to swipes.

Removing the logical bounds also made the first 14 swipe pairs indistinguishable. For these pairs, retaining a field already exported by the framework suffices. For the other five, the missing observation is the response to the gesture.

*False alarms on scrollable content.* With images alone, GPT-6.3-Astra flagged both versions in 16 of the 20 pairs and passed both in the other four. Across all 493 targets, its 66 false alarms concerned content that a swipe or a wait would reveal. With the hierarchy, precision rose from 80.65% to 96.69%. All ten false alarms concerned automatically scrolling text. The other four models also flagged these ten labels.

On the five pairs with identical hierarchies, all five models passed both versions when given the images and the hierarchy. The working views no longer raised any alarms, but the tests also passed every view that ignored swipes. Both versions advertised scrolling (Fig. 4).

![Figure 5](figs/bygroup.pdf)

**Figure 5.** Verdicts on 74 targets over REST. The first three groups count alarms on faulty targets. The last counts working controls that passed.

*Does the scrolling attribute affect verdicts?* We varied the reported scrolling attribute while keeping the app, screenshots and other fields fixed. We included all 16 unresponsive views, all 18 cases of insufficient range in existing views, and the first 20 each of 36 added views with insufficient range and 69 working scroll views in benchmark order. We used REST throughout this 74-target comparison (Fig. 5).

In Fig. 5, GPT-6.3-Astra flagged one of the 18 existing views with insufficient scroll range from images alone and 13 with the hierarchy. On the 20 added views, GPT-6.3-Astra and Opus-5.5 flagged every target in both settings. Qwen4-Max flagged 18 with images alone and five with the hierarchy.

We removed `scrollable` from the path to the target or replaced true values along this path with `unknown` or `false` (Table 6). Replacing true with unknown restored many of the detections for Qwen4-Max on added views (from 5/20 to 19/20). Removing the attribute left the F1 of GPT-6.3-Astra unchanged. On inspecting the existing scroll views, however, we found that the model now detected two defects it had missed and missed two it had detected.

**Table 6.** F1 (%) on 74 targets as the information about scrolling varies.

| Information supplied | GPT-6.3-Astra | Opus-5.5 | Qwen4-Max |
|---|---|---|---|
| Images only | 69.66 | 72.53 | 58.54 |
| Tree with original attribute | 75.86 | 65.06 | 16.95 |
| Attribute removed | 75.86 | 41.67 | 28.57 |
| Value set to unknown | 71.43 | 58.23 | 52.63 |
| Value set to false | 76.60 | 77.08 | 65.12 |

With the property set to false, GPT-6.3-Astra flagged four more unresponsive views and four more working ones. Opus-5.5 and Qwen4-Max each flagged six more unresponsive views and raised three and four new false alarms, respectively. Changing the reported property shifted the errors from one group to the other without changing how any view responded to a swipe.

*Answer to RQ1.* Exported logical bounds let static checks rule out insufficient scroll ranges (14 of 19 swipe pairs), but bounds checks miss almost all paint-level clipping (3 of 76, and 0 of 39 fixed-height labels). Worse, five swipe pairs with opposite outcomes share identical images and serialized hierarchies, hitting an intrinsic static observability limit, while scrollability metadata can mislead multimodal models into missing real defects (Table 6).

### 6.2 RQ2. When Does Interaction Improve Detection?

To test whether closing this static gap requires autonomous planning or merely executing a fixed gesture—and what failure modes autonomy itself introduces—we compare autonomous agents with fixed-script replay across the emulator and the physical phone. Letting GPT-6.3-Astra operate the application on all 493 targets corrected 27 of its 31 static errors and introduced two, increasing F1 from 94.96% to 99.04% (95% CI for the gain, 2.40 to 6.08 percentage points).

**Table 7.** Changes in detection errors when GPT-6.3-Astra operates the application.

| Targets | Count | Static errors | Corrected | Introduced | Agent errors |
|---|---|---|---|---|---|
| Touch scrolling disabled | 16 | 16 | 14 | 0 | 2 |
| Automatically scrolling text | 10 | 10 | 8 | 0 | 2 |
| Other targets | 467 | 5 | 5 | 2 | 2 |
| All targets | 493 | 31 | 27 | 2 | 6 |

The two behaviors had opposite effects on the static test (Table 7). It accepted all 16 views that ignored swipes and flagged all ten labels that scrolled automatically. The agent detected 14 of the former and dismissed eight alarms on the latter. These targets made up 5.3% of the benchmark but accounted for 22 of the 25 errors eliminated on balance (88%). On the other 467 targets, the agent corrected five errors and made two new ones.

The agent swiped at least twice on each unresponsive view. It waited on eight of the ten moving labels, two of which it still reported as clipped. A script can issue either action. How much does the test gain from letting the model choose the next step?

*Scripted swipes.* Tracking the node distinguished all five pairs in which one version ignored swipes (Table 8). On the 14 pairs the range check had classified correctly, however, tracking distinguished only two. In the other 12, the last character came fully into view in the working version, but more than two pixels of padding remained outside. The node check flagged both versions. We inspected all 14 false alarms on the 65 targets and found the same discrepancy in the other two cases. As in Section 3.4, the edge of the component did not coincide with the end of the text.

Giving GPT-6.3-Astra the images and hierarchies before and after replay reduced the number of false alarms from 14 with node tracking to nine, with no missed defects. Qwen4-Max flagged only one of the 30 faulty targets in the initial state but 27 on replay, as many as Opus-5.5. None of these models needed to choose the gestures.

*Choice of actions.* On the same 65 targets, GPT-6.3-Astra raised seven fewer false alarms when operating the app itself, but missed two defects it had reported on replay. Its F1 rose from 86.96% to 93.33%. The two procedures each classified 17 pairs correctly. They agreed on 15 of these pairs.

**Table 8.** Results on 65 targets (30 defects, 35 controls). The last two columns count pairs with both versions classified correctly, grouped by fault.

| Method | FP | FN | F1 (%) | Short range | No response |
|---|---|---|---|---|---|
| Ancestor bounds | 0 | 30 | 0.00 | 0/14 | 0/5 |
| With scroll range | 0 | 5 | 90.91 | 14/14 | 0/5 |
| Static, GPT-6.3-Astra | 8 | 8 | 73.33 | 14/14 | 0/5 |
| Static, Opus-5.5 | 13 | 15 | 51.72 | 9/14 | 0/5 |
| Static, Qwen4-Max | 9 | 29 | 5.00 | 1/14 | 0/5 |
| Script and node tracking | 14 | 0 | 81.08 | 2/14 | 5/5 |
| Replay, GPT-6.3-Astra | 9 | 0 | 86.96 | 12/14 | 5/5 |
| Replay, Opus-5.5 | 7 | 3 | 84.38 | 12/14 | 4/5 |
| Replay, Qwen4-Max | 6 | 3 | 85.71 | 12/14 | 5/5 |
| Agent, GPT-6.3-Astra | 2 | 2 | 93.33 | 14/14 | 3/5 |

The agent cleared false alarms on the working versions of *nativeplayer* and *apnggenerator*. Both misses were in *HomeNapod*. In each faulty version the icon stayed in place after two upward swipes. The agent then tapped the RSS panel heading. Collapsing the panel moved the icon up 554 pixels and exposed its missing 23 rows of pixels. Replay ended after the swipes. The agent passed the test after the panel collapsed, although the icon had never moved in response to a swipe.

For the search icon, Opus-5.5 swiped up once in each of the two builds with identical static inputs. The icon moved into view in one build and remained clipped in the other. Opus-5.5 classified both correctly. The first swipe thus exposed the defect that the longer trace concealed. Neither Opus-5.5 (18 targets) nor Qwen4-Max (16 of the same targets) tapped. Both detected every defect and each raised one false alarm. On their respective targets, F1 rose from 70.59% to 94.12% for Opus-5.5 and from 40.00% to 93.33% for Qwen4-Max relative to static detection.

*Physical device.* On the phone, Qwen4-Max missed one more defect with replay than with static detection (Table 9). Comparing its verdicts on individual targets, we found that the agent detected five defects missed on replay. All five involved scrolling. Three views ignored touch input and two stopped short of revealing the entire label. The one defect lost in this comparison involved text clipped along its top edge.

The toolbar in Fig. 1 illustrates how an additional action helped. On replay, Qwen4-Max saw the toolbar move to the left and inferred that the user could reveal the entire label. Acting on the phone, the model swiped a second time. In the faulty build the button's visible bounds were identical after the first and second swipes, with the last letter still clipped. In the other build one swipe sufficed. Here the second action tested whether the toolbar could move any farther while leaving the surrounding layout intact.

**Table 9.** Results on the same 37 text targets on the phone. F1 is in percent. The last two columns count errors corrected and introduced by the agent relative to replay. Each agent correctly classified all ten controls.

|  | F1 (%) |  |  | Changes in errors |  |
|---|---|---|---|---|---|
| Model | Static | Replay | Agent | Corrected | Introduced |
| GPT-6.2 | 69.8 | 92.0 | 92.0 | 2 | 2 |
| Qwen4-Max | 69.8 | 68.3 | 80.0 | 5 | 1 |
| Opus-5 | 25.0 | 50.0 | 68.3 | 7 | 2 |

All three agents detected all seven scrolling defects on the phone. Fixed-height labels proved harder. Of seven such defects, GPT-6.2 detected four, Qwen4-Max one and Opus-5 none. All three read *Music* in *HibikiPlayer* and accepted the label despite the missing tops of the letters. Recognizing the word was possible even after part of each glyph had been lost. Across 111 runs, agents stopped at the initial screen 46 times. These runs accounted for 25 of 26 misses, including all 16 on fixed-height labels.

Some changes in verdict in Table 9 occurred without new visual evidence. GPT-6.2 corrected two errors and introduced two on the initial screen alone. For Opus-5, three of the seven corrections involved invalid replay responses. (Four of the 18 misses on replay were parsing failures.)

A separate check on the phone illustrates why we tracked the target during replay. In *pdftool*, scrolling the outer container brought unrelated text into the original screen region. Following the node instead of comparing pixels at fixed coordinates raised F1 from 69.8% to 93.1%, although the node check raised four false alarms.

*Answer to RQ2.* Interaction resolves 22 of the 25 net static errors on disabled scrolling and auto-scrolling text, and a single scripted observation already lets GPT-6.3-Astra separate all five identical-input pairs at 4.4 rather than 42.6 seconds of model time per target. Greater autonomy is a double-edged sword: it removes seven false alarms on the 65-target subset, yet introduces two oracle-fidelity failures by collapsing an unrelated panel in *HomeNapod*, while premature zero-action stops account for 25 of 26 agent misses on the physical phone.

### 6.3 RQ3. Can Static Tests Recognize Developer Fixes?

To test whether static behavior generalizes from mutated builds to unmodified applications and real developer fixes, we evaluated 30 original targets from Section 3, including four before-and-after repair pairs. As Section 3.2 predicted, both layout checks recognized the wrap fix in *NeriPlayer* but missed the coincident-bounds fix in *Zhihu++* (Table 10). Wrapping the row in *NeriPlayer* eliminated the 66-pixel overflow and the report. In *Zhihu++*, both checks accepted the value `#0066` before the developer restored the two missing Fs. They also accepted both versions of the bus destination in *WUST*. All eight defects with coincident bounds went undetected by both checks.

In *CampusFlow*, the developer removed a 248-pixel overflow to the right of a map, part of which still extended below the viewport. The scroll range check flagged both versions. The ancestor check flagged only the repaired version.

**Table 10.** Static detection on 30 targets from the original applications. For each fix, ✓ indicates two correct verdicts, FN a missed defect, FP a report on the repaired version and Both an error on each version.

| lrrrrrccccr@} | Targets |  |  |  |  | Developer fixes |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|---|
| Technique | TP | FP | FN | TN | F1 (%) | Wrap | Color | Bus | Map | Total |
| Ancestor bounds | 10 | 2 | 9 | 9 | 64.52 | ✓ | FN | FN | Both | 1/4 |
| With scroll range | 11 | 4 | 8 | 7 | 64.71 | ✓ | FN | FN | FP | 1/4 |
| GPT-6.3-Astra | 15 | 2 | 4 | 9 | 83.33 | ✓ | FN | ✓ | FP | 2/4 |
| Claude Opus-5.5 | 15 | 4 | 4 | 7 | 78.95 | ✓ | ✓ | ✓ | FP | 3/4 |
| Gemini-4 | 15 | 2 | 4 | 9 | 83.33 | ✓ | ✓ | ✓ | ✓ | 4/4 |
| Qwen4-Max | 15 | 2 | 4 | 9 | 83.33 | ✓ | ✓ | ✓ | FP | 3/4 |
| Qwen4-35B-A3B | 12 | 0 | 7 | 11 | 77.42 | ✓ | FN | ✓ | FN | 2/4 |

GPT-6.3-Astra, Gemini-4 and Qwen4-Max all scored 83.33% F1. Each missed four defects and raised two false alarms. Yet they classified both versions correctly for two, four and three fixes, respectively. The difference came down to two targets. GPT-6.3-Astra missed the incomplete color value and flagged the repaired map. Qwen4-Max flagged the incomplete value but also the repaired map. Gemini-4 got both right. Its errors fell outside the four pairs.

Would it suffice to look for an alarm that disappeared after a change? In *Petrelgram*, all three models flagged the same button and withdrew the report after a margin adjustment. The change restored a rounded corner. The text had been fully visible in both versions.

*Answer to RQ3.* Both layout checks detected the fix that moved a label onto a new line, but missed all eight defects where the two bounds coincided. The models recognized more fixes. A disappearing alarm alone cannot identify a repair to the text, since restoring a rounded corner produced the same result.

### 6.4 RQ4. When Can a Test Avoid Interaction?

**Table 11.** Cost and errors for GPT-6.3-Astra on 493 targets. The three middle rows combine recorded runs offline. Time is mean model time in seconds per target. Tokens are totals in millions.

| Policy | Agent runs | Actions | FP | FN | Time | Tokens |
|---|---|---|---|---|---|---|
| Agent on all targets | 493 | 642 | 3 | 3 | 35.15 | 4.13 |
| Accept layout reports | 292 | 330 | 3 | 3 | 19.26 | 2.34 |
| Use static model for those reports | 292 | 330 | 3 | 7 | 23.01 | 2.74 |
| Accept reports, skip 46 more runs | 246 | 280 | 8 | 2 | 17.46 | 2.13 |
| Static model on all targets | 0 | 0 | 10 | 21 | 9.50 | 1.06 |

Because live interaction is substantially slower than static inspection (35.15 versus 9.50 seconds of model time per target for GPT-6.3-Astra, and 64.40 seconds including setup and navigation), we examine when the initial hierarchy already justifies skipping an agent run. The two groups in RQ2 explain most of the improvement, but selecting them before testing would require knowing which views ignore swipes or move on their own. We therefore evaluate policies driven solely by the initial layout.

*When the layout already indicates clipping.* The agent agreed with all 201 reports of the scroll range check (Table 11). Of these targets, 123 had a scrollable ancestor, including all 69 additional detections in RQ1. In the faulty build in Fig. 1, for instance, the last letter remains clipped even if the toolbar moves as far as the layout allows.

On 184 of the 201 targets the agent requested 208 swipes, 103 waits and one tap. Accepting the reports would save 312 of 642 actions and 45.2% of model time. Keeping the same 292 agent runs but using the static model for the 201 reports missed four defects, three in existing scroll views with insufficient range.

*When the hierarchy lists no scrollable ancestor.* Of the remaining 292 targets, 46 had no scrollable ancestor by property or class. Substituting the static model saved another 1.80 seconds per benchmark target. It flagged all 46, catching all 39 defects, including a fixed-height label the agent missed, but rejecting all seven controls.

All seven were labels that scrolled automatically. For two labels in *nativeplayer*, the agent issued only wait actions, one for the first label and four for the second. Both passed. In all, the agent had dismissed five of the seven alarms. Skipping these runs therefore reinstated five false alarms while recovering one missed defect.

*Would the same shortcut work on developer fixes?* Accepting the 15 reports in RQ3 would preserve four false alarms. The repaired map extended below the viewport and three buttons lost only background pixels. Stopping early requires knowing what crossed the boundary.

*Answer to RQ4.* Accepting the layout reports would have saved 201 of 493 agent runs (40.8%) without changing a benchmark verdict. The same rule raised four false alarms in the original apps. Skipping tests on the basis of a missing scroll view would also have reinstated five false alarms on text that moved on its own.

## 7 Discussion

Suppose a regression test for the toolbar in Fig. 1 still sees a partial label after a swipe. One explanation is that the toolbar reached its limit. Another is that the gesture never reached the toolbar. We observed the latter in a commercial shopping application. A category name was partially visible at the right edge of the screen. Swiping from that edge triggered the system back gesture. Reopening the application and swiping inside the category bar revealed the full name. Even when the gesture reaches the application, scrolling can replace the text at the original coordinates, as in *pdftool*. To interpret a screenshot taken after a swipe, the test needs to establish which view moved and where the original target went.

The point at which the test evaluates its assertion also matters. In *HomeNapod*, the agent's execution supplies evidence for two different tests. A user looking for the search icon can reach it by collapsing the RSS panel. A developer testing the scroll view needs the result of the swipes with the panel open. Checking only the final screen loses the evidence of failure that the agent had already obtained. A regression test derived from this trace should check the icon immediately after the swipes, before allowing a change to the panel.

Our findings also point to two concrete design lessons for GUI testing infrastructure and multimodal agents. On the framework side, exporting `scrollable=true` without runtime interaction state such as `enableScrollInteraction` or effective scroll extent creates avoidable ambiguity that misleads both rules and multimodal models. On the agent side, pairing scoped gesture execution with guards against premature zero-action exits—especially when legible words still lose outer strokes—can preserve oracle fidelity without incurring unnecessary autonomous exploration.

## 8 Threats to Validity

*External validity.* The 26 targets accounting for most of the gain from interaction reflect the mix of operators in the benchmark. For example, all 54 defects involving insufficient range affect text. Our search favors explicitly reported display issues, and the 30 targets for the static tests of original applications come from the same collection. All applications use one framework. The phone study covered text in 21 applications also present in the emulator benchmark and used earlier versions of GPT and Opus. A reset interrupted the additional emulator runs after Opus-5.5 completed 18 of 100 planned targets and Qwen4-Max completed 16 of those 18, all from screenshot pairs.

The comparison across screen sizes in Table 2 covers labels that we could match in both configurations. It excludes repeated labels and those that disappeared from the hierarchy. We examined the available swipe traces for individual cases. The counts in the table thus describe changes in bounds among matched labels and cannot be used to estimate the prevalence of clipping in these applications.

*Construct validity.* Our reference verdict depends on swipe distance, waiting time and the actions permitted by the test. A task that allows the user to change panels would give a different verdict in *HomeNapod*. Scripts use the known scroll axis, agents decide when to stop, and the phone prompt encourages checking scrollable text. GPT also used different interfaces for replay and autonomous testing on the emulator. The comparison therefore measures the complete procedures.

*Internal validity.* Although we removed attributes that could identify a mutation (Section 5.1), a layout specific to an operator may still predict its verdict. The authors who designed the operators also inspected the resulting screens, so knowledge of the intended change may have influenced the reference verdicts. We have no independent measure of agreement among annotators.

*Reliability.* We repeated the paired and natural tests three times with GPT-6.3-Astra, Opus-5.5 and Qwen4-Max. Given both rectangles, GPT-6.3-Astra classified 14 of 20 pairs correctly in each run. On natural targets, Opus-5.5 averaged 82.66% F1 with a standard deviation of 3.43 percentage points.

## 9 Related Work

### 9.1 Detecting Display Issues

Walsh et al. [9] distinguished visible layout failures on responsive web pages from those with no visible effect. To verify layout reports, Althomali et al. [10] compared renderings obtained by changing the visibility of individual elements. Such verification could dismiss the reports caused by clipping the padding in Section 3.4. It would miss the loss of text when reducing the height of the label itself, since the layout check produced no report to verify.

In mobile applications, screenshot analysis [1, 2] and comparisons across display configurations [4, 5] both encounter clipping at scroll boundaries. UI-Lens [3] identifies false alarms at these boundaries in its error analysis. Su et al. [4] report a similar false alarm when a view configured to scroll at runtime escaped their class-based check. Our experiments also examine the converse case. A view identified as scrollable can stop short of its content or fail to respond at all. By changing the scrollability attribute supplied to the model without changing the application, we can measure the effect of that cue on both missed defects and false alarms.

### 9.2 Interaction and Test Generation

TIMESTUMP [11] studies the accessibility of dynamic changes in mobile applications. ReFLAIR [6] examines scrolling and expansion when testing web pages after reflow. In particular, its authors describe a carousel in which text becomes visible during a drag and disappears when the card snaps into place. Our replay procedure checks what remains visible after the gesture and separately observes text that moves on its own. The distinction between executing a test and checking its assertions, studied by Chevrot et al. [12], also arises here when a gesture succeeds but the label remains incomplete.

Xiong et al. [13] analyze the symptoms, causes and test oracles of functional bugs in Android applications. MDroid+ [7] and Ma11y [8] derive mutation operators from classifications of Android faults and Web accessibility failures, respectively. DroidFixBench [14] uses real and injected GUI defects to evaluate program repair. We use mutations to control what a clipping detector can observe. In particular, holding the initial appearance constant while varying the result of a swipe lets us identify tests for which a static detector lacks the evidence to distinguish the two versions.

## 10 Conclusion

We studied when static screenshots and exported UI hierarchies suffice to detect text and icon clipping and when live interaction is required, introducing an executable benchmark of 493 targets across 140 open-source mobile apps alongside 30 targets from unmodified apps. Across layout checks, five multimodal models, fixed gesture scripts, and autonomous GUI agents, our evaluation uncovers failure modes concealed by static datasets: richer UI hierarchies do not monotonically improve detection because working and defective builds can share identical static inputs and scrollability metadata can mislead multimodal models; meanwhile, greater agent autonomy does not guarantee a stronger test oracle, as fixed gesture scripts match agent recall at far lower latency whereas autonomous agents can mask scrolling defects by altering unrelated layout elements or stop without acting on physical devices.

For practical regression testing, our results clarify both the payoff and the limits of combining static and interactive checks. Accepting scroll-range layout alarms saves 40.8% of agent executions on our benchmark without changing verdicts, yet unmodified apps still require visual verification to separate real content loss from harmless background clipping, and interactive oracles must check their assertions immediately after the intended gesture rather than after unrelated layout changes.

## Appendix A. Screening Whole Pages for Clipping

On the 46 additional page pairs in Section 3.3, Gemini-4-Argon proposed 20 regions on 14 of 92 screens without being given target coordinates. We checked only these 14 screens, comparing configurations and trying to scroll on the device. Scrolling revealed the TLS option in Fig. 3(b).

We retained three reports on two pages. In *cqufinal*, the placeholder *user avatar* extended beyond the avatar in both configurations. In *HarmonyGames*, digits on the 2048 board were clipped only after unfolding, when the tiles became wider.

## Data Availability

We plan to release builds, annotations, replay instructions, tree sanitization scripts, prompts, predictions, scoring scripts and the procedure and counts for matching labels across screens.

## References

[1] Zhe Liu and Chunyang Chen and Junjie Wang and Yuekai Huang and Jun Hu and Qing Wang. *Owl Eyes: Spotting UI Display Issues via Visual Understanding*. Proceedings of the 35th IEEE/ACM International Conference on Automated Software Engineering (ASE). 2020.
[2] Zhe Liu and Chunyang Chen and Junjie Wang and Yuekai Huang and Jun Hu and Qing Wang. *Nighthawk: Fully Automated Localizing UI Display Issues via Visual Understanding*. IEEE Transactions on Software Engineering. 2023.
[3] Wei Xiang and Yexinrui Wu and Xinli Chen and Xinran Li and Shi Chen. *UI-Lens: Assessing General MLLMs' Potential to Automate UI Display Quality Assurance*. Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR). 2026.
[4] Yuhui Su and Chunyang Chen and Junjie Wang and Zhe Liu and Dandan Wang and Shoubin Li and Qing Wang. *The Metamorphosis: Automatic Detection of Scaling Issues for Mobile Apps*. Proceedings of the 37th IEEE/ACM International Conference on Automated Software Engineering (ASE). 2022.
[5] Abdulaziz Alshayban and Sam Malek. *AccessiText: Automated Detection of Text Accessibility Issues in Android Apps*. Proceedings of the 30th ACM Joint European Software Engineering Conference and Symposium on the Foundations of Software Engineering (ESEC/FSE). 2022.
[6] Yirui He and Ziyao He and Syed Fatiul Huq and Sam Malek. *ReFLAIR: Detecting Responsive Layout Reflow Issues using Multimodal Generative AI*. Proceedings of the ACM on Software Engineering. 2026.
[7] Mario Linares-V\'asquez and Gabriele Bavota and Michele Tufano and Kevin Moran and Massimiliano Di Penta and Christopher Vendome and Carlos Bernal-C\'ardenas and Denys Poshyvanyk. *Enabling Mutation Testing for Android Apps*. Proceedings of the ACM Joint European Software Engineering Conference and Symposium on the Foundations of Software Engineering (ESEC/FSE). 2017.
[8] Mahan Tafreshipour and Anmol Deshpande and Forough Mehralian and Iftekhar Ahmed and Sam Malek. *Ma11y: A Mutation Framework for Web Accessibility Testing*. Proceedings of the ACM SIGSOFT International Symposium on Software Testing and Analysis (ISSTA). 2024.
[9] Thomas A. Walsh and Gregory M. Kapfhammer and Phil McMinn. *Automated Layout Failure Detection for Responsive Web Pages without an Explicit Oracle*. Proceedings of the ACM SIGSOFT International Symposium on Software Testing and Analysis (ISSTA). 2017.
[10] Ibrahim Althomali and Gregory M. Kapfhammer and Phil McMinn. *Automatic Visual Verification of Layout Failures in Responsively Designed Web Pages*. IEEE International Conference on Software Testing, Verification and Validation (ICST). 2019.
[11] Forough Mehralian and Ziyao He and Sam Malek. *Automated Accessibility Analysis of Dynamic Content Changes on Mobile Apps*. Proceedings of the IEEE/ACM International Conference on Software Engineering (ICSE). 2025.
[12] Antoine Chevrot and Alexandre Vernotte and Jean-R\'emy Falleri and Xavier Blanc and Bruno Legeard and Aymeric Cretin. *Are Autonomous Web Agents Good Testers?*. Proceedings of the ACM on Software Engineering. 2025.
[13] Yiheng Xiong and Mengqian Xu and Ting Su and Jingling Sun and Jue Wang and He Wen and Geguang Pu and Jifeng He and Zhendong Su. *An Empirical Study of Functional Bugs in Android Apps*. Proceedings of the ACM SIGSOFT International Symposium on Software Testing and Analysis (ISSTA). 2023.
[14] Junayed Mahmud and Sparsh Pandey and Nadeeshan De Silva and Atish Kumar Dipongkor and Jingjing Wu and Oscar Chaparro and Mattia Fazzini and Kevin Moran. *Automated Program Repair for UI-centric Android Bugs: How Far are We?*. Proceedings of the ACM on Software Engineering. 2026.
