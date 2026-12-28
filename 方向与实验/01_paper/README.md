# 01_paper — 最新论文稿件与 LaTeX 源码

本目录保存当前单一权威版本的 ISSTA Research Paper（ACM `acmsmall` 匿名评审格式）中英文稿件、LaTeX 源码、参考文献与全部正式插图。

## 文件清单

| 文件 | 说明 |
|---|---|
| `ISSTA_English.pdf` | 英文正式编译稿（`acmsmall` 匿名格式） |
| `ISSTA_中文.pdf` | 中文逐段对照编译稿 |
| `E.tex` | 英文 LaTeX 源码（可直接上传 Overleaf 或本地 `tectonic` / `xelatex` 编译） |
| `Z.tex` | 中文 LaTeX 源码 |
| `references.bib` | 已核验 BibTeX 参考文献库 |
| `figs/` | 论文正式插图：`toolbar.pdf`（首图，英文工具栏三态对比）、`observed.pdf`、`bygroup.pdf`、`i2-41.png`、`i2-43.png` |

## 本地编译命令

```bash
# 英文版
tectonic -r 3 E.tex

# 中文版（需系统安装 CJK 字体，如 PingFang SC / FandolSong）
tectonic -r 3 Z.tex
```

## 与实验数据的对应关系

论文所有表格与统计数字均可由 [../02_experiments/scripts/recompute_all.py](../02_experiments/scripts/recompute_all.py) 与 [../02_experiments/data/verification_tables/](../02_experiments/data/verification_tables/) 直接复算核对。
