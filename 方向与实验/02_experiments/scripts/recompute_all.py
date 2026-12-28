#!/usr/bin/env python3
"""
Portable, zero-dependency verification script for all key quantitative tables
reported in the paper. Reads exclusively from relative `../data/`.
Usage:
    python3 方向与实验/02_experiments/scripts/recompute_all.py
"""
import csv
import json
import statistics
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def calc_metrics(tp, fp, tn, fn, n):
    p = tp / (tp + fp) * 100 if (tp + fp) else 0.0
    r = tp / (tp + fn) * 100 if (tp + fn) else 0.0
    f1 = 2 * p * r / (p + r) if (p + r) else 0.0
    spec = tn / (tn + fp) * 100 if (tn + fp) else 0.0
    acc = (tp + tn) / n * 100 if n else 0.0
    return dict(Acc=acc, P=p, R=r, Spec=spec, F1=f1)


def score_preds(items, strict=True):
    """items: list of (truth_is_pos: bool, pred_str: str)"""
    tp = fp = tn = fn = err = 0
    for is_pos, pred in items:
        if pred not in ("truncated", "not_truncated", "truncation", "not_truncation"):
            err += 1
            if strict:
                if is_pos:
                    fn += 1
                else:
                    fp += 1
            continue
        p_pos = pred in ("truncated", "truncation")
        if is_pos:
            if p_pos:
                tp += 1
            else:
                fn += 1
        else:
            if p_pos:
                fp += 1
            else:
                tn += 1
    m = calc_metrics(tp, fp, tn, fn, len(items))
    m.update(tp=tp, fp=fp, tn=tn, fn=fn, err=err, n=len(items))
    return m


def main():
    # 1. Unified N=493 benchmark (g2 + Exp A)
    cases = {
        r["key"]: r
        for r in csv.DictReader(open(DATA / "g2_493_cases.csv", encoding="utf-8-sig"))
        if r["included"] == "1"
    }
    pairs = list(csv.DictReader(open(DATA / "g2_20_pairs.csv", encoding="utf-8-sig")))
    print(f"=== 1. MAIN BENCHMARK (N={len(cases)}, pairs={len(pairs)}) ===")

    def pair_counts(pred_map):
        p20 = sum(
            1
            for pr in pairs
            if pred_map.get(pr["key_a"]) == cases[pr["key_a"]]["truth"]
            and pred_map.get(pr["key_b"]) == cases[pr["key_b"]]["truth"]
        )
        p5 = sum(
            1
            for pr in pairs
            if pr["same_input_including_tree"] == "True"
            and pred_map.get(pr["key_a"]) == cases[pr["key_a"]]["truth"]
            and pred_map.get(pr["key_b"]) == cases[pr["key_b"]]["truth"]
        )
        return p20, p5

    for label, col in [
        ("GPT-6.3-Astra Static (Codex)", "static_verdict"),
        ("GPT-6.3-Astra Dynamic (Emulator)", "dynamic_verdict"),
    ]:
        items = [(r["truth"] == "truncated", r[col]) for r in cases.values()]
        ms = score_preds(items, strict=True)
        mg = score_preds(items, strict=False)
        p20, p5 = pair_counts({k: r[col] for k, r in cases.items()})
        print(
            f"  {label:34s} | Strict F1={ms['F1']:6.2f}% (g2={mg['F1']:6.2f}%) "
            f"Acc={ms['Acc']:6.2f}% P={ms['P']:6.2f}% R={ms['R']:6.2f}% Spec={ms['Spec']:6.2f}% "
            f"| Pairs={p20}/20 (5id={p5}/5)"
        )

    for mname in ("gpt63_astra", "opus55", "opus56", "gemini4", "qwen4max", "qwen4_35b"):
        raw = json.loads((DATA / f"expA_unified493_{mname}.json").read_text())
        for arm in ("s1", "s3_noclip"):
            pmap = {k: raw[k][arm]["verdict"] for k in cases}
            ms = score_preds([(cases[k]["truth"] == "truncated", pmap[k]) for k in cases], strict=True)
            p20, p5 = pair_counts(pmap)
            print(
                f"  {mname:14s} {arm:10s} (REST) | F1={ms['F1']:6.2f}% Acc={ms['Acc']:6.2f}% "
                f"P={ms['P']:6.2f}% R={ms['R']:6.2f}% Spec={ms['Spec']:6.2f}% err={ms['err']} "
                f"| Pairs={p20}/20 (5id={p5}/5)"
            )

    # 2. Causal scrollable intervention (n=74)
    print("\n=== 2. SCROLLABLE ATTRIBUTE INTERVENTION (n=74) ===")
    with open(DATA / "verification_tables/属性汇总.csv", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            print(" ", dict(row))

    # 3. Dynamic 65-target subset
    print("\n=== 3. DYNAMIC DECOMPOSITION (n=65 scrollable/marquee subset) ===")
    p65 = json.loads((DATA / "expP_passive_replay_65.json").read_text())
    for m, d in p65["summary"].items():
        st = d["n65_static"]
        r1 = d["n65_passive_r1"]
        print(
            f"  {m:12s} | Static F1={st['F1']:6.2f}% (FP={st['FP']}, FN={st['FN']}, 5id={st['p5']}/5) "
            f"-> Passive R1 F1={r1['F1']:6.2f}% (FP={r1['FP']}, FN={r1['FN']}, 5id={r1['p5']}/5, lat={d['r1_mean_lat_s']:.2f}s)"
        )

    # 4. Cross-family emulator autonomous probe (n=18 / n=16)
    print("\n=== 4. EMULATOR CROSS-FAMILY AUTONOMOUS PROBE (n=18 / n=16) ===")
    expd = json.loads((DATA / "expD_emulator_cross_family.json").read_text())
    for m in ("opus55", "qwen4max"):
        keys = [k for k, v in expd.items() if m in v]
        ms = score_preds([(expd[k]["truth"] == "truncated", expd[k][m]["verdict"]) for k in keys], strict=True)
        print(
            f"  {m:10s} (n={len(keys):2d}) | Acc={ms['Acc']:6.2f}% F1={ms['F1']:6.2f}% "
            f"P={ms['P']:6.2f}% R={ms['R']:6.2f}% Spec={ms['Spec']:6.2f}% "
            f"(TP={ms['tp']} FP={ms['fp']} FN={ms['fn']} TN={ms['tn']})"
        )

    # 5. Unmodified Wild-30
    print("\n=== 5. UNMODIFIED WILD-30 (21 open-source repos, static only) ===")
    w30 = json.loads((DATA / "expW_wild30_unmodified.json").read_text())
    for k in ("S2_exact", "S2_plus_exact", "gpt63_astra_s3_noclip", "opus55_s3_noclip", "gemini4_s3_noclip", "qwen4max_s3_noclip", "qwen4_35b_s3_noclip"):
        s = w30["summary"][k]
        print(f"  {k:24s} | Acc={s['Acc']:6.2f}% F1={s['F1']:6.2f}% P={s['P']:6.2f}% R={s['R']:6.2f}% Spec={s['Spec']:6.2f}% (TP={s['TP']} FP={s['FP']} FN={s['FN']} TN={s['TN']})")

    # 6. 3-run stability
    print("\n=== 6. THREE-RUN STABILITY (Wild-30 & 20 pairs) ===")
    m10 = json.loads((DATA / "expM10_3run_stability.json").read_text())["summary"]
    for m, s in m10.items():
        print(f"  {m:12s} | Wild30 F1={s['wild30_f1_mean']:.2f}±{s['wild30_f1_sd']:.2f}% | 20p-S3={s['pair20_nc_runs']} | 5id={s['pair5_nc_runs']} | noOrigBounds={s['pair20_noob_runs']}")

    # 7. Physical Mate X5 n=37 live autonomous Q5
    print("\n=== 7. PHYSICAL MATE X5 (n=37) LIVE AUTONOMOUS AGENTS (Q5) ===")
    m37 = json.loads((DATA / "matex5_n37_live_q5_q6.json").read_text())
    ok37 = {k: v for k, v in m37.items() if v.get("env_status") == "ok"}
    for field in ("q5_gpt62", "q5_qwen4max", "q5_opus5"):
        ms = score_preds([(v["truth"] == "truncation", v[field]["verdict"]) for v in ok37.values()], strict=True)
        zfn = sum(
            1
            for v in ok37.values()
            if v["truth"] == "truncation" and v[field]["verdict"] != "truncation" and v[field]["actions_taken"] == 0
        )
        print(
            f"  {field:12s} (n={ms['n']}) | Acc={ms['Acc']:6.2f}% F1={ms['F1']:6.2f}% "
            f"P={ms['P']:6.2f}% R={ms['R']:6.2f}% Spec={ms['Spec']:6.2f}% "
            f"(TP={ms['tp']} FP={ms['fp']} FN={ms['fn']} TN={ms['tn']}, zero_act_FN={zfn}/{ms['fn']})"
        )


if __name__ == "__main__":
    main()
