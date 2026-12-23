#!/usr/bin/env python3
"""Sample size and run time for an A/B test on a conversion rate.

Standard library only. Two sided test on two proportions.

Example
    python sample_size.py --baseline 0.03 --mde 0.20 --daily-visitors 1500

    --baseline        current conversion rate as a fraction (0.03 means 3 percent)
    --mde             smallest lift worth detecting, relative (0.20 means 3.0 to 3.6 percent)
    --daily-visitors  visitors per day entering the test, all variants together (optional)
    --variants        number of versions including the control (default 2)
    --alpha           false positive rate (default 0.05)
    --power           chance of detecting a real lift of the chosen size (default 0.80)
"""
import argparse
import math
import sys
from statistics import NormalDist


def per_variant(baseline, mde, alpha=0.05, power=0.80, comparisons=1):
    """Visitors needed in each variant."""
    p1 = baseline
    p2 = baseline * (1 + mde)
    if not 0 < p1 < 1 or not 0 < p2 < 1:
        raise ValueError("baseline and baseline * (1 + mde) must both be between 0 and 1")
    if mde == 0:
        raise ValueError("mde cannot be zero")
    alpha = alpha / comparisons  # Bonferroni correction when several variants face one control
    z_a = NormalDist().inv_cdf(1 - alpha / 2)
    z_b = NormalDist().inv_cdf(power)
    p_bar = (p1 + p2) / 2
    top = z_a * math.sqrt(2 * p_bar * (1 - p_bar)) + z_b * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))
    return math.ceil(top ** 2 / (p2 - p1) ** 2)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Sample size and run time for an A/B test.")
    ap.add_argument("--baseline", type=float, required=True)
    ap.add_argument("--mde", type=float, required=True)
    ap.add_argument("--daily-visitors", type=float, default=None)
    ap.add_argument("--variants", type=int, default=2)
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--power", type=float, default=0.80)
    a = ap.parse_args(argv)
    if a.variants < 2:
        ap.error("--variants must be 2 or more")
    try:
        n = per_variant(a.baseline, a.mde, a.alpha, a.power, comparisons=a.variants - 1)
    except ValueError as e:
        ap.error(str(e))
    total = n * a.variants
    target = a.baseline * (1 + a.mde)
    print(f"Baseline conversion rate   {a.baseline:.2%}")
    print(f"Rate the test can detect   {target:.2%} (relative change {a.mde:+.0%})")
    print(f"Confidence and power       {1 - a.alpha:.0%} and {a.power:.0%}")
    print(f"Visitors per variant       {n:,}")
    print(f"Visitors in total          {total:,} across {a.variants} variants")
    if a.daily_visitors:
        days = math.ceil(total / a.daily_visitors)
        weeks = max(2, math.ceil(days / 7))
        print(f"Days of traffic needed     {days:,}")
        print(f"Planned run time           {weeks} full weeks")
        if weeks > 8:
            print("Verdict                    Too long. Test a bolder change, a higher traffic page,")
            print("                           or ship the fix and compare before and after.")
        else:
            print("Verdict                    Feasible. Fix the end date now and do not stop early.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
