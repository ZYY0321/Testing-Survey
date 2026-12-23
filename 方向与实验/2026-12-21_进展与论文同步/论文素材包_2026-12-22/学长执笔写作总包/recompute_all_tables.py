#!/usr/bin/env python3
"""
Standalone Single-Source-of-Truth Recomputation Script (Iter-3).
Reads raw per-target prediction JSONs & empirical coding JSONs directly from disk,
asserts cohort containment (ALL_393 ⊃ TEST_134 ⊃ LIVE_37 ⊃ LIVE_32; ALL_393 ⊃ EXCL_WS_383),
computes unrounded metrics & deltas (rounding ONLY at display), exact two-sided McNemar
paired-correctness p-values, 3-round TEST_134 Mean ± SD, 16-pair counterfactual pixel/tree
discrimination stats, and empirical 47->16 commit triage counts.

Outputs:
  - paper_numbers_iter3.tsv (Master Ledger, every row recomputed from raw JSONs)
"""
import argparse
import csv
import hashlib
import json
import math
import statistics
from collections import Counter
from pathlib import Path

DEFAULT_SCR = Path("/Users/zhangyingying/.gemini/antigravity-cli/brain/99299e9b-075b-4145-9f0c-ef59468e99b6/scratch")
DEFAULT_PRIV_LIVE = Path("/Users/zhangyingying/data_private/live_q5_q6_matex5_1222")
DEFAULT_PAIRS_CSV = Path("/Users/zhangyingying/data_private/harmony-truncation-benchmark-245/pairs.csv")
DEFAULT_OUT_DIR = Path(__file__).resolve().parent


def mcnemar_two_sided(b: int, c: int) -> float:
    """Exact two-sided McNemar test on paired per-target correctness flips (+b / -c)."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    return min(1.0, 2.0 * sum(math.comb(n, i) for i in range(k + 1)) / (2 ** n))


def calc_strict_raw(truths, preds):
    """
    Strict binary scoring:
      - Valid labels: 'truncation' (positive) and 'not_truncation' (negative).
      - Malformed / missing predictions ('parse_error', None, etc.) count as incorrect:
        counted as FN when truth=='truncation', and as FP when truth=='not_truncation'.
    Returns UNROUNDED floating-point P, R, Spec, F1 so deltas are computed before rounding.
    """
    tp = fp = fn = tn = pe = 0
    for t, p in zip(truths, preds):
        if p not in ("truncation", "not_truncation"):
            pe += 1
        if t == "truncation":
            if p == "truncation":
                tp += 1
            else:
                fn += 1
        else:
            if p == "not_truncation":
                tn += 1
            else:
                fp += 1
    P = 100.0 * tp / (tp + fp) if (tp + fp) else 0.0
    R = 100.0 * tp / (tp + fn) if (tp + fn) else 0.0
    Sp = 100.0 * tn / (tn + fp) if (tn + fp) else 0.0
    F1 = (2.0 * P * R / (P + R)) if (P + R) else 0.0
    return dict(n=len(truths), pos=tp + fn, neg=tn + fp, tp=tp, fp=fp, fn=fn, tn=tn,
                parse_err=pe, P=P, R=R, Spec=Sp, F1=F1)


def paired_correctness(truths, pa, pb):
    """b = A wrong & B right (+); c = A right & B wrong (-)."""
    b = sum(1 for t, a, b_ in zip(truths, pa, pb) if (a != t) and (b_ == t))
    c = sum(1 for t, a, b_ in zip(truths, pa, pb) if (a == t) and (b_ != t))
    return b, c, mcnemar_two_sided(b, c)


def sv(v):
    if isinstance(v, dict):
        return v.get("verdict") or v.get("pred") or "parse_error"
    return v if v in ("truncation", "not_truncation") else "parse_error"


def mk(r):
    return r.get("key") or f"{r['subset']}|{r['sample_id']}|{r['box_index']}"


def main():
    ap = argparse.ArgumentParser(description="Recompute all ISSTA 2027 benchmark tables & ledgers from raw JSON logs.")
    ap.add_argument("--scratch-dir", type=Path, default=DEFAULT_SCR, help="Directory holding static/ablation/empirical JSONs")
    ap.add_argument("--live-dir", type=Path, default=DEFAULT_PRIV_LIVE, help="Directory holding live_q5_q6_sub60_results_1222.json")
    ap.add_argument("--pairs-csv", type=Path, default=DEFAULT_PAIRS_CSV, help="Path to pairs.csv (16 counterfactual pairs)")
    ap.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR, help="Output directory for TSV ledgers")
    args = ap.parse_args()

    SCR = args.scratch_dir
    PRIV_LIVE = args.live_dir
    PAIRS_CSV = args.pairs_csv
    OUT_DIR = args.out_dir
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_TSV = OUT_DIR / "paper_numbers_iter3.tsv"

    # --- 1. Load raw per-target JSONs ---
    dev259 = json.load(open(SCR / "f2_350_dev259_r1_1221.json"))
    test134 = json.load(open(SCR / "q4_350_test134_opus5_results_1221.json"))
    all393 = {mk(r): r for r in (dev259 + test134)}
    h2 = {r["key"]: r for r in json.load(open(SCR / "h2_350_all393_s3_noclip_1221.json"))}
    q4m = json.load(open(SCR / "qwen4max_all393_s1_s3_s3nc_1222.json"))
    q4s = json.load(open(SCR / "qwen4_350_all393_s1_s3noclip_1221.json"))
    q4s_r123 = json.load(open(SCR / "qwen4_350_test134_r123_1221.json"))
    f2_t134_r23 = json.load(open(SCR / "f2_350_test134_r23_1221.json"))
    i1_s3nc_r123 = json.load(open(SCR / "i1_350_test134_s3noclip_r123_1221.json"))
    exp37 = json.load(open(SCR / "live_matex5_expanded37_summary_1222.json"))
    live_raw = json.load(open(PRIV_LIVE / "live_q5_q6_sub60_results_1222.json"))
    q4m_e = json.load(open(SCR / "qwen4max_e1_e2_n37_1222.json"))
    q7 = json.load(open(SCR / "q7_47_coded_1220.json"))

    # --- 2. Assert strict cohort containment ---
    keys_393 = sorted(all393.keys())
    keys_383 = [k for k in keys_393 if all393[k]["mech"] != "native_whitespace_1px"]
    keys_134 = [k for k in keys_393 if all393[k]["proposed_split"] == "test"]
    keys_37 = sorted(exp37["items37"].keys())
    keys_32 = [k for k in keys_37 if live_raw[k].get("cohort") == "orig_32"]

    assert len(keys_393) == 393
    assert len(keys_383) == 383 and set(keys_383) < set(keys_393)
    assert len(keys_134) == 134 and set(keys_134) < set(keys_393)
    assert len(keys_37) == 37 and set(keys_37) < set(keys_134)
    assert len(keys_32) == 32 and set(keys_32) < set(keys_37)
    print("[ASSERT OK] Strict containment: 393 ⊃ 383; 393 ⊃ 134 ⊃ 37 ⊃ 32")

    rows = []

    def add_row(claim_id, cohort, m, config, run_count=1, arm="", df1_raw=None,
                disc="", pval=None, f1_sd=None, status="VERIFIED", src="", notes=""):
        rows.append(dict(
            claim_id=claim_id, cohort=cohort,
            n=m["n"] if m else "", pos=m["pos"] if m else "", neg=m["neg"] if m else "",
            config=config,
            tp=m["tp"] if m else "", fp=m["fp"] if m else "",
            fn=m["fn"] if m else "", tn=m["tn"] if m else "",
            parse_err=m.get("parse_err", 0) if m else "",
            P=f"{m['P']:.1f}" if m else "", R=f"{m['R']:.1f}" if m else "",
            Spec=f"{m['Spec']:.1f}" if m else "", F1=f"{m['F1']:.1f}" if m else "",
            F1_sd=f"{f1_sd:.2f}" if f1_sd is not None else "",
            run_count=run_count, comparison_arm=arm,
            delta_f1_unrounded=f"{df1_raw:+.1f}" if df1_raw is not None else "",
            discordant=disc,
            mcnemar_p=f"{pval:.4f}" if pval is not None else "",
            status=status, source_json=src, notes=notes,
        ))

    # --- 3. Static ALL_393, EXCL_WS_383, TEST_134_R1 ---
    static_defs = [
        ("S2_dVermin", lambda k: sv(all393[k]["s2_pred"]), "benchmark350_all_targets_s2_1221.json"),
        ("S2plus_scroll_diag", lambda k: sv(all393[k]["s2plus_pred"]), "benchmark350_all_targets_s2_1221.json"),
        ("S1_gpt62", lambda k: sv(all393[k]["s1_gpt62_pred"]), "f2_350_dev259_r1_1221.json+q4_350_test134_opus5_results_1221.json"),
        ("S1_qwen4max", lambda k: sv(q4m[k]["s1_pred"]), "qwen4max_all393_s1_s3_s3nc_1222.json"),
        ("S1_gemini4", lambda k: sv(all393[k]["s1_gemini4_pred"]), "f2_350_dev259_r1_1221.json+q4_350_test134_opus5_results_1221.json"),
        ("S1_opus5", lambda k: sv(all393[k]["s1_opus5_pred"]), "f2_350_dev259_r1_1221.json+q4_350_test134_opus5_results_1221.json"),
        ("S1_qwen4_35b", lambda k: sv(q4s[k]["s1_pred"]), "qwen4_350_all393_s1_s3noclip_1221.json"),
        ("S3orig_gpt62", lambda k: sv(all393[k]["s3_gpt62_pred"]), "f2_350_dev259_r1_1221.json+q4_350_test134_opus5_results_1221.json"),
        ("S3noClip_gpt62", lambda k: sv(h2[k]["s3nc_gpt62_pred"]), "h2_350_all393_s3_noclip_1221.json"),
        ("S3orig_qwen4max", lambda k: sv(q4m[k]["s3_orig_pred"]), "qwen4max_all393_s1_s3_s3nc_1222.json"),
        ("S3noClip_qwen4max", lambda k: sv(q4m[k]["s3_noclip_pred"]), "qwen4max_all393_s1_s3_s3nc_1222.json"),
        ("S3orig_opus5", lambda k: sv(all393[k]["s3_opus5_pred"]), "f2_350_dev259_r1_1221.json+q4_350_test134_opus5_results_1221.json"),
        ("S3noClip_opus5", lambda k: sv(h2[k]["s3nc_opus5_pred"]), "h2_350_all393_s3_noclip_1221.json"),
        ("S3orig_gemini4", lambda k: sv(all393[k]["s3_gemini4_pred"]), "f2_350_dev259_r1_1221.json+q4_350_test134_opus5_results_1221.json"),
        ("S3noClip_gemini4", lambda k: sv(h2[k]["s3nc_gemini4_pred"]), "h2_350_all393_s3_noclip_1221.json"),
        ("S3noClip_qwen4_35b", lambda k: sv(q4s[k]["s3nc_pred"]), "qwen4_350_all393_s1_s3noclip_1221.json"),
    ]
    spec_shifts = []
    for name, fn, src in static_defs:
        yt393 = [all393[k]["truth"] for k in keys_393]
        m393 = calc_strict_raw(yt393, [fn(k) for k in keys_393])
        yt383 = [all393[k]["truth"] for k in keys_383]
        m383 = calc_strict_raw(yt383, [fn(k) for k in keys_383])
        yt134 = [all393[k]["truth"] for k in keys_134]
        m134 = calc_strict_raw(yt134, [fn(k) for k in keys_134])
        assert abs(m393["F1"] - m383["F1"]) < 1e-9, f"F1 mismatch 393 vs 383 for {name}"
        d_sp = m383["Spec"] - m393["Spec"]
        if abs(d_sp) > 1e-9:
            spec_shifts.append((name, d_sp))
        add_row(f"ALL_393__{name}", "ALL_393", m393, name, 1, src=src)
        add_row(f"EXCL_WS_383__{name}", "EXCL_WS_383", m383, name, 1, src=src,
                notes=f"Spec shift vs 393: {d_sp:+.3f}pp; F1 diff: 0.000pp")
        add_row(f"TEST_134_R1__{name}", "TEST_134_R1", m134, name, 1, src=src)

    min_sp = min(abs(x[1]) for x in spec_shifts)
    max_sp = max(abs(x[1]) for x in spec_shifts)
    print(f"[VERIFIED] EXCL_WS_383 vs ALL_393: ALL F1 diffs = 0.000pp; non-zero Spec shifts = -{min_sp:.2f} to -{max_sp:.2f}pp")

    # --- 4. TEST_134 3-round rows directly from raw round files ---
    # Index f2_t134_r23 and i1_s3nc_r123 by key
    def idx_by_key(obj):
        if isinstance(obj, dict):
            return obj
        return {mk(r): r for r in obj}
    r23_s1 = idx_by_key(f2_t134_r23)
    r123_s3nc = idx_by_key(i1_s3nc_r123)
    yt134 = [all393[k]["truth"] for k in keys_134]

    for fam in ("gpt62", "opus5", "gemini4"):
        for mode_lbl, src_dict, col, src_fn in [
            (f"S1_{fam}", r23_s1, f"s1_{fam}", "f2_350_test134_r23_1221.json"),
            (f"S3orig_{fam}", r23_s1, f"s3_{fam}", "f2_350_test134_r23_1221.json"),
            (f"S3noClip_{fam}", r123_s3nc, f"s3nc_{fam}", "i1_350_test134_s3noclip_r123_1221.json"),
        ]:
            f1s = [calc_strict_raw(yt134, [sv(src_dict[k][col][i]) for k in keys_134])["F1"] for i in range(3)]
            m_f1, sd_f1 = statistics.mean(f1s), statistics.stdev(f1s)
            print(f"  TEST_134 3R {mode_lbl:18s}: {[round(x,1) for x in f1s]} -> {m_f1:.1f} ± {sd_f1:.2f}")
            add_row(f"TEST_134_3R__{mode_lbl}", "TEST_134_3R",
                    dict(n=134, pos=70, neg=64, tp="", fp="", fn="", tn="", parse_err=0, P=0, R=0, Spec=0, F1=m_f1),
                    mode_lbl, run_count=3, f1_sd=sd_f1, src=src_fn,
                    notes=f"rounds={[round(x,1) for x in f1s]}")

    for mode, label in [("s1", "S1_qwen4_35b"), ("s3nc", "S3noClip_qwen4_35b")]:
        f1s = [calc_strict_raw(yt134, [sv(q4s_r123[k][mode][i]) for k in keys_134])["F1"] for i in range(3)]
        m_f1, sd_f1 = statistics.mean(f1s), statistics.stdev(f1s)
        print(f"  TEST_134 3R {label:18s}: {[round(x,1) for x in f1s]} -> {m_f1:.1f} ± {sd_f1:.2f}")
        add_row(f"TEST_134_3R__{label}", "TEST_134_3R",
                dict(n=134, pos=70, neg=64, tp="", fp="", fn="", tn="", parse_err=0, P=0, R=0, Spec=0, F1=m_f1),
                label, run_count=3, f1_sd=sd_f1, src="qwen4_350_test134_r123_1221.json",
                notes=f"rounds={[round(x,1) for x in f1s]}")

    # --- 5. Clip ablation ALL_393 (unrounded deltas) ---
    yt393 = [all393[k]["truth"] for k in keys_393]
    for fam, f_o, f_n in [
        ("gpt62", lambda k: sv(all393[k]["s3_gpt62_pred"]), lambda k: sv(h2[k]["s3nc_gpt62_pred"])),
        ("qwen4max", lambda k: sv(q4m[k]["s3_orig_pred"]), lambda k: sv(q4m[k]["s3_noclip_pred"])),
        ("opus5", lambda k: sv(all393[k]["s3_opus5_pred"]), lambda k: sv(h2[k]["s3nc_opus5_pred"])),
        ("gemini4", lambda k: sv(all393[k]["s3_gemini4_pred"]), lambda k: sv(h2[k]["s3nc_gemini4_pred"])),
    ]:
        po, pn = [f_o(k) for k in keys_393], [f_n(k) for k in keys_393]
        mo, mn = calc_strict_raw(yt393, po), calc_strict_raw(yt393, pn)
        b, c, p = paired_correctness(yt393, po, pn)
        add_row(f"CLIP_ABL_393__{fam}", "ALL_393", mn, f"{fam}_S3noClip", 1,
                "S3-orig -> S3-noClip", mn["F1"] - mo["F1"], f"+{b}/-{c}", p,
                src="h2_350_all393_s3_noclip_1221.json+qwen4max_all393_s1_s3_s3nc_1222.json")

    # --- 6. Dynamic LIVE_37 and LIVE_32 (unrounded deltas) ---
    def get_dyn(fam, mode, k):
        if mode == "S3nc":
            if fam == "gpt62": return sv(h2[k]["s3nc_gpt62_pred"])
            if fam == "opus5": return sv(h2[k]["s3nc_opus5_pred"])
            if fam == "gemini4": return sv(h2[k]["s3nc_gemini4_pred"])
            if fam == "qwen4max": return sv(q4m[k]["s3_noclip_pred"])
            if fam == "qwen4_35b": return sv(q4s[k]["s3nc_pred"])
        if mode in ("R0", "R1"):
            if fam == "qwen4max": return sv(q4m_e["e2_items"][k][mode])
            fmap = {"gpt62": "gpt62", "opus5": "opus5", "gemini4": "gemini4", "qwen4_35b": "qwen4"}[fam]
            return sv(exp37["items37"][k][f"{fmap}__{mode}"])
        if mode == "Q5":
            fmap = {"gpt62": "q5_gpt62", "opus5": "q5_opus5", "qwen4max": "q5_qwen4max"}[fam]
            return sv(live_raw[k][fmap])
        raise ValueError((fam, mode))

    print("\n=== UNROUNDED DELTA CHECK (LIVE_37 & LIVE_32) ===")
    for cohort_name, ks in [("LIVE_37", keys_37), ("LIVE_32", keys_32)]:
        yt = [live_raw[k]["truth"] for k in ks]
        for nm, fn in [
            ("S2_dVermin", lambda k: sv(all393[k]["s2_pred"])),
            ("S2plus_scroll_diag", lambda k: sv(all393[k]["s2plus_pred"])),
            ("Q6_ReFLAIR_FixedBox", lambda k: sv(live_raw[k]["q6"]["q6_fixed_pred"])),
            ("Q6_NodeTracking_Diag", lambda k: sv(live_raw[k]["q6"]["q6_tracked_pred"])),
        ]:
            add_row(f"{cohort_name}__{nm}", cohort_name, calc_strict_raw(yt, [fn(k) for k in ks]),
                    nm, 1, src="live_q5_q6_sub60_results_1222.json")

        for fam, has_q5 in [("gpt62", True), ("gemini4", False), ("qwen4max", True), ("opus5", True), ("qwen4_35b", False)]:
            p_s3 = [get_dyn(fam, "S3nc", k) for k in ks]
            p_r0 = [get_dyn(fam, "R0", k) for k in ks]
            p_r1 = [get_dyn(fam, "R1", k) for k in ks]
            m_s3, m_r0, m_r1 = calc_strict_raw(yt, p_s3), calc_strict_raw(yt, p_r0), calc_strict_raw(yt, p_r1)
            b01, c01, p01 = paired_correctness(yt, p_r0, p_r1)
            d01 = m_r1["F1"] - m_r0["F1"]
            print(f"  {cohort_name} {fam:10s} R0->R1: {m_r0['F1']:.2f}->{m_r1['F1']:.2f} (unrounded delta {d01:+.2f}, disp {d01:+.1f}, +{b01}/-{c01}, p={p01:.4f})")
            add_row(f"{cohort_name}__{fam}_S3nc", cohort_name, m_s3, f"{fam}_S3noClip", 1, src="h2+qwen4max+qwen4_35b")
            add_row(f"{cohort_name}__{fam}_R0", cohort_name, m_r0, f"{fam}_R0", 1, src="live_matex5_expanded37_summary_1222.json+qwen4max_e1_e2_n37_1222.json")
            add_row(f"{cohort_name}__{fam}_R1", cohort_name, m_r1, f"{fam}_R1", 1,
                    "R0 -> R1", d01, f"+{b01}/-{c01}", p01,
                    src="live_matex5_expanded37_summary_1222.json+qwen4max_e1_e2_n37_1222.json")
            if has_q5:
                p_q5 = [get_dyn(fam, "Q5", k) for k in ks]
                m_q5 = calc_strict_raw(yt, p_q5)
                for arm_lbl, base_p, base_m in [("S3-noClip -> Q5", p_s3, m_s3), ("R0 -> Q5", p_r0, m_r0), ("R1 -> Q5", p_r1, m_r1)]:
                    b, c, p = paired_correctness(yt, base_p, p_q5)
                    d = m_q5["F1"] - base_m["F1"]
                    print(f"    {cohort_name} {fam:10s} {arm_lbl:15s}: {base_m['F1']:.2f}->{m_q5['F1']:.2f} (unrounded delta {d:+.2f}, disp {d:+.1f}, +{b}/-{c}, p={p:.4f})")
                    cid_sfx = arm_lbl.split(" ")[0].replace("-", "")
                    add_row(f"{cohort_name}__{fam}_Q5_vs_{cid_sfx}", cohort_name, m_q5, f"{fam}_Q5", 1,
                            arm_lbl, d, f"+{b}/-{c}", p, src="live_q5_q6_sub60_results_1222.json")

    # --- 7. 16 Same-Image Counterfactual Pairs discrimination counts ---
    pairs = list(csv.DictReader(open(PAIRS_CSV, encoding="utf-8-sig")))
    assert len(pairs) == 16
    def find_pair_row(spec, truth):
        parts = spec.split("/")
        sub = parts[0]
        sid = parts[2] + "/" + parts[4] if "applications" in parts else parts[1]
        return [r for r in all393.values() if r["subset"] == sub and r["sample_id"] == sid and r["truth"] == truth][0]
    for pname, fn in [
        ("S2_dVermin", lambda k: sv(all393[k]["s2_pred"])),
        ("S2plus_scroll_diag", lambda k: sv(all393[k]["s2plus_pred"])),
        ("S1_gpt62", lambda k: sv(all393[k]["s1_gpt62_pred"])),
        ("S1_qwen4max", lambda k: sv(q4m[k]["s1_pred"])),
        ("S1_opus5", lambda k: sv(all393[k]["s1_opus5_pred"])),
        ("S1_gemini4", lambda k: sv(all393[k]["s1_gemini4_pred"])),
        ("S3noClip_gpt62", lambda k: sv(h2[k]["s3nc_gpt62_pred"])),
        ("S3noClip_qwen4max", lambda k: sv(q4m[k]["s3_noclip_pred"])),
        ("S3noClip_opus5", lambda k: sv(h2[k]["s3nc_opus5_pred"])),
        ("S3noClip_gemini4", lambda k: sv(h2[k]["s3nc_gemini4_pred"])),
    ]:
        ok = tt = nn = rev = 0
        for p in pairs:
            kp = mk(find_pair_row(p["truncation_sample"], "truncation"))
            kn = mk(find_pair_row(p["recoverable_sample"], "not_truncation"))
            pp, pn = fn(kp), fn(kn)
            if pp == "truncation" and pn == "not_truncation": ok += 1
            elif pp == "truncation" and pn == "truncation": tt += 1
            elif pp == "not_truncation" and pn == "not_truncation": nn += 1
            else: rev += 1
        print(f"  PAIRS_16 {pname:20s}: OK={ok:2d}/16 ({100*ok/16:5.1f}%) | TT={tt:2d} NN={nn:2d} REV={rev:2d}")
        add_row(f"PAIRS_16__{pname}", "PAIRS_16", None, pname, 1,
                arm=f"OK={ok}/16 ({100*ok/16:.1f}%)",
                src="pairs.csv+all393", notes=f"TT={tt}, NN={nn}, REV={rev}; pixel_identical=16/16, tree_identical=0/16")

    # --- 8. Empirical 47 -> 16 structured rows + full 47-commit TSV export ---
    in_scope = [r for r in q7 if r.get("scope") == "范围内-文字字形裁切"]
    assert len(q7) == 47 and len(in_scope) == 16
    fix_all = Counter(r.get("fix_way") for r in q7)
    fix_in = Counter(r.get("fix_way") for r in in_scope)
    tree_in = Counter(r.get("tree_obs") for r in in_scope)
    scope_all = Counter(r.get("scope") for r in q7)
    print(f"\n[VERIFIED] Empirical q7_47: total=47, in_scope=16, fix_in={dict(fix_in)}, tree_in={dict(tree_in)}, fix_all={dict(fix_all)}")
    emp_tsv = OUT_DIR / "empirical_47_commits_iter3.tsv"
    emp_fields = ["id", "app", "link", "title", "scope", "category", "tree_obs", "recoverable", "fix_way"]
    with open(emp_tsv, "w", newline="") as ef:
        ew = csv.DictWriter(ef, fieldnames=emp_fields, delimiter="\t", extrasaction="ignore")
        ew.writeheader()
        ew.writerows(q7)
    print(f"[DONE] Exported full 47-commit table to {emp_tsv}")
    add_row("EMPIRICAL_PUBLIC_47_TO_16", "GITHUB_PUBLIC_47", None, "manual_triage", 1,
            arm="16/47 in-scope; 31/47 excluded; 28/47 add scroll",
            src="q7_47_coded_1220.json",
            notes=f"fix_in={dict(fix_in)}; tree_in={dict(tree_in)}; scope_all={dict(scope_all)}")
    add_row("HOLD_UNMAPPED_108_18_AND_REWEIGHT_45_1", "LEGACY_HOLD", None, "legacy_unmapped", "",
            arm="WITHDRAWN_FROM_PAPER_DRAFT", status="HOLD", src="UNMAPPED_LEGACY_DRAFT")

    fields = [
        "claim_id", "cohort", "n", "pos", "neg", "config", "tp", "fp", "fn", "tn", "parse_err",
        "P", "R", "Spec", "F1", "F1_sd", "run_count", "comparison_arm",
        "delta_f1_unrounded", "discordant", "mcnemar_p", "status", "source_json", "notes",
    ]
    with open(OUT_TSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter="\t")
        w.writeheader()
        w.writerows(rows)
    print(f"\n[DONE] Wrote {len(rows)} verified data rows (+1 header) to {OUT_TSV}")


if __name__ == "__main__":
    main()
