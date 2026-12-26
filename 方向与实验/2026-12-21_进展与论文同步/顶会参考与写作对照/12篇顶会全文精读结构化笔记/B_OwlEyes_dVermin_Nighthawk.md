# 三篇论文结构化笔记：OwlEyes（ASE'20）/ dVermin（ASE'22）/ Nighthawk（TSE'23）

三个 TXT 文件都已逐段读完，包括参考文献：OwlEyes 1660 行，dVermin 1477 行，Nighthawk 2437 行，其中 Nighthawk 第 2000 行之后全是参考文献。

**引文说明：**
- 英文引号里的内容都从 TXT 原文照抄，只做了三处机械处理：跨行断字的连字符已接回（如 "inter-/act" → "interact"）；连字 "ﬁ/ﬂ" 写成 "fi/fl"；PDF 换行合并成空格。
- 原文自己的拼写错误保留不改（如 "posts a great challenge"、"mimimum"、"scalling"、"dispaly"、"NN-size"）。
- `L数字` 指 TXT 文件里的行号。

---

## 论文 01：OwlEyes — "Owl Eyes: Spotting UI Display Issues via Visual Understanding"（ASE 2020，arXiv 2009.01417）

### 1. 研究问题与定位
- **一句话：** 只用截图，以 CNN 二分类判断截图里有没有 UI 显示问题（文字重叠、组件遮挡、图片缺失、NULL、花屏），再用 Grad-CAM 粗略标出问题区域；靠启发式数据增强扩充训练集，最后接 DroidBot 在真实 App 上找新 bug。
- **类型：** 混合型，以工具为主。顺序是试点实证（pilot study），然后方法和增强数据集，然后评估。数据集也是贡献之一（"first large-scale dataset"）。

### 2. 摘要
**原文全文：**
> "Graphical User Interface (GUI) provides a visual bridge between a software application and end users, through which they can interact with each other. With the development of technology and aesthetics, the visual effects of the GUI are more and more attracting. However, such GUI complexity posts a great challenge to the GUI implementation. According to our pilot study of crowdtesting bug reports, display issues such as text overlap, blurred screen, missing image always occur during GUI rendering on different devices due to the software or hardware compatibility. They negatively influence the app usability, resulting in poor user experience. To detect these issues, we propose a novel approach, OwlEye, based on deep learning for modelling visual information of the GUI screenshot. Therefore, OwlEye can detect GUIs with display issues and also locate the detailed region of the issue in the given GUI for guiding developers to fix the bug. We manually construct a large-scale labelled dataset with 4,470 GUI screenshots with UI display issues and develop a heuristics-based data augmentation method for boosting the performance of our OwlEye. The evaluation demonstrates that our OwlEye can achieve 85% precision and 84% recall in detecting UI display issues, and 90% accuracy in localizing these issues. We also evaluate OwlEye with popular Android apps on Google Play and F-droid, and successfully uncover 57 previously-undetected UI display issues with 26 of them being confirmed or fixed so far."

**逐句功能（共 10 句）：**

| 句 | 功能 |
|---|---|
| S1 | 背景：GUI 很重要 |
| S2 | 背景：视觉效果越来越复杂 |
| S3 | 问题：复杂度给实现带来挑战 |
| S4 | 实证依据：试点研究发现显示问题普遍存在，并点出成因（兼容性） |
| S5 | 影响：可用性和用户体验变差 |
| S6 | 方法：提出 OwlEye（深度学习、截图视觉） |
| S7 | 能力：既检测又定位 |
| S8 | 数据贡献：4,470 张人工标注截图，外加启发式增强 |
| S9 | 结果（实验）：P/R 和定位准确率 |
| S10 | 结果（真实世界）：57 个新问题，26 个已确认或修复 |

- **结果部分占 2 句**（S9、S10）。
- **共 6 个数字：** 4,470、85%、84%、90%、57、26。
- 摘要里**没有写明 gap 句**：没说现有方法哪里不行，只隐含在 S3。

### 3. 引言结构（§1，L36–157）

| 段 | 功能 |
|---|---|
| P1 | GUI 的重要性。 |
| P2 | 动机例子：花哨的视觉效果带来文字重叠、图片缺失、花屏（Fig.1），"especially on different mobile devices"。 |
| P3 | 成因是碎片化："more than 10 major versions of Android OS running on 24,000+ distinct device models"。范围句："Therefore, this study is targeting at detecting those UI display issues." |
| P4 | 现有做法一：人工测试和众测的两个问题（费人力；小问题难发现）。RAD 依赖用户反馈 "is a reactive way for bug fixing"。 |
| P5 | 现有做法二：自动 GUI 测试只能抓崩溃。**Gap 句：** "However, these automated tools can only spot critical crash bugs, rather than UI display issues which cannot be captured by the system." 紧接本文定位："In this work, we aim at detecting the UI display issues with the screenshots generated during automatic testing by visual understanding." |
| P6 | 试点研究：10,330 张截图中 43.2% 有问题；Rico 1,432 张中 "1.2% screenshots having UI display issues"。注意 §2.2 的口径是 "18 UIs from 16 apps (16/200 = 8.8% apps)"，两处口径不一致。列出五类问题。 |
| P7 | 本文做法：CNN + Grad-CAM + 启发式增强 + 集成 DroidBot；卖点是跨平台："it can be applied to any platform including Android, iOS"。 |
| P8 | 评估概要：8,940 张众测图 + 15,640 张增强图，13 个基线，用户研究，329 个真实 App 中找到 57 个问题、26 个被确认或修复。 |
| P9 | 贡献列表。 |

另外，§2.3 用一整节论证为什么不用程序分析（见第 6 节）。

### 4. RQ 原文与回答方式（§5.1，L563–582）
- **RQ1：** "RQ1: (Issues Detection Performance) How effective of our proposed OwlEye in detecting UI display issues?"
  - 数据：众测测试集 1,600 张（800 有问题 / 800 无问题，来自 162 个 App）。
  - 指标：Precision / Recall / F1，整体和按 5 类分别报。
  - 另外三项：与 13 个基线比较；模型配置消融（卷积层数、有无 BN）；数据增强消融（有无那 15,640 张增强图）。
- **RQ2：** "RQ2: (Issues Localization Performance) How effective of our proposed OwlEye in localizing UI display issues?"
  - 数据：RQ1 里检测正确的 679 张。
  - 方法：6 名开发者用 5 级 Likert 量表打分，用 Kendall's W 衡量一致性。
- **RQ3：** "RQ3: (Usefulness Evaluation) How does our proposed OwlEye work in real-world situations?"
  - 数据：F-Droid 1,500 个 + Google Play 700 个 App，用 DroidBot 探索。
  - 指标：检测到的问题数，以及开发者确认/修复数。

### 5. Contributions 原文（§1 末，L143–157）
> "• This is the first work to conduct a systematical investigation of UI display issues in real-world mobile apps. We develop a first large-scale dataset of app UIs with that kind of bugs and release it for follow-up studies.
> • Based on our pilot findings, we propose a novel approach OwlEye with CNN-based model for detecting screenshots with UI display issues, and Grad CAM-based model for localizing the buggy region in the UI.
> • We also propose a heuristics-based training data augmentation method which can automatically generate screenshots of UI display issues with bug-free UI images."

### 6. 范围与边界
- **为什么不做程序分析 / 规则（§2.3）：** "To apply the program analysis, one need to instrument the target app, develop different rules for different types of UI display issues, rewrite the code for different platforms (e.g., iOS, Android), and customize their code to be compatible on different mobile devices ... which is extremely effort-consuming. Specifically, it is not trivial to enumerate all display issues and develop corresponding rules for detection."
- **花屏类不做增强（§4）：** "Hence, we leave this category for future work, and in this study we obtain this category of screenshots online by searching ‘blurred screen’."
- **只做非功能问题（§8）：** "In contrast, our work is more about non-functional testing i.e., GUI visual issues which will not cause app crash, but negatively influence the app usability."
- **防止范围过大：** 用五类分类框定（Card Sorting，§2.2），各类占比为 occlusion 47%、overlap 21%、missing image 25%、NULL 6%、blurred 1%。滚动、动画之类"看起来像 bug 其实不是"的情况，原文完全没有讨论（原文未见）。

### 7. 数据与基准构造
**来源与标注（§2.1–2.2）：**
- 百度众测平台，562 个任务（2015.01–2016.09），10,330 张不重复截图。
- 标注方式："the first three authors individually check each of them manually with also its corresponding description in the bug report. Only GUI screenshots with the consensus from all three human markers are regarded as ones with display issues." 结果是 4,470 张有问题（43.2%）。
- 分类方法：Card Sorting。

**合成数据（§4，Algorithm 1）：**
- 基于 Rico 的截图和 JSON 视图树，随机挑一个 TextView/ImageView，按规则贴色块、偏移重写文字、贴"图片缺失"图标、写 "null"。
- 依据的观察："the TextView is covered in the vertical direction in component occlusion, while it is covered in the horizontal direction in text overlap"。

**去重与规模（§5.2）：**
- 用 ORB 特征的余弦相似度，超过 0.8 的去掉；10,000 张增强图剩 7,800 张。
- 规模表述在不同地方有出入：正文另有 "15,640 augmented screenshots"，表 1 的 Aug-data 是 7,820。

**真实与合成怎么分开，按 App 划分（§5.2，L655–664）：**
> "For the 8,940 screenshots screenshots from 562 crowdtesting apps, we utilize the 1,600 screenshots (800 with UI display issues and 800 without) from 162 apps as testing set to evaluate the performance of OwlEye, and employ another 1,000 screenshots (half of them with UI display issues) from another 50 apps as validation set ... The 6,340 screenshots from the remaining 350 apps is utilized as training set. Besides, all the 15,640 screenshots (half of them with UI display issues) generated with data augmentation is added to the training set to boost the detection performance."

也就是说，**合成数据只进训练集，测试集全部是真实众测数据，并且训练/验证/测试按 App 互不重叠。**

**合成样本的真实性论证：** 没有直接论证（原文未见）。只是间接地用 RQ1 的"增强消融"说明增强有用：P 提升 13%，R 提升 35%。

### 8. 基线
- **13 个：** SIFT/SURF/ORB 三种特征 × SVM/KNN/NB/RF 四种分类器共 12 个，外加 MLP（8 层，"190, 190, 128, 128, 64, 64, 32 and 2"）。全是通用图像分类方法，**没有任何已有的 UI 显示问题工具**（当时也没有）。
- **公平性与补强：** 没有讨论（原文未见）。
- **候选区域是否给定：** 不给定。输入整张截图，在截图级别做分类；定位用 Grad-CAM 热力图。

### 9. 指标与统计
- P / R / F1（§5.4）；定位用 Likert 打分 + Kendall's W = 0.946。
- 主结果："the precision is 0.85, indicating 85% (679/798) ... The recall is 0.84, indicating 84% (679/800)"。
- **没有显著性检验，没有重复实验，没有置信区间**（原文未见）。

### 10. 真实世界评估（§6.3，RQ3）
**筛选漏斗：**
> "Among the 2,200 collected apps, 40% (869/2200) apps can be successfully run with Droidbot, add only 15% (329/2200) of the apps can be fetched with more than one screenshot ... For the remaining 329 apps, an average of eight screenshots are obtained for each app."

**结果：**
> "For F-droid applications, 24 UI display issues are detected, among which 6 have been fixed and another 8 have been confirmed by the developers. For Google Play, 33 UI display issues are detected, among which 4 have been fixed and another 8 have been confirmed by the developers."

- 合计 57 个检出，26 个被确认或修复。表 7 列出 App 名、类别、来源、下载量、issue 编号、状态。
- **没有报真实世界的 precision，也没有报误报数**（原文未见）。
- 测试 App 与训练集无重叠："Note that none of these apps appear in our training dataset."

### 11. 失败分析、讨论与效度威胁
- **漏检原因（§6.1）：** "One common shared by these screenshots is that the buggy area is too tiny to be recognized even with human eye."
- **定位失败（§6.2）：** "most of them involve the screenshots with text overlap and component occlusion issues ... this might because of the tiny region for localizing the issues which can easily mislead the model."
- **讨论（§7）：** 跨平台（iOS 7 张中识别 5 张，71%）；跨语言（22 张中识别 16 张，73%）；依赖探索工具："If armed with a more effective automatic testing tool, OwlEye should play a bigger role"。
- **Threats to Validity：** 没有单独成节（原文未见）。

### 12. 对我们的启示
1. **"合成只进训练、测试只用真实，并按 App 划分"可以直接当先例**（§5.2，L655–664）。我们的 dev/test 已按 App 分开，可以再补一层"真实案例只用于测试或验证"的说法，回应注入样本是否真实的质疑。
2. **试点实证 → 分类 → 方法/基准，这条叙事是 ASE 认可的**（§2）。"三人一致才算有问题"加上 Card Sorting 的写法，可以直接用于我们 RQ1 的根因分类。
3. **真实世界部分按漏斗报数**（2200 → 869 → 329，§6.3），并坦白探索工具的局限（§7）。这能支撑我们"给定目标做候选级判定、和探索解耦"的设定：OwlEyes 自己承认结果受 DroidBot 限制。
4. **反面教材：** 只报确认数、不报真实世界 precision，在今天的 ISSTA 会被追问。我们应该同时报误报率。

---

## 论文 02：dVermin — "The Metamorphosis: Automatic Detection of Scaling Issues for Mobile Apps"（ASE 2022，arXiv 2212.04388）

### 1. 研究问题与定位
- **一句话：** 把同一页面在默认缩放和更大字体/显示缩放下抓到的两棵视图树做 view 级配对，比较 view 之间（重叠、裁剪）和 view 内部（文字面积比、连通域、SSIM）的不一致，以此检测缩放引起的文字截断、组件重叠、组件缺失。
- **类型：** 混合型，以工具为主。先做试点实证，200 个 App 的 476 对截图，按五子类分类。
- **与我们最相关：** 这是唯一明确处理"裁剪 vs 可滚动"的论文，而且做法正是**基于布局树的规则**，也就是我们 dVermin-style baseline 的来源。

### 2. 摘要
**原文全文：**
> "As the bridge between users and software, Graphical User Interface (GUI) is critical to the app accessibility. Scaling up the font or display size of GUI can help improve the visual impact, readability, and usability of an app, and is frequently used by the elderly and people with vision impairment. Yet this can easily lead to scaling issues such as text truncation, component overlap, which negatively influence the acquirement of the right information and the fluent usage of the app. Previous techniques for UI display issue detection and cross-platform inconsistency detection cannot work well for these scaling issues. In this paper, we propose an automated method, dVermin, for scaling issue detection, through detecting the inconsistency of a view under the default and a larger display scale. The evaluation result shows that dVermin achieves 97% precision and 97% recall in issue page detection, and 84% precision and 91% recall for issue view detection, outperforming two state-of-the-art baselines by a large margin. We also evaluate dVermin with popular Android apps on F-droid, and successfully uncover 21 previously-undetected scaling issues with 20 of them being confirmed/fixed."

**逐句功能（共 7 句）：**

| 句 | 功能 |
|---|---|
| S1 | 背景：GUI 与无障碍 |
| S2 | 场景：放大字体/显示的好处与使用人群 |
| S3 | 问题：缩放引起截断、重叠及其后果 |
| S4 | **Gap：** 现有显示问题检测和跨平台不一致检测都不适用 |
| S5 | 方法：比较默认和大缩放下同一 view 的不一致 |
| S6 | 结果（实验）：页面级、view 级 P/R，并超过两个基线 |
| S7 | 结果（真实世界）：21 个新问题，20 个已确认或修复 |

- **结果部分占 2 句。**
- **数字：** 97%、97%、84%、91%、21、20，共 6 个；另有文字形式的 "two" baselines。
- 和 OwlEyes 比，摘要更紧凑，**明确写出了 gap 句**（S4）。

### 3. 引言结构（§1，L85–231）

| 段 | 功能 |
|---|---|
| P1 | 移动 App 和 GUI 的重要性（Mac 对 Windows 的品牌忠诚度例子）。 |
| P2 | 无障碍：视觉和运动障碍；调查显示 "33% of people change the text size on their phone (20% increasing the font size)"。 |
| P3 | 老年人与老花眼，放大的好处（Fig.1，Amazon 的例子）。 |
| P4 | 普通用户（眼疲劳、强光下）也会放大。 |
| P5 | **问题与动机例子：** "the GUI of many apps is only designed for the default setting"，列出 text truncation / overflow components / component overlap / crappy layout，并指出响应式框架也解决不了。 |
| P6 | **现有方法缺陷：** 指南太抽象；人工测试费时；"OwlEyes ... is not able to detect the scaling issues about content missing"；"DiffDroid ... Yet the low precision of both component pair extraction and structural/color similarity detection of images limit its application in our scaling issue detection." |
| P7 | 思路来自跨平台不一致检测，并提出**三个挑战**：view 对应关系难建立；view 之间相互影响；不同内容类型缩放方式不同。 |
| P8 | 方法命名（卡夫卡《变形记》）。 |
| P9 | 三个阶段：view pairing / inter-view / intra-view。 |
| P10 | 评估：60 个 App、96 个有问题页面、147 个有问题 view；真实世界 21 个问题，20 个确认或修复。 |
| P11 | 贡献列表。 |

**Gap 句原文**（见于摘要；§3.3 有更具体的版本）：
> "Previous techniques for UI display issue detection and cross-platform inconsistency detection cannot work well for these scaling issues."

§3.3：
> "We observe that some screenshots with scaling issues do not have clear visual characteristics, e.g., a screenshot with a component missing looks good if not compared with the screenshot of default scaling, thus cannot be automatically detected with the visual understanding techniques like OwlEyes [42]."

### 4. RQ 原文与回答方式（§5.1，L741–755）
- **RQ1：** "RQ1: (Issue Detection Performance) What is the performance of dVermin for detecting UI pages containing scaling issues?"
  - 数据：截图数据集 213 张干净 + 96 张有问题；视图树数据集 213 + 96。
  - 指标：有问题类和干净类各自的 P/R/F1；另报时间开销（每对页面中位数 70 秒）。
  - 基线：OwlEyes、DiffDroid。
- **RQ2：** "RQ2: (Issue Localization Performance) How effective is our dVermin in localizing views with scaling issues?"
  - 数据：23,663 个 view，其中 147 个有问题。
  - 指标：view 级 P/R/F1（有问题类 + 干净类）。
  - 基线：只有 DiffDroid，因为 OwlEyes 只能给出大致区域。
- **RQ3：** "RQ3: (Usefulness Evaluation) How effective is our proposed dVermin in detecting scaling issues in practical apps?"
  - 数据：按同样标准从 F-Droid 抽 80 个 App。
  - 指标：提交的 issue 数和确认/修复数。

原文对 RQ 设计的说明：
> "We utilize RQ1 and RQ2 to investigate the performance of our proposed dVermin in different granularity, i.e., buggy UI page and buggy view in the page, which also facilitate the comparison with different baselines."

### 5. Contributions 原文（L217–231）
> "• The first work focusing on the detection of scaling issues of mobile apps, to the best of our knowledge. We begin with a pilot study to reveal the prevalence of the scaling issues induced by using a larger display scale and categorize the issues for facilitating follow-up studies.
> • The first automated approach dVermin for mobile app scaling issue detection, which contains three phases including view pairing, inter-view inconsistency detection, and intra-view inconsistency detection to check the inconsistency of a view under default and larger display scales.
> • Effectiveness evaluation of dVermin with 60 apps achieving high precision and recall of scaling issue detection; and usefulness evaluation of dVermin with 20 confirmed/fixed GitHub issue reports."

### 6. 范围与边界（与我们的真截断 vs 似截断高度相关）
- **分类只作展示，不作评估依据：** "Note that, this categorization is only for demonstration, not for evaluation."
- **定义里显式排除"可滚动可达"：**
  - "Content Cropping (60%): part of the information in a component is totally invisible, and the users might not be aware of the information loss."
  - "Component Missing (23%) : some components are totally missing from the UI page (cannot be scrolled), thus the uses cannot reach certain functionalities."
- **可滚动容器直接排除（§4.2.3）：** "We also note that certain cropping views could be made visible through scrolling its parent view. We detect whether a view is scrollable with its class name, i.e., ScrollView, RecyclerView, and do not consider these views for cropping detection."
- **可收起的覆盖层排除（§4.2.2）：** "Note that some overlapping views could be separated from each other by moving one of them. For example, for DrawerLayout, even if it is drawn on another sibling, it won’t fully block the view behind it because it can be collapsed. Therefore, we do not consider this type of view for overlapping sibling detection."
- **省略号截断不算问题（§4.3.1）：** "However, if the text inside is ellipsized, which is determined by the “getEllipsize” attribute, we would ignore it."
- **动态滚动明确划出范围（§6.2）：** "Since some scrollable views may be set dynamically when running the code, it is beyond the scope of this study."
- **与 OwlEyes 分类的对应关系：** OwlEyes 的后三类（missing image / NULL / blurred）"can hardly occur in our scenario"；前两类 "roughly correspond to the view cropping and view overlapping respectively"。
- **依赖的数据源（§2.2）：** UIAutomator 会剔除透明、不可见、超出屏幕的组件（"When a component is transparent, invisible or beyond the region of the screen, it will be eliminated by UIAutomator. Thus only a subset of the whole components in a UI page is obtained."），所以改用 Layout Inspector 获取完整视图树和每个 view 的图像。

### 7. 数据与基准构造
**来源（§3.1）：**
- F-Droid，选取标准："more than 1K downloads in Google Play (popular), more than three years of development history (trustworthy), and more than 100 code commits (well maintained)"。
- 随机选 200 个 App，共 476 对截图（默认 vs 最大缩放）。

**标注：**
- 试点研究："the first three authors individually check each of them manually ... Only the screenshots with the consensus from all three human markers are regarded as ones with scaling issues." 结果 96 张（20.1%），来自 60 个 App（30.0%）。
- 评估集（§5.2）："three annotators individually conduct the manual checking, and the disagreement is sent over to one author for the final decision. Then a face-to-face meeting is organized for discussing the difference among the results, until a consensus is reached."

**三个缩放设置：** DD-size（默认显示、默认字体）、LD-size（最大显示、默认字体）、LL-size（最大显示、最大字体）；Pixel 2 模拟器，1080×1980。

**规模（§5.2）：**
> "a view dataset with 213 clean VTs and 96 buggy VTs, with 23,663 views and 147 of them are buggy, a hierarchy dataset with 213 clean hierarchy XML files and 64 buggy files involving 133 buggy UI components, and a screenshot dataset with 213 clean screenshots and 96 buggy ones."

**数据划分：** 没有划分，试点数据直接拿来评估，理由是：
> "We reuse the 60 apps from the motivational study in Section 3.1 for the evaluation of dVermin. Note that, this would not influence the experimental results since our dVermin is not the learning-based approach which needs the separated training dataset and test dataset."

**合成数据：** 没有，全部是真实 App（原文未见合成）。

**怎么到达页面：** "For each app we test, we generate a UI execution script for manipulating app on different devices and testing the same page." 用 Appium 回放。也就是说**页面状态是给定的，评估和探索解耦。**

**ID 注入（§4.1）：** 反编译 APK，给布局 XML 的每个节点注入 `android:mappingID` 后重编译，用来做 view 配对。这和我们"源码注入"在工程手法上是同类的，但目的是配对，不是制造缺陷。

### 8. 基线（§5.4）
**OwlEyes：**
> "For our experiment, we employ the trained model provided on its website, and input the screenshot under a larger scale for determining whether the scaling issue exists ... Yet it can only highlight a general region, rather than the detailed views as provided by our approaches, thus we only utilize this baseline in buggy UI page detection (RQ1), while do not use it for buggy view localization (RQ2)."

**DiffDroid：**
> "we reuse the code provided on its website, and collect the training and testing data with DiffDroid following its original paper ... Based on this labeled dataset, we utilize five-fold cross validation to obtain its performance."

**公平性的表述（§7 Threats）：**
> "Regarding internal threats, we reuse the trained model of the baseline OwlEyes; reuse the source code of the baseline DiffDroid, and strictly follow the description in the original paper for model training. This helps ensure the accuracy of the experiments."

**是否补强：** 没有。OwlEyes 没有在缩放数据上重新训练；DiffDroid 只用 5 折交叉验证训练。论文把 DiffDroid 表现差归因于任务不匹配（见第 11 节）。

**候选是否给定：**
- 页面给定（脚本到达页面）；view 级评估覆盖视图树里的全部 view，没有预先给定候选 view。
- 基线按各自能力只用在适用的 RQ 上（OwlEyes 只用于页面级）。

### 9. 指标与统计
- P / R / F1，**同时报有问题类和干净类**："In addition, we also present the precision, recall, and F1-score for the clean category, i.e., clean UI page and clean view, which are computed in a similar way."
- 结果：页面级有问题类 P/R = 0.97/0.97，干净类 0.92/0.92；view 级有问题类 0.84/0.91，干净类 0.99/0.99。
- 基线：OwlEyes 有问题类 0.39/0.50；DiffDroid 页面级有问题类 0.30/0.11，view 级 0.11/0.11。
- 时间开销：每对页面中位数 70 秒，其中约 97% 花在 inter-view 分析；OwlEyes 每张 0.09 秒；DiffDroid 42 秒。
- **没有显著性检验和置信区间**（原文未见）；也没有标注一致性系数（只描述了流程）。

### 10. 真实世界评估（§6.3，RQ3）
- 按 §3.1 的标准随机抽 80 个 F-Droid App。
- 结果："In total, 21 scaling issues are detected, and 20 (95%) of them have been confirmed/fixed by app developers, while the remaining one is pending."
  - 表 3：19 个 fixed、1 个 confirmed、1 个 pending，并列出 issue ID、App、类别、版本、下载量。
- 引用了开发者原话：
  - "Thanks a lot! Accessibility is always one of those tricky things that’s hard to cover unless we spend a lot of time testing"
  - "This is definitely a bug, I didn’t test these intro screens with so large scaling and font size"
- **没有报真实世界的误报数或 precision**（原文未见）。规模很小（21 个），在 ASE 被接受。

### 11. 失败分析与效度威胁
**OwlEyes 失败的原因，正是我们核心区分的证据（§6.1）：**
> "Furthermore, there might be some cases that look like having display issues and are detected as having issues by OwlEyes, yet the involved views can be scrolled (i.e., not an issue)."

**dVermin 自己的误报和漏报（§6.2）：**
> "However, the text view is scrollable; thus there is no issue. Our approach checks whether a view is scrollable according to the type of the view (e.g., ScrollView, RecyclerView). Since some scrollable views may be set dynamically when running the code, it is beyond the scope of this study."

> "The view has “getEllipsize” attribute, and dVermin determines it can be with ellipsis (i.e., not treated as scaling issue), but its appearance is cropped."

**DiffDroid 失败的三条原因（§6.2）：**
1. 用 XPath 配对不准；
2. 从截图切出的 view 图像会混入其他 view，引入噪声；
3. 原任务每个 App 有 130 个平台的数据可学，"in our cross-scale scenario, since there are only limited scale settings, the performance is far from satisfactory"。

**Threats（§7）共三段：**
- External："These apps are all commonly-used and popular ones, which relatively reduces this threat."
- Internal：复用基线的模型和代码（见第 8 节引文）。
- Construct：三种缩放设置 "can help diversify our experimental dataset and better evaluate the robustness of our approach"。

### 12. 对我们的启示
1. **把"可滚动可达不算截断"写进定义有直接先例**（§3.2 中 Component Missing 的 "(cannot be scrolled)"、§4.2.3、§6.2）。dVermin 用类名判断可滚动，并把动态滚动列为 "beyond the scope"，我们的 RQ3（"证据缺失 vs 误用"）可以把这当作**布局规则类方法的典型失败机制**。§6.1 里 OwlEyes 被滚动内容误导，也给了我们"纯视觉会把似截断当真截断"的已发表证据。
2. **候选怎么给、和检测解耦有先例：** 页面由脚本给定（§4.4、§5.2），评估按"页面级 + view 级"两个粒度报（§5.1），基线只用在适用的粒度上。我们可以这样写："target 级判定沿用 dVermin 的做法，在给定页面状态下评估，把探索排除在外"。同时**报正负两类的 P/R**（§5.3），这特别适合我们那 13 对标签相反的诊断样本。
3. **基线完整度：** ASE 接受了"复用作者发布的模型和代码，严格按原文复现"这种写法（§7），基线没有为新任务重训也照样过了。但 OwlEyes 只拿到 0.39 的 P，读起来有"稻草人"之嫌。建议我们做到同等或更强：基线忠实复现 + 适配说明 + 报告证据上限（oracle evidence）。
4. **真实世界的小数字可以这样报：** 21 个检出、20 个确认/修复，配表格（ID、下载量、状态）和开发者原话（§6.3）。我们 125 份商业 issue 复现 15 页 16 处、84 对折叠页这种量级，可以用同样的格式；数量小就靠"确认率 + 原话"来增强可信度。
5. **不划分数据的风险：** dVermin 说规则方法不需要划分（§5.2）。但我们的规则如果是在 dev 集上调出来的，必须坚持按 App 划分 dev/test，在这点上要比 dVermin 更严格，并写明阈值只在 dev 上确定。

---

## 论文 03：Nighthawk — "Nighthawk: Fully Automated Localizing UI Display Issues via Visual Understanding"（TSE 2023，arXiv 2205.13945；是 OwlEyes 的期刊扩展版）

### 1. 研究问题与定位
- **一句话：** 把 UI 显示问题检测改写成目标检测任务（Faster-RCNN + ResNet50），训练数据全部由改进后的启发式规则自动生成（"不需要人工标注"），在生成数据和真实众测数据上分别评估，最后接 DroidBot 在 4,000 个 App 上找新问题。
- **类型：** 混合型，以工具为主。保留了 OwlEyes 的试点研究，新增"XML 静态分析可行性"的小实验，数据生成方法也作为贡献。

### 2. 摘要
**原文全文：**
> "Graphical User Interface (GUI) provides a visual bridge between a software application and end users, through which they can interact with each other. With the upgrading of mobile devices and the development of aesthetics, the visual effects of the GUI are more and more attracting, and users pay more attention to the accessibility and usability of applications. However, such GUI complexity posts a great challenge to the GUI implementation. According to our pilot study of crowdtesting bug reports, display issues such as text overlap, component occlusion, missing image always occur during GUI rendering on different devices due to the software or hardware compatibility. They negatively influence the app usability, resulting in poor user experience. To detect these issues, we propose a fully automated approach, Nighthawk, based on deep learning for modelling visual information of the GUI screenshot. Nighthawk can detect GUIs with display issues and also locate the detailed region of the issue in the given GUI for guiding developers to fix the bug. At the same time, training the model needs a large amount of labeled buggy screenshots, which requires considerable manual effort to prepare them. We therefore propose a heuristic-based training data auto-generation method to automatically generate the labeled training data. The evaluation demonstrates that our Nighthawk can achieve average 0.84 precision and 0.84 recall in detecting UI display issues, average 0.59 AP and 0.60 AR in localizing these issues. We also evaluate Nighthawk with popular Android apps on Google Play and F-Droid, and successfully uncover 151 previously-undetected UI display issues with 75 of them being confirmed or fixed so far."

**逐句功能（共 11 句）：**

| 句 | 功能 |
|---|---|
| S1–S2 | 背景 |
| S3 | 问题 |
| S4 | 试点研究的实证依据 |
| S5 | 影响 |
| S6 | 方法 |
| S7 | 能力：检测 + 定位 |
| S8 | 第二个问题：标注成本 |
| S9 | 第二个方法：自动生成数据 |
| S10 | 结果（实验） |
| S11 | 结果（真实世界） |

- **结果部分占 2 句。**
- **共 6 个数字：** 0.84、0.84、0.59、0.60、151、75。
- 结构几乎照抄 OwlEyes，多出 "问题 2 → 方法 2" 这一对（S8–S9）。

### 3. 引言结构（§1，L23–235）

| 段 | 功能 |
|---|---|
| P1 | GUI 的重要性。 |
| P2 | 花哨的效果带来显示问题（Fig.1）。 |
| P3 | 碎片化成因；"this study is targeting at detecting those UI display issues"。 |
| P4 | 人工测试和众测的两个问题（"are often ignored by the testers"）；RAD 是被动修复。 |
| P5 | **Gap 句**与 OwlEyes 相同："However, these automated tools can only spot critical crash bugs, rather than UI display issues which cannot be captured by the system." |
| P6 | 试点研究，**新增"静态分析不够"的实证**："We use static analysis of XML file to analyze 100 screenshots (50 buggy screenshots and 50 bug-free screenshots) ... The results show that the precision of static analysis method is 0.32, and the recall is 0.36. The result shows that UI display issues cannot be completely detected only by static analysis." |
| P7 | **自家前作的缺陷：** "First, the localized issue area by OwlEye is usually too large, thus can hardly accurately guide the follow-up bug fixing ... Second, the OwlEye relies on large number of GUIs with display issues, and collecting the data is time-consuming." |
| P8 | 本文做法：转成目标检测，用 Faster-RCNN。 |
| P9 | 数据自动生成，并声称更真实："Through user experiments, our latest issue data generated by Nighthawk is closer to the real issue data than the data expansion method in OwlEye"。 |
| P10 | 评估概要：64,000 张生成图训练，1,600 张众测图 + 8,000 张生成图测试；与 OwlEye 及 13 个基线比较。 |
| P11 | 真实世界："Among 1328 apps, we find that 151 of them are with UI display issues"。这里把"App 数"和"问题数"混写了。 |
| P12 | 扩展版的贡献列表。 |

### 4. RQ 原文与回答方式（§5.1，L682–708）
- **RQ1：** "RQ1: (Issues Detection Performance) How effective is our proposed Nighthawk in detecting UI display issues?"
  - 数据：生成测试集（每类 1,000 张）+ 真实众测 1,600 张（每类 400 张，正负各半）。
  - 指标：两套数据上分别报 P/R/F1，与 OwlEye 及经典基线比较。
- **RQ2：** "RQ2: (Issues Localization Performance) How effective is our proposed Nighthawk in localizing UI display issues?"
  - 指标：AP / AR（置信度 > 0.5、IoU ≥ 0.5）；OwlEye 的热力图先二值化成框再比较。
  - 只报真实数据集上的结果："Due to the limitation of space, we only show the localization results in the real-world dataset"。
- **RQ3：** "RQ3: (Contribution of Data Auto-generation) What is the contribution of the data auto-generation approach?"
  - 实验一：训练规模曲线（2,000–9,000 张有问题图）。
  - 实验二：同样数据量下，Auto-DataGen 对比 OwlEye 的 DataAug，测试集是真实众测数据。
- **RQ4：** "RQ4: (Usefulness Evaluation) How does our proposed Nighthawk work in real-world situations?"
  - 数据：4,000 个 App + DroidBot。
  - 指标：检出数、确认/修复数、真实世界 precision（151/186）。

### 5. Contributions 原文（扩展贡献，L200–235）
> "This paper is an extended version of our earlier study [21]. The extension makes the following additional contributions:
> • We adopt the Faster-RCNN model to not only identify buggy GUI screenshot, but accurately point out the location of display issues within the screenshot, which better helps developers and tester debug their GUI code.
> • To avoid the requirement of large-scale manual labeling, we propose a heuristic-based training data auto-generation method to automatically generate diverse and realistic screenshots with UI display issues from bug-free UI screenshots.
> • We carry out experiments on a large-scale dataset to verify that the Nighthawk can automatically train and detect UI display issues without manual annotation with promising results. At the same time, we also evaluate the issue localization performance of the Nighthawk and the impact of the number of datasets on the performance of the Nighthawk.
> • We release the implementation of Nighthawk, the detailed experimental results, and the large-scale dataset of app UIs with four kinds of issues and issue localization information, for other researchers’ follow-up studies."

### 6. 范围与边界
- **花屏类排除（§4）：** "In addition, the preliminary survey results show that the number of such bugs is small, accounting for only 1% of the crowdtesting data (see Section 2.2). Hence, we leave this category for future work."
- **静态分析能做什么、不能做什么（§2.3）：** "since the missing image and blurred screen issues cannot be detected by static analysis of XML file"。
- **静态分析失败的具体原因（与我们的覆盖层遮挡、树里证据缺失直接相关，§2.3 L371–384）：**
> "For component occlusion, as shown in Figure 3(a), because the font size in the JSON file cannot be obtained, the issue that the font is displayed incompletely in EditText cannot be detected. As shown in Figure 3(b), the toolbar, spinner and dialog will float in front of the component, which will cause noise to the detection. For text overlap, there is still noise such as component occlusion. For null value, there are more nulls in the text acquisition process, most of which are due to the problems existing in the process of getting JSON files, but there is no problem in the actual UI display, which will add a lot of noise to the detection of such bugs."
- **只做非功能问题（§8）：** "our work is more about non-functional testing i.e., GUI visual issues which will not cause app crash, but negatively influence the app usability."
- 滚动、跑马灯这类"看似截断"的情况没有讨论（原文未见）。

### 7. 数据与基准构造
**生成参数怎么定，用于论证真实性（§4，L520–531）：**
> "For the generation methods of these four kinds of issues, we conducted a pilot study. In detail, we select 500 issue screenshots of different apps for each type of issue to summarize the characteristics of issue screenshots, and the settings and parameters of the auto-generation method is based on the summarized characteristics. The general principle of the auto-generation is that we randomly decide the occlusion/overlap offset or occlusion/overlap region to generate diversified screenshots, and we assume the large number of generated screenshots in training dataset can mitigate the problem caused by too large or too slight offset."

**每类规则都对应真实观察：**
- 遮挡："The pilot study also reveals that when occlusion happens, the two involved components are usually with the same width but different height."
- 文字重叠：偏移量 "random(−0.5 × w, 0.5 × w) which is observed in the pilot study"，字体颜色从黑、灰、白中随机取。
- 图片缺失："We summarize 10 common icons from our pilot study."

**用真实世界结果反证生成数据的完整性（§4）：**
> "Through our real-world app detection in RQ4, we find there are slight different icons which can be detected by Nighthawk (indicating the effectiveness of our propose approach), and donot find entirely different new icons (indicating the relatively completeness of the training dataset.)."

**"用户实验证明更真实"：** 引言 P9 这样声称，但正文**没有给出这个用户实验的设计和数字**（原文未见）。

**规模与划分（§5.2）：**
- 30,000 个 Rico App，生成 50,000 张，经 ORB 余弦 0.8 去重剩 40,000 张有问题图（每类 10,000），再配同数量的对应无问题图，共 80,000 张。
- "Set the training set, testing set and validation set according to the ratio of 8:1:1." 这是**随机划分，没有声明按 App 划分。**
- 真实测试集："the testing set also includes the 1,600 screenshots (800 with UI display issues and 800 without) from 300 crowdtesting apps (Note that in order to compare with OwlEye, we use the same test dataset in OwlEye.)"。注意 OwlEyes 原文写的是 162 个 App，两处不一致。
- "Considering the long training time, we used the 3-fold cross-validation. For simplicity, we present the average performance of the experimental results."

**生成数据 vs 真实数据分开报（§6.1）：**
> "Although our Nighthawk is training on the data-generation dataset, the average precision and recall in the real-world dataset are only 0.017 and 0.016 lower than the data-generation dataset, which further shows the effectiveness of our Nighthawk."

### 8. 基线（§5.3）
- 正文写 "we compare it with 6 baselines"，但表 4 实际列了 12 个"特征 × 分类器"组合 + MLP + OwlEye；引言说 "OwlEye and 13 other state-of-the-art baselines"。**基线数量的表述前后不一致。**
- 与 OwlEye 比较时控制了训练数据："We compare the performance of the newly-designed model and the old model in OwlEye with the same training and testing data"。
- **定位比较的适配：** "Since the localization result of OwlEye is in the form of heat map, in order to compare its performance with Nighthawk, we use image binarization to determine the bounding box of the highlighted area of heat map"。作者也承认评价标准变了，这对 OwlEye 不利（见第 11 节）。
- **候选是否给定：** 不给定，整图做目标检测，模型自己输出框。

### 9. 指标与统计
- 检测：P / R / F1，以及混淆矩阵（表 2）。注意：正文对 FN/FP 的文字定义写反了："FN is the screenshot of the incorrectly predicted as buggy; ... FP is the screenshot incorrectly predicted as normal."，与表 2 和公式矛盾。
- 定位：AP / AR，IoU ≥ 0.5，置信度 > 0.5。
- 3 折交叉验证，**只报平均值，不报方差**；**没有显著性检验和置信区间**（原文未见）。

### 10. 真实世界评估（§6.4，RQ4）
**漏斗：**
> "Among the 4,000 collected apps, 70% (2785/4000) apps can be successfully run with Droidbot, and only 33% (1328/4000) of the apps can be fetched with more than one screenshot"

**结果：**
> "For F-Droid applications, 82 UI display issues are detected, among which 23 have been fixed and another 18 have been confirmed by the developers. For Google Play, 69 UI display issues are detected, among which 25 have been fixed and another 9 have been confirmed by the developers."

- 合计 151 个检出，75 个被确认或修复。
- **报了真实世界 precision：**
> "The results reveal that Nighthawk can not only cover all the issues detected by OwlEye, but also find 66 more issues than OwlEye. The precision of Nighthawk is 81% (151/186), which is 14%((81%-71%)/71%) higher than that of OwlEye."

- 开发者反馈只做了概括，没有引原话："they say that the UI display issue has a great impact on the user experience and needs to be repaired as soon as possible."

### 11. 失败分析、讨论与效度威胁
- **漏检（§6.1）：** "One common shared by these screenshots is that the buggy area is too tiny to be recognized even with human eye."
- **IoU 指标本身的局限，主动替自己解释（§6.2）：** "although the predicted localization result is judged to be wrong due to IoU less than 0.5, the indicated bug area is basically correct, which can also provide corresponding presentation for developers."
- **坦白评价标准对基线不利（§6.2）：** "Please note that the worse performance of OwlEye in AP and AR is due to the different evaluation criterion. In the previous paper, we used manual evaluation to determine the accuracy of UI display issue localization ... By comparison, the AP and AR indicators require the IoU area to be more than 0.5"。并归纳出三种情况：incomplete issue detection / localization noise / localization drift。
- **讨论（§7）：** 跨平台（iOS / Mac OS / Windows 80 张中识别 69 张，86.3%）；跨语言（80 张中识别 70 张，87.5%）；依赖探索工具（同 OwlEyes）。
- **Threats to Validity：** 没有单独成节（原文未见）。

### 12. 对我们的启示
1. **注入数据的真实性怎么论证，有三板斧可以照搬**（§4、§6.1、§6.4）：
   - (a) 注入算子的参数和类型来自真实案例的试点归纳（他们每类 500 张；我们可以用 47 个开源 + 125 份商业 + 20 个框架 issue，给每个算子标注"源自哪些真实案例"）；
   - (b) 同一方法在注入集和真实集上分别报，并报差距（他们是 0.017 / 0.016）；
   - (c) 用真实世界结果反证覆盖度（"没有发现完全新的图标"，对应到我们就是"真实案例里没有出现算子覆盖不了的成因"）。

   反面提醒：他们声称做过"user experiments"却没给细节，这种写法会被审稿人抓。
2. **"树里证据缺失"导致 RQ3 失败，有现成的已发表证据**（§2.3 L371–384）：JSON 里拿不到字体大小，浮层（toolbar/spinner/dialog）造成噪声，取树过程中出现假 null；XML 静态分析 P = 0.32、R = 0.36。这几乎就是我们"missing evidence vs misuse"二分里 missing evidence 的先例，还对应我们的"覆盖层遮挡"这类似截断情况。
3. **真实世界部分要报 precision**（151/186 = 81%，§6.4）。这是 TSE 版比 ASE 版改进的地方。我们 RQ4 无论选"找新缺陷"还是"验证基准失败模式在真实 App 上是否成立"，都应该报误报数。
4. **适配基线时坦白评价口径差异**（§6.2 关于 OwlEye AP/AR 偏低的说明）。可以用在我们的 GPT 双裁剪判定、UI-Lens 风格视觉基线上：我们给定 target 和候选区域，而它们原本是整图检测，这种口径差异要在正文里明说，避免"不公平"的质疑。
5. **TSE 版自身的问题要引以为戒：** 生成数据 8:1:1 随机划分，没有按 App 划分；3 折交叉验证只报平均值；基线数量和 App 数前后矛盾；FN/FP 定义写反。ISSTA 2027 的审稿人会对这些敏感，我们应该：按 App 划分（已做）、报方差或 bootstrap 置信区间、数字统一维护在一份 single-source 表里。

---

## 三篇综合：针对我们的 Open questions

| Open question | 三篇怎么处理（原文位置） | 对我们的建议 |
|---|---|---|
| 候选区域怎么给 | OwlEyes / Nighthawk 整图不给候选；dVermin 用脚本给定页面，在 view 级评估全部 view（§4.4、§5.2）；OwlEyes 承认受探索工具限制（§7） | 用 dVermin 的"页面状态给定 + 多粒度"作先例，把我们的 target 级判定写成"在给定页面和目标下做验证"；另报一组"不给候选"的页面级结果当补充 |
| 基线要多完整 | dVermin "reuse ... strictly follow the description in the original paper"（§7），未重训也被 ASE 接受；Nighthawk 适配 OwlEye 的热力图并坦白口径差异（§6.2） | 忠实复现 + 写明每个适配点 + 给出"喂真实证据时的上限"，避免稻草人质疑 |
| 是否完善自己的树/交互规则 | dVermin 的规则只按类名判断滚动，失败了就写 "beyond the scope"（§6.2），照样发表 | 自己的 verifier 不必完美；失败要按"证据缺失 / 误用"归类写进 RQ3，阈值只在 dev 集上定 |
| 关键指标 | 三篇都只用 P/R/F1（+AP/AR、Likert）；dVermin 额外报干净类（§5.3）；**都没有显著性检验和置信区间** | 报正负两类的 P/R/F1，13 对诊断样本单独报"成对正确率"；样本小，加 bootstrap 置信区间或 McNemar 检验（这条是我们自己的建议，三篇里都没有） |
| 合成注入的真实性 | OwlEyes：合成只进训练、测试全用真实、按 App 划分（§5.2）；Nighthawk：参数来自 500 张真实样本的试点、两套数据分别报、真实世界反证覆盖度（§4、§6.1、§6.4） | 算子与真实案例一一溯源；同一方法在注入集和真实集上的表现差距要报出来；RQ4 选"基准失败模式在真实 App 上是否成立"，可以直接回答真实性问题 |
| 小样本真实世界数字怎么报 | dVermin 21 个检出、20 个确认/修复 + 开发者原话（§6.3）；OwlEyes 报漏斗 2200 → 869 → 329（§6.3）；Nighthawk 报 precision 151/186（§6.4） | 表格（App、类别、下载量、状态）+ 漏斗 + precision + 开发者原话；小数字用"比例 + 原始计数"并列的方式报 |
| 自主 GUI agent 怎么评估 | 三篇都没有评估 agent（原文未见）；只用 DroidBot 探索，并承认它是瓶颈（OwlEyes §7、Nighthawk §7） | 建议把 agent 当成"探索 + 判定"一体化的第二种设定单独评估，和候选级判定分开报，避免混淆 |
| 真截断 vs 似截断（滚动 / 覆盖层） | dVermin 的定义把 "cannot be scrolled" 写进去了；OwlEyes 被可滚动内容误导（dVermin §6.1）；Nighthawk 指出浮层是噪声（§2.3） | 这三处是我们核心区分最直接的已发表依据，建议在 Introduction 和 Motivation 里引用 |
