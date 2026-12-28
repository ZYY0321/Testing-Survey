# 02_experiments — 原始实验数据、提示词与便携复算脚本

本目录包含论文全部实验的逐条原始记录（CSV / JSON）、冻结提示词原文、独立双人盲标包以及不依赖本机绝对路径的便携复算脚本。

## 一键全量复算

在仓库任意位置执行：

```bash
python3 方向与实验/02_experiments/scripts/recompute_all.py
```

脚本直接读取 `../data/` 下的原始文件，自动输出主基准（$N=493$）、属性干预（$n=74$）、动态四层拆解（$n=65$）、模拟器跨家族自主探针（$n=18/16$）、未修改野生集（$n=30$ 及 4 组修复前后配对）、3 次重复稳定性、物理 Mate X5 真机自主与回放（$n=37$）以及离线分层路由的精确混淆矩阵与指标。

## 数据文件索引与分母隔离规则

不同实验队列具有不同采集协议与覆盖范围，**严禁将不同分母直接相加或跨队列比较排名**：

| 数据文件 | 队列与分母 | 用途与说明 |
|---|---|---|
| `data/g2_493_cases.csv` | 主基准 $N=493$（140 应用，313 正 + 180 负） | GPT-6.3-Astra 静态（Codex）与模拟器动态全量逐例判定、动作序列、耗时与 Token |
| `data/g2_20_pairs.csv` | 20 对初态同图对照（40 目标，含 5 对同图同树） | 配对键与 `same_input_including_tree` 标记 |
| `data/expA_unified493_*.json` | 主基准 $N=493$（REST API） | GPT-6.3-Astra、Claude Opus-5.5/5.6、Gemini-4、Qwen4-Max、Qwen4-35B-A3B 的 `s1`、`s3_noclip` 与 20 对 `s3_noorigbounds` |
| `data/expC_causal_scrollable_74.json` | 滚动属性干预 $n=74$（18 ESB + 16 SVC + 20 SCB + 20 负） | 三模型 5 组报告设定（A/B 复用 444 次 REST 预测 + C/D/E 新增 666 次调用，对应正文 Table 6；原始日志中的 `F_oracle_budget` 臂因行程字段来自真值/算子预设而非端侧实测，正文已剔除不采信） |
| `data/expP_passive_replay_65.json` | 滚动/跑马灯子集 $n=65$（30 正 + 35 负） | 三模型单次被动回放 $R_1$ 与静态/自主同题对照（含全部 5 对同图同树） |
| `data/expD_emulator_cross_family.json` | 模拟器跨家族自主探针（Opus-5.5 $n=18$；Qwen4-Max $n=16$） | 同主基准反事实对切片上的跨家族实时自主轨迹（因模拟器磁盘达上限重置而提前结束，仅作探针） |
| `data/expW_wild30_unmodified.json` | 21 款未修改开源应用 $n=30$（19 正 + 11 负） | 含 4 组缺陷→修复配对 + 1 组仅裁背景对照（仅静态评测，无动态执行） |
| `data/expM10_3run_stability.json` | 3 次独立重复（660 次新增调用） | GPT-6.3-Astra、Opus-5.5、Qwen4-Max 在 Wild-30 与 20 对上的均值±标准差 |
| `data/matex5_n37_live_q5_q6.json` | 物理 Mate X5 真机 $n=37$（27 正 + 10 负，21 应用均见于主基准） | GPT-6.2、Qwen4-Max、Claude Opus-5 完整自主 `Q5` + `Q6` 固定框/节点追踪（44 尝试中 37 例 `env_status=="ok"`） |
| `data/matex5_n37_r0_r1_summary.json`、`matex5_n37_qwen4max_r0_r1.json`、`matex5_n37_controls.json` | 物理 Mate X5 真机 $n=37$ | 被动回放 $R_0 / R_1$ 与离线控制组（`R0+HINT`、`R1+postCrop`、8k 上限） |
| `data/empirical_47_commits.csv`、`dual_posture_37apps_matched.csv`、`dual_posture_92_screens.csv` | 实证研究与附录前瞻扫描 | 47 条开源提交证据索引、37 应用 366 对跨屏标签、92 屏无框扫描复核记录 |
| `data/verification_tables/*.csv` | 论文逐表核验快照 | `metrics.csv`、`device.csv`、`emulator.csv`、`emulator65.csv`、`paired.csv`、`strata.csv`、`timing.csv`、`属性汇总.csv`、`属性逐项.csv` |
| `prompts/` | 冻结提示词 | `prompts_verbatim.md` 与 `prompt_sha256.tsv` |
| `blind_annotation_pack/` | 独立双人盲标工具包 | 163 个高争议风险目标的盲标表、隔离真值钥匙与 `compute_cohens_kappa.py` |
