# t-test-calculator.com — Open Numerical Validation Suite & Teaching Datasets

[![Verify SciPy Benchmarks](https://github.com/rohan19952009/t-test-calculator-validation/actions/workflows/verify-benchmarks.yml/badge.svg)](https://github.com/rohan19952009/t-test-calculator-validation/actions/workflows/verify-benchmarks.yml)

Independent Python SciPy numerical validation vectors, reproducible 10,000-trial Welch vs. Student Monte Carlo study outputs, 24 open synthetic CSV teaching datasets, and an ad-free 2-page printable classroom formula sheet backing **[t-test-calculator.com](https://t-test-calculator.com/)**.

## Quick Links
- **Live Browser-Local Calculator:** https://t-test-calculator.com/
- **Open Numerical Validation Ledger:** https://t-test-calculator.com/methodology
- **18 Build-Time-Verified Worked Example Labs:** https://t-test-calculator.com/examples
- **Open Teaching CSV Datasets Hub:** https://t-test-calculator.com/open-teaching-datasets
- **Free 2-Page Printable Cheat Sheet (PDF):** https://t-test-calculator.com/t-test-cheat-sheet
- **10,000-Trial Welch vs. Student Software Defaults Study:** https://t-test-calculator.com/studies/welch-vs-student-software-defaults

## Repository Contents

| Path | Description | License |
|---|---|---|
| `benchmarks/T-Test-Reference-Cases.json` | Core one-sample, Welch, Student pooled, paired, and boundary reference vectors | MIT |
| `benchmarks/v2-scipy-parity-cases.json` | Engine v2.0 SciPy 1.18.1 parity suite (Non-Central *t* AS 243, Royston AS R94 Shapiro–Wilk, Brown–Forsythe, exact small-*n* Mann–Whitney U & Wilcoxon Signed-Rank, Yuen 20% trimmed *t*, TOST) | MIT |
| `benchmarks/software-parity-study.generated.json` | Reproducible 10,000-trial SciPy Monte Carlo audit comparing Welch, Student pooled, and Levene two-stage gating | MIT |
| `benchmarks/validation-metrics.generated.json` | CI-synchronized test & SciPy validation summary from Release `v2.0.0` | MIT |
| `datasets/worked-examples/*.csv` | 18 original synthetic teaching datasets across medicine, psychology, business/A/B testing, engineering, biology, pharmacology (TOST), and economics | CC0 1.0 |
| `datasets/core/*.csv` | 6 SciPy-verified benchmark classroom CSV datasets | CC0 1.0 |
| `handouts/t-test-formula-and-decision-cheat-sheet.pdf` | Ad-free 2-page print-ready Formula, Decision & APA 7th PDF handout | CC BY 4.0 |
| `scripts/verify_benchmarks.py` | Standalone Python SciPy script independently verifying all JSON reference vectors & CSV integrity | MIT |

## Reproduce Independently in 30 Seconds

```bash
python -m pip install numpy scipy
python scripts/verify_benchmarks.py
```

## Privacy & Zero-Upload Guarantee
All calculations on [t-test-calculator.com](https://t-test-calculator.com/) execute 100% locally in your web browser (including the 10,000-resample BCa bootstrap Web Worker). Zero user observations or CSV files are transmitted to external servers.

## Citation
If you use these open datasets, validation vectors, or classroom handouts in a syllabus, LibGuide, or paper, see [`CITATION.cff`](./CITATION.cff) or cite:

> T-Test Calculator. (2026). *Open Numerical Validation Suite & Teaching Datasets (Engine v2.0.0)*. https://t-test-calculator.com/methodology
