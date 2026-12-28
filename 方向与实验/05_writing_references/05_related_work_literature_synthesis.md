# 从滚动误报到截断判定

## 原稿中真正缺的一步

第十七稿第一个例子有说服力，但直到引言后面才概括已有方法。这样写，读者不容易判断这件事在移动应用测试里究竟是已经观察到的失败，还是为了引出实验而设想的场景。备选稿把已有论文报告的误报放在前面，然后沿着一种合理的解决办法往下问。利用布局树知道控件可以滚动，够不够证明用户能看到最后一个字？

12 月 16 日讨论会的智能纪要在“各部分内容撰写要求”中提出，要压缩引言中的细节数字，用实验证据说明静态图像基准的局限。纪要没有要求把方法名和各项不足一一放入摘要。此处只引用会议记录的大意，不把它当成个人逐字发言。

## 同类研究真正做到哪一步

| 论文及位置 | 论文提出并回答的问题 | 本文如何承接 |
|---|---|---|
| [Owl Eyes，ASE 2020，摘要](https://conf.researchr.org/details/ase-2020/ase-2020-papers/15/Owl-Eyes-Spotting-UI-Display-Issues-via-Visual-Understanding) | 给定 GUI 截图，如何识别显示异常并定位区域。 | 说明视觉检测的用途。对图 1 的两个版本，单张首屏截图没有区分信息。这个结论来自本文的配对设计。 |
| [UI-Lens，CVPR 2026，错误分析，PDF 第 8 页](https://openaccess.thecvf.com/content/CVPR2026/papers/Xiang_UI-Lens_Assessing_General_MLLMs_Potential_to_Automate_UI_Display_Quality_CVPR_2026_paper.pdf#page=8) | 作者给出 “Normal Edge Truncation” 这一误差类型。正常轮播等组件的边缘内容会被模型误报为裁切。该文还有跨页面任务。 | 已有观察可以直接支撑本文的起点。单看这项误报，还不能知道加入布局树后哪些问题会被解决、哪些会漏掉。 |
| [dVermin，ASE 2022](https://doi.org/10.1145/3551349.3556935)，[第 4.2.3 节](https://scispace.com/pdf/the-metamorphosis-automatic-detection-of-scaling-issues-for-3dsskw6q.pdf#page=6)与[图 8(a)](https://scispace.com/pdf/the-metamorphosis-automatic-detection-of-scaling-issues-for-3dsskw6q.pdf#page=10) | 比较不同缩放配置。在父子控件裁切检查中，根据类型识别并排除可滚动视图。作者报告过一个反例，运行时才设置的滚动能力没有被识别，导致误报。 | 由此引出反方向。即便正确识别滚动容器，实际行程也可能不足。本文的受控实验不等于在原平台上复测 dVermin。 |
| [AccessiText，FSE 2022，PDF 第 6 至 8 页](https://seal.ics.uci.edu/publications/2022_FSE_AccessiText.pdf#page=6) | 增大字号后，滚动以收集额外控件，区分控件消失和移出视口。作者还讨论了自动滚动失败造成的误报。论文也研究裁切和截断。 | 即使按钮在两个首屏都能找到，按钮内部最后一个字能否看到，仍是另一个判定。 |
| [ReFLAIR，FSE 2026，PDF 第 7、13 至 14 页](https://seal.ics.uci.edu/projects/ReFLAIR/ReFLAIR.pdf#page=13) | 网页重排后，用滚动和展开检查信息或功能是否丢失。作者报告过轮播拖动时可见、放手吸附后文字再次消失的例子。 | 已有工作关注交互与检查时机。这里在原生应用中保持起始配置，比较同一目标在不同观察条件和动作下的测试判定。 |

## 哪些话有依据

可以写，已有研究观察到滚动区域边缘的误报，也有方法识别滚动容器或实际操作界面。仍值得研究的是，哪些截断能从首屏和布局树判定，什么时候这两者提供的信息完全相同，以及改变可用操作后，测试会纠正什么又会错过什么。

不能据此声称此前无人研究、现有方法都只看截图，或把本研究模型在 16 个目标上的漏检数归给 dVermin、AccessiText 等原工具。本文也没有证据判断其他团队为什么没有采用同一研究设计。能解释的是这些论文原本的任务、输入和评价单位。

## 摘要、引言与相关工作的分工

摘要用领域已知误报引出新问题，不列论文名。当前选择保留开源来源、基准规模和一个解释收益分布的比例。五个模型中四个漏掉全部 16 例，仍是支持判断的强证据，留在第 6.1 节与属性干预一起读。88% 指静态 F1 最高的模型在 493 个目标上净少的 25 个错误中，有 22 个来自两组目标，绝非五个模型的平均提升。

引言让已有工作与图 1 相互解释。第一种做法可能误报可恢复内容。换用布局信息后，若把可滚动当成能看全，又可能漏掉行程不足。再进一步，实际滑过一次、看到控件发生移动，也未必证明最后一个字已露出。相关工作交代各文的限定条件以及本文的属性干预如何承接。没有改动实验或结论。


## 备选摘要

已有研究发现，在移动应用的自动化测试中，模型有时会将滚动区域边缘显示不全的内容误判为截断缺陷，尽管用户只需滑动就能看全。借助布局树识别可滚动控件，有助于排除这类误报。然而，即使布局树表明控件可以滚动，用户也可能滑到尽头仍读不全一行文字。本文研究自动化测试仅凭截图和布局树能在多大程度上识别文字和图标截断缺陷，以及何时需要与应用交互。我们分析了 GitHub 上 35 个开源仓库中的显示问题，考察了屏幕尺寸变化对文字可见性的影响，并据此构建了可执行的测试基准。在 140 款开源移动应用的 493 个目标上，我们比较了基于布局规则和多模态模型的检测方法。研究发现，从布局树中往往能推算出滚动行程是否足以显示整个标签，控件是否真的响应滑动却可能无从得知。提供布局树后，正常滚动控件上的误报减少了，部分模型却漏掉了仅凭截图就能检出的缺陷。在静态检测表现最好的模型上，交互带来的改进主要集中在两类错误上。检出不响应滑动的控件和排除自动滚动文字的误报，合计占错误净减少量的 88%。

Prior studies of mobile GUI testing have reported false alarms when tests mistake partially visible content in scrollable views for clipping defects. A natural way to avoid these reports is to consult the UI hierarchy, but a view marked as scrollable may still prevent users from reaching the end of a label. We investigate how accurately automated tests can detect text and icon clipping from screenshots and UI hierarchies and when they need to interact with the application. Drawing on an analysis of display issues in 35 open-source repositories on GitHub and a study of text visibility across screen sizes, we constructed an executable benchmark of 493 targets in 140 open-source mobile applications. We evaluated layout checks and multimodal models on this benchmark. The hierarchy often revealed whether a label lay within the scroll range. Yet a view that ignored swipes could expose exactly the same layout information as a working one. Providing the hierarchy reduced false alarms on working views, but some models then missed defects they had detected from screenshots alone. For the model with the highest static F1 score, unresponsive views and automatically scrolling labels accounted for 88% of the net reduction in errors from interaction.
