#!/usr/bin/env python3
"""
Standalone independent Python SciPy verification script for t-test-calculator.com (Engine v2.0.0).
Re-checks all sections of v2-scipy-parity-cases.json against live scipy.stats and verifies all 24 open CSV datasets parse cleanly.
"""
import csv
import json
import math
from pathlib import Path
import numpy as np
import scipy
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent


def assert_close(actual: float, expected: float, tol: float, label: str) -> None:
    if not math.isfinite(actual) or not math.isfinite(expected):
        raise AssertionError(f"{label}: non-finite value (actual={actual}, expected={expected})")
    diff = abs(actual - expected)
    scale = max(1.0, abs(expected))
    if diff > tol * scale:
        raise AssertionError(f"{label}: actual={actual} vs expected={expected} (diff={diff} > tol={tol})")


def verify_v2_parity() -> int:
    data = json.loads((ROOT / "benchmarks" / "v2-scipy-parity-cases.json").read_text(encoding="utf-8"))
    checks = 0

    mb = data["mandatoryBaseline"]
    r1 = stats.ttest_1samp(mb["oneSample"]["values"], mb["oneSample"]["mu0"])
    assert_close(float(r1.statistic), mb["oneSample"]["t"], 1e-12, "oneSample.t")
    assert_close(float(r1.pvalue), mb["oneSample"]["p"], 1e-12, "oneSample.p")
    checks += 2

    rp = stats.ttest_rel(mb["paired"]["a"], mb["paired"]["b"])
    assert_close(float(rp.statistic), mb["paired"]["t"], 1e-12, "paired.t")
    assert_close(float(rp.pvalue), mb["paired"]["p"], 1e-12, "paired.p")
    checks += 2

    rw = stats.ttest_ind(mb["welch"]["a"], mb["welch"]["b"], equal_var=False)
    assert_close(float(rw.statistic), mb["welch"]["t"], 1e-12, "welch.t")
    assert_close(float(rw.df), mb["welch"]["df"], 1e-12, "welch.df")
    assert_close(float(rw.pvalue), mb["welch"]["p"], 1e-12, "welch.p")
    checks += 3

    rs = stats.ttest_ind(mb["student"]["a"], mb["student"]["b"], equal_var=True)
    assert_close(float(rs.statistic), mb["student"]["t"], 1e-12, "student.t")
    assert_close(float(rs.pvalue), mb["student"]["p"], 1e-12, "student.p")
    checks += 2

    for c in data["ppfCases"]:
        assert_close(float(stats.t.ppf(c["p"], c["df"])), c["q"], 1e-12, f"t.ppf({c['p']}, {c['df']})")
        checks += 1

    for c in data["nctCases"]:
        assert_close(float(stats.nct.cdf(c["t"], c["df"], c["ncp"])), c["cdf"], 1e-10, f"nct.cdf({c['t']}, {c['df']}, {c['ncp']})")
        checks += 1

    for c in data["shapiroCases"]:
        w, p = stats.shapiro(np.array(c["values"], dtype=float))
        assert_close(float(w), c["W"], 1e-10, f"shapiro.W({c['name']})")
        assert_close(float(p), c["p"], 1e-7, f"shapiro.p({c['name']})")
        checks += 2

    bf = data["brownForsythe"]
    f_stat, p_val = stats.levene(bf["a"], bf["b"], center="median")
    assert_close(float(f_stat), bf["F"], 1e-12, "brownForsythe.F")
    assert_close(float(p_val), bf["p"], 1e-12, "brownForsythe.p")
    checks += 2

    mwe = data["mannWhitneyExact"]
    res_mwe = stats.mannwhitneyu(mwe["a"], mwe["b"], alternative="two-sided", method="exact")
    assert_close(float(res_mwe.statistic), mwe["u1"], 1e-12, "mannWhitneyExact.u1")
    assert_close(float(res_mwe.pvalue), mwe["p"], 1e-12, "mannWhitneyExact.p")
    checks += 2

    mwt = data["mannWhitneyTied"]
    res_mwt = stats.mannwhitneyu(mwt["a"], mwt["b"], alternative="two-sided", method="asymptotic")
    assert_close(float(res_mwt.statistic), mwt["u1"], 1e-12, "mannWhitneyTied.u1")
    assert_close(float(res_mwt.pvalue), mwt["p"], 1e-10, "mannWhitneyTied.p")
    checks += 2

    we = data["wilcoxonExact"]
    res_we = stats.wilcoxon(we["diffs"], alternative="two-sided", method="exact")
    assert_close(float(res_we.statistic), we["w"], 1e-12, "wilcoxonExact.w")
    assert_close(float(res_we.pvalue), we["p"], 1e-12, "wilcoxonExact.p")
    checks += 2

    wt = data["wilcoxonTied"]
    res_wt = stats.wilcoxon(wt["diffs"], alternative="two-sided", zero_method="wilcox", method="approx", correction=True)
    assert_close(float(res_wt.statistic), wt["w"], 1e-12, "wilcoxonTied.w")
    assert_close(float(res_wt.pvalue), wt["p"], 1e-10, "wilcoxonTied.p")
    checks += 2

    y = data["yuen20"]
    res_y = stats.ttest_ind(y["a"], y["b"], equal_var=False, trim=0.2)
    assert_close(float(res_y.statistic), y["t"], 1e-10, "yuen20.t")
    assert_close(float(res_y.pvalue), y["p"], 1e-10, "yuen20.p")
    checks += 2

    return checks


def verify_open_csvs() -> int:
    csv_files = sorted((ROOT / "datasets").rglob("*.csv"))
    if len(csv_files) < 36:
        raise AssertionError(f"Expected >= 36 open CSV datasets, found {len(csv_files)}")
    for path in csv_files:
        with path.open("r", encoding="utf-8", newline="") as f:
            rows = list(csv.reader(f))
        if len(rows) < 4:
            raise AssertionError(f"{path.name}: too few rows ({len(rows)})")
    return len(csv_files)


def main() -> None:
    parity_checks = verify_v2_parity()
    csv_count = verify_open_csvs()
    print(f"PASS: Verified {parity_checks} SciPy {scipy.__version__} benchmark assertions and {csv_count} open CSV datasets.")


if __name__ == "__main__":
    main()
