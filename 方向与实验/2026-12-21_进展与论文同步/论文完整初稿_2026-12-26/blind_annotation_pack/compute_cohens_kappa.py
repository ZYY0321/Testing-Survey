#!/usr/bin/env python3
"""Compute independent dual-rater agreement and Cohen's kappa for ISSTA 2027 Major 5."""
import csv, sys
from collections import Counter, defaultdict

def cohens_kappa(y1, y2):
    assert len(y1) == len(y2) and len(y1) > 0
    n = len(y1)
    po = sum(a == b for a, b in zip(y1, y2)) / n
    labels = sorted(set(y1) | set(y2))
    c1, c2 = Counter(y1), Counter(y2)
    pe = sum((c1[l]/n) * (c2[l]/n) for l in labels)
    k = (po - pe) / (1.0 - pe) if pe < 1.0 else 1.0
    return po, k

def load_labels(path):
    out = {}
    with open(path, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            lbl = r["rater_label (truncated/not_truncated/uncertain)"].strip().lower()
            if lbl in ("truncated", "not_truncated"):
                out[r["blind_id"]] = lbl
    return out

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 compute_cohens_kappa.py raterA.csv raterB.csv [DO_NOT_OPEN_ground_truth_key.csv]")
        sys.exit(1)
    rA, rB = load_labels(sys.argv[1]), load_labels(sys.argv[2])
    common = sorted(set(rA) & set(rB))
    po, k = cohens_kappa([rA[i] for i in common], [rB[i] for i in common])
    disagree = [i for i in common if rA[i] != rB[i]]
    print(f"Common rated items: {len(common)}")
    print(f"Raw agreement: {po*100:.2f}% ({len(common)-len(disagree)}/{len(common)})")
    print(f"Cohen's kappa: {k:.4f}")
    print(f"Disagreements ({len(disagree)}): {disagree[:20]}")
    if len(sys.argv) >= 4:
        gt = {r["blind_id"]: r for r in csv.DictReader(open(sys.argv[3], encoding="utf-8-sig"))}
        by_stratum = defaultdict(list)
        for i in common:
            for s in gt[i]["selection_strata"].split(";"):
                by_stratum[s].append((rA[i], rB[i], gt[i]["truth"]))
        print("\nPer-stratum agreement:")
        for s, vals in sorted(by_stratum.items()):
            po_s, k_s = cohens_kappa([v[0] for v in vals], [v[1] for v in vals])
            a_gt = sum(v[0]==v[2] for v in vals)/len(vals)*100
            b_gt = sum(v[1]==v[2] for v in vals)/len(vals)*100
            print(f"  {s:28s} (n={len(vals):3d}): raw={po_s*100:5.1f}%, kappa={k_s:6.3f}, RaterA_vs_GT={a_gt:5.1f}%, RaterB_vs_GT={b_gt:5.1f}%")
