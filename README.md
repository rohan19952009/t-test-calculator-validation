# t-test-calculator.com — Open Numerical Validation Suite, 36 CC0 Teaching Datasets & Remote MCP Server

[![Verify SciPy Benchmarks](https://github.com/rohan19952009/t-test-calculator-validation/actions/workflows/verify-benchmarks.yml/badge.svg)](https://github.com/rohan19952009/t-test-calculator-validation/actions/workflows/verify-benchmarks.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25387023.svg)](https://doi.org/10.5281/zenodo.25387023)

Independent Python SciPy 1.18.1 numerical validation vectors, reproducible 10,000-trial Welch vs. Student Monte Carlo study outputs, **36 open CC0 synthetic CSV teaching datasets** (`30` worked-example labs + `6` core benchmark CSVs), an ad-free 2-page printable classroom formula handout, and connection guides for the **public Remote MCP Server** backing **[t-test-calculator.com](https://t-test-calculator.com/)**.

## Quick Links
- **Live Browser-Local Calculator (196 Verified Pages):** https://t-test-calculator.com/
- **Public Remote MCP Server (Streamable HTTP, Zero Auth):** https://mcp.t-test-calculator.com/ (`https://mcp.t-test-calculator.com/mcp`)
- **MCP Server Discovery Card:** https://t-test-calculator.com/.well-known/mcp/server-card.json
- **Full LLM / Agent Reference Compendium (Markdown):** https://t-test-calculator.com/llms-full.txt (plus `Accept: text/markdown` edge negotiation on every route)
- **Open Numerical Validation Ledger:** https://t-test-calculator.com/methodology
- **Effect Size Benchmarks Hub (Cohen's *d* `0.10`–`2.00`):** https://t-test-calculator.com/effect-size
- **28 Degrees-of-Freedom T-Critical Benchmarks:** https://t-test-calculator.com/t-critical-value
- **18 P-Value from *t* & 18 Non-Central Power Blueprints:** https://t-test-calculator.com/p-value · https://t-test-calculator.com/sample-size
- **30 Build-Time-Verified Worked Example Labs:** https://t-test-calculator.com/examples
- **Open Teaching CSV Datasets Hub:** https://t-test-calculator.com/open-teaching-datasets
- **Free 2-Page Printable Cheat Sheet (PDF):** https://t-test-calculator.com/resources
- **10,000-Trial Welch vs. Student Software Defaults Study:** https://t-test-calculator.com/studies/welch-vs-student-software-defaults

## Public Remote MCP Server (Antigravity, Claude, Cursor, VS Code)

Connect any MCP-compatible IDE or AI assistant directly to our stateless, privacy-first Cloudflare Edge endpoint (`https://mcp.t-test-calculator.com/mcp`) — includes `run_t_test`, `calculate_power_and_sample_size`, `lookup_t_distribution`, and the interactive SEP-1865 MCP App (`open_t_test_calculator`):

```json
{
  "mcpServers": {
    "t-test-calculator": {
      "type": "http",
      "url": "https://mcp.t-test-calculator.com/mcp"
    }
  }
}
```

## Repository Contents

| Path | Description | License |
|---|---|---|
| `benchmarks/T-Test-Reference-Cases.json` | Core one-sample, Welch, Student pooled, paired, and boundary reference vectors | MIT |
| `benchmarks/v2-scipy-parity-cases.json` | Engine v2.0 SciPy 1.18.1 parity suite (Non-Central *t* AS 243, Royston AS R94 Shapiro–Wilk, Brown–Forsythe, exact small-*n* Mann–Whitney U & Wilcoxon Signed-Rank, Yuen 20% trimmed *t*, TOST) | MIT |
| `benchmarks/software-parity-study.generated.json` | Reproducible 10,000-trial SciPy Monte Carlo audit comparing Welch, Student pooled, and Levene two-stage gating | MIT |
| `benchmarks/validation-metrics.generated.json` | CI-synchronized test & SciPy validation summary (`137/137` Vitest tests, `1,432` randomized SciPy checks) | MIT |
| `datasets/worked-examples/*.csv` | **30 original synthetic teaching datasets** across medicine, biostatistics, nursing, psychology, sociology, business/A/B testing, SaaS, retail, civil & mechanical engineering, supply chain, food science, kinesiology, machine learning, biology, pharmacology (TOST), and economics | CC0 1.0 |
| `datasets/core/*.csv` | **6 SciPy-verified benchmark classroom CSV datasets** | CC0 1.0 |
| `handouts/t-test-formula-and-decision-cheat-sheet.pdf` | Ad-free 2-page print-ready Formula, Decision & APA 7th PDF handout | CC BY 4.0 |
| `scripts/verify_benchmarks.py` | Standalone Python SciPy script independently verifying all JSON reference vectors & all 36 CSV datasets | MIT |

## Reproduce Independently in 30 Seconds

```bash
python -m pip install numpy scipy
python scripts/verify_benchmarks.py
```

## Privacy & Zero-Upload Guarantee
All calculations on [t-test-calculator.com](https://t-test-calculator.com/) execute 100% locally in your web browser (including the 10,000-resample BCa bootstrap Web Worker). The public Remote MCP endpoint (`https://mcp.t-test-calculator.com/mcp`) runs 100% stateless in memory on Cloudflare Edge and never logs or stores user datasets.

## Citation
If you use these open datasets, validation vectors, classroom handouts, or Remote MCP tools in a syllabus, LibGuide, or paper, see [`CITATION.cff`](./CITATION.cff) or cite the permanent CERN/Zenodo archive:

- **All versions (Concept DOI):** [`10.5281/zenodo.25387023`](https://doi.org/10.5281/zenodo.25387023)
- **Version `v3.3.1` Archive:** [`10.5281/zenodo.25387025`](https://doi.org/10.5281/zenodo.25387025) ([Zenodo Record](https://zenodo.org/records/25387025))

> Rohan. (2026). *T-Test Calculator — Open Numerical Validation Suite, 36 CC0 Teaching Datasets & Remote MCP Reference (v3.3.1)* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25387023
