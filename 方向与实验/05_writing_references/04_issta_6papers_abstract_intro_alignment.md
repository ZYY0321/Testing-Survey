# 第十九稿 · 哪些问题值得写进正文

## 摘要的落点

第十八稿末句给出 88%。分母是同一模型从静态到自主运行净减少的 25 个错误，分子是其中来自触摸失效和自动滚动的 22 个。研究者观察完整轨迹后才知道哪些目标属于这两类。这个统计量无法直接用来挑选下次要运行的目标。保留在 RQ2 及表 7 的分析中。

新的结尾将两种在运行之前能作出的决定放在一起。给定初始布局，行程不足有时已经足以判断末字无法显示。反过来，在祖先节点中找不到滚动容器，仍可能需要等文字自行移动。表 11 给出这一区别的代价，表 10 揭示直接采纳几何告警在原应用中的误报。40.8% 指 201/493 次智能体执行，与原自主运行逐项目比较，所有判断一致。这个结论只用于本文基准和指定模型。它没有说能省去 40.8% 的总时间，也没有断言留下的每一次交互都不可或缺。

## 重新读过的六篇摘要

以下均据链接中的论文首页摘要，LLMigrate 的下载版另有一页封面。比较的是摘要如何支撑最后的判断，未把某种句式当成会务要求。

|论文|摘要结尾附近的论证|取舍|
|---|---|---|
|[Ma11y，ISSTA 2024](https://seal.ics.uci.edu/publications/2024_ISSTA.pdf#page=1)|从变异框架的评测说到现有工具漏掉近半注入问题，再谈框架应用。|漏掉了哪些问题可以直接联系研究目标。我们只保留有明确比较条件的收益。|
|[PinATA，ISSTA 2025](https://arxiv.org/pdf/2504.01495#page=1)|比较两种执行方案，结合正确判定和特异度指出仍有局限。|摘要可以给数字。具体断言何时失效、额外动作如何改变目标，到[第 17 页](https://arxiv.org/pdf/2504.01495#page=17)才分开解释。HomeNapod 轨迹留在 RQ2。|
|[SetDroid，ISSTA 2021](https://tingsu.github.io/files/issta21-Setdroid.pdf#page=1)|报告真实发现、确认和修复，再解释大量非崩溃故障为何值得研究，最后概括实用性。|让结果回到开头的检测困难。未把本文目标分类写成新发现的线上缺陷。|
|[Xiong 等，ISSTA 2023](https://xyiheng.github.io/files/ISSTA_2023.pdf#page=1)|实证发现引出差分工具，再以实际发现的缺陷和已有方法遗漏的部分说明价值，另提材料。|需要保留能决定后续设计的实证对照。本文将真实修复放回 RQ3 核对，未声称开发了部署工具。|
|[LLMigrate，ISSTA 2025](https://seal.ics.uci.edu/publications/2025_ISSTA.pdf#page=2)|给出迁移成功率及工作量的变化，再与已有方法进行比较。|节省量要有质量参照。直接交代省去了多少执行，判定是否随之改变。|
|[AccessiText，FSE 2022](https://seal.ics.uci.edu/publications/2022_FSE_AccessiText.pdf#page=1)|从文字可访问性问题类型到检测方法，在真实应用的精确率和召回率处收尾。|工具论文可以直接以性能收尾。本文要解释何时需要交互，因此保留对错误发生条件的解释。|

## 哪些该改，哪些不新增

|位置|影响读者判断之处|没有继续展开的方向|
|---|---|---|
|引言、第 2 节|保留图 1 的两版工具栏。引言结尾把原应用修复和省去交互的判断连起来。|不再在引言增加背景裁切案例，也不在贡献中列某个模型的失败。|
|§3.2–3.4|保留 Symbolu 与 xbot 的不同改动。§3.3 用两个屏态各 5 个越界、仅 3 个重合解释为何要追踪同一标签，随即核实是否能看全。§3.4 已区分留白和笔画。|不从屏态变化推断整体质量或缺陷率，不新增跨设备 RQ，也不用总数巧合去解释模型机制。|
|§4–5|先解释为什么要保持首屏不变，单独考察行程和触摸响应。回放开始前交代，看到动作后果与选择动作是两个问题。|算子实现细节只在对应位置出现，保留用于复算的样本筛选和动作预算。|
|RQ1|去掉逻辑框后，额外 14 对才变得不可区分。另 5 对即使保留全部给定字段也无法区分。属性干预另答“已有线索是否被正确利用”。|不泛化为任何静态方法都做不到，不从属性改写推断模型的内部推理。|
|RQ2|回放与自主的 17/19 看似相同。后者漏掉的两个缺陷均来自原先完全不可区分的 5 对。参考 PinATA 区分验证失败和动作偏离的做法。|两套过程有接口差异，不能宣称自主规划本身导致精度变化。|
|RQ3、RQ4、讨论|保留第十八稿，原应用反例与离线成本表仍相邻。|不把每个实验扩成独立小结，不以 26 项的事后类别设计分流条件。|

第十八稿已有的复算数据和四个核验脚本沿用，未重新运行设备或模型。匿名材料入口仍待落实。


## 中英文摘要

已有研究发现，移动应用的自动化测试有时会把滚动区域边缘暂时显示不全的内容误判为截断。借助布局树识别滚动容器可以减少这类误报，但即使控件标为可滚动，用户滑到尽头也可能读不全一行文字。本文研究仅凭截图和布局树能在多大程度上检测文字和图标截断，以及何时需要实际操作应用。我们分析了 GitHub 上 35 个开源仓库中的显示问题，考察了不同屏幕尺寸下文字可见性的变化，据此构建了覆盖 140 款开源移动应用、493 个目标的可执行基准，并评测了布局检查方法和多模态模型。根据控件的位置和可移动的距离，测试往往能预先判断哪些文字滑到尽头也看不全。控件是否响应手势却可能无从判断，因为失效控件和正常控件可以给出完全相同的截图和布局树。我们进一步比较了静态检测 F1 最高的模型在各个目标上的判定。在本基准上，直接采纳布局检查的告警可省去 40.8% 的智能体执行，所有判定保持不变。若再对滚动容器以外的目标一律采用静态检测，原先排除的误报就会再次出现，因为即使没有滚动容器，标签中的文字也可能自行滚动。

Automated tests for mobile apps can mistake partially visible content at the edge of a scroll view for a clipping defect. Consulting the UI hierarchy can prevent such false alarms, but even a view marked as scrollable may stop short of revealing the last letter of a label. We investigate when screenshots and UI hierarchies suffice to detect text and icon clipping and when tests need to exercise the app. Drawing on an analysis of display issues in 35 open-source repositories on GitHub and a study of text visibility across screen sizes, we built an executable benchmark of 493 targets in 140 open-source mobile apps. We evaluated layout checks and multimodal models on this benchmark. The layout often revealed that a label would remain clipped even at the end of the scroll range. Yet a view that ignored swipes could present exactly the same screenshot and hierarchy as a working one. For the model with the highest static F1, accepting the layout check's reports would have saved 40.8% of agent runs without changing a verdict. Using the static model for all remaining targets outside scroll views brought back false alarms on labels whose text moved without a gesture.
