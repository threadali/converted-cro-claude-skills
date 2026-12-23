#!/usr/bin/env python3
"""Read the result of an A/B test on a conversion rate.

Standard library only. Two sided z test on two proportions, a confidence
interval for the difference, and a sample ratio check.

Example
    python ab_significance.py --visitors-a 10480 --conversions-a 314 --visitors-b 10391 --conversions-b 372

    --split  share of traffic the control was meant to get (default 0.5)
    --alpha  false positive rate (default 0.05)
"""
import argparse
import math
import sys
from statistics import NormalDist


def analyse(va, ca, vb, cb, split=0.5, alpha=0.05):
    if min(va, vb) <= 0 or ca < 0 or cb < 0 or ca > va or cb > vb:
        raise ValueError("visitors must be above zero and conversions between zero and visitors")
    if not 0 < split < 1:
        raise ValueError("split must be between 0 and 1")
    pa, pb = ca / va, cb / vb
    diff = pb - pa
    pooled = (ca + cb) / (va + vb)
    se_pooled = math.sqrt(pooled * (1 - pooled) * (1 / va + 1 / vb))
    z = diff / se_pooled if se_pooled else 0.0
    p_value = 2 * (1 - NormalDist().cdf(abs(z)))
    se = math.sqrt(pa * (1 - pa) / va + pb * (1 - pb) / vb)
    zc = NormalDist().inv_cdf(1 - alpha / 2)
    low, high = diff - zc * se, diff + zc * se
    total = va + vb
    exp_a, exp_b = total * split, total * (1 - split)
    chi2 = (va - exp_a) ** 2 / exp_a + (vb - exp_b) ** 2 / exp_b
    srm_p = math.erfc(math.sqrt(chi2 / 2))  # chi square, one degree of freedom
    return {
        "rate_a": pa, "rate_b": pb, "diff": diff,
        "lift": (diff / pa) if pa else float("nan"),
        "z": z, "p_value": p_value, "ci_low": low, "ci_high": high,
        "srm_p": srm_p, "share_a": va / total,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description="Significance, confidence interval and sample ratio check for an A/B test.")
    ap.add_argument("--visitors-a", type=int, required=True)
    ap.add_argument("--conversions-a", type=int, required=True)
    ap.add_argument("--visitors-b", type=int, required=True)
    ap.add_argument("--conversions-b", type=int, required=True)
    ap.add_argument("--split", type=float, default=0.5)
    ap.add_argument("--alpha", type=float, default=0.05)
    a = ap.parse_args(argv)
    try:
        r = analyse(a.visitors_a, a.conversions_a, a.visitors_b, a.conversions_b, a.split, a.alpha)
    except ValueError as e:
        ap.error(str(e))
    conf = 1 - a.alpha
    print(f"Control A                  {a.conversions_a:,} of {a.visitors_a:,} = {r['rate_a']:.2%}")
    print(f"Variant B                  {a.conversions_b:,} of {a.visitors_b:,} = {r['rate_b']:.2%}")
    print(f"Relative lift              {r['lift']:+.1%}")
    print(f"Difference in points       {r['diff'] * 100:+.2f} ({conf:.0%} interval {r['ci_low'] * 100:+.2f} to {r['ci_high'] * 100:+.2f})")
    print(f"z score and p value        {r['z']:.2f} and {r['p_value']:.4f}")
    srm_bad = r["srm_p"] < 0.001
    print(f"Traffic split              {r['share_a']:.1%} to A, planned {a.split:.1%} (ratio check p {r['srm_p']:.4f})")
    if srm_bad:
        print("Verdict                    INVALID. The split is too far from the plan to be chance.")
        print("                           Find the cause before reading the result.")
    elif r["p_value"] < a.alpha and r["diff"] > 0:
        print(f"Verdict                    B is ahead at {conf:.0%} confidence. Ship only if the planned")
        print("                           sample was reached and the guardrail metrics held.")
    elif r["p_value"] < a.alpha:
        print(f"Verdict                    B is behind at {conf:.0%} confidence. Keep A.")
    else:
        print("Verdict                    No detectable difference. Read the interval. If it is wide,")
        print("                           the test was too small to tell.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
