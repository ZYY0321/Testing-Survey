# 01_paper — 最新论文稿件（PDF / Markdown / LaTeX 源码）

本目录保存当前单一权威版本的 ISSTA Research Paper（ACM `acmsmall` 匿名评审格式）中英文编译 PDF、逐段对齐的完整 Markdown 稿件、LaTeX 源码、参考文献与正式插图。

## 文件清单

| 文件 | 说明 |
|---|---|
| [ISSTA_English.pdf](ISSTA_English.pdf) | 英文正式编译稿（`acmsmall` 匿名格式） |
| [ISSTA_中文.pdf](ISSTA_中文.pdf) | 中文逐段对照编译稿 |
| [ISSTA_English.md](ISSTA_English.md) | 英文完整 Markdown 版（由 `E.tex` 逐段无损转换，便于阅读、检索与批注） |
| [ISSTA_中文.md](ISSTA_中文.md) | 中文完整 Markdown 版（由 `Z.tex` 逐段无损转换） |
| [E.tex](E.tex) / [Z.tex](Z.tex) | 中英文 LaTeX 源码（可直接上传 Overleaf 或本地编译） |
| [references.bib](references.bib) | 已核验 14 条 BibTeX 正式参考文献 |
| `figs/` | 论文正式插图：`toolbar.pdf`、`observed.pdf`、`bygroup.pdf`、`i2-41.png`、`i2-43.png` |

## 本地编译命令

```bash
# 英文版
tectonic -r 3 E.tex

# 中文版（需系统安装 CJK 字体，如 Songti SC / PingFang SC）
tectonic -r 3 Z.tex
```

## 与实验数据的对应关系

论文全部表格与统计数字均可由 [../02_experiments/scripts/recompute_all.py](../02_experiments/scripts/recompute_all.py) 与 [../02_experiments/data/verification_tables/](../02_experiments/data/verification_tables/)（31 张逐目标/逐表核验 CSV）直接核对。
