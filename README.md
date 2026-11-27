# EraDev Coherence Benchmark (`S_adjusted` Multi-Agent LLM Evaluation SDK)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](./src/eradev_coherence)
[![Architecture](https://img.shields.io/badge/Protocol-5--Role%20Adversarial%20Round%20Table-0F294A.svg)](#mathematical-formulation)

**Author:** Anton S. Pankratov — Founder & Chief Systems Architect, `BFB ONE FZ-LLC` (Ras Al Khaimah, UAE | [https://www.bfb.one](https://www.bfb.one)) & Principal AI Architect, `EdMe AI` ([https://edme.pro](https://edme.pro))

---

## Overview

`eradev-coherence-benchmark` is a zero-dependency Python reference SDK and reproducible benchmark suite implementing the **5-Role Adversarial Round-Table Protocol** (*Visionary, Analyst, Builder, Validator, Coherent*) and the quality-adjusted multi-agent coherence metric **`S_adjusted = S_team · B_bar`**.

When multiple Large Language Model (LLM) agents collaborate on code review or system design, naive inter-agent consensus (`S_team`) suffers from **Phantom Coherence** (collective sycophancy): agents can reach 97%+ agreement around a structurally flawed or incomplete engineering solution. `S_adjusted` eliminates this failure mode by coupling inter-agent consensus with multiplicative zero-gate artifact verification.

---

## Mathematical Formulation

### 1. Zero-Gate Artifact Coherence ($B_i$)
For each specialized role agent $i \in \{1, \dots, n\}$, the artifact quality score $B_i \in [0, 1]$ is defined over four verifiable dimensions:

$$B_i = F_i^{w_1} \cdot E_i^{w_2} \cdot (1 - \sigma_i)^{w_3} \cdot \Lambda_i^{w_4}$$

- **$F_i \in [0, 1]$** — Functional & structural completeness against specification;
- **$E_i \in [0, 1]$** — Empirical execution score (automated test suite pass rate, static analysis);
- **$\sigma_i \in [0, 1]$** — Normalized defect/entropy rate ($0$ = defect-free);
- **$\Lambda_i \in [0, 1]$** — Architectural & security invariant compliance (*Zero-Gate*: if $\Lambda_i = 0$ or $E_i = 0$, then $B_i = 0$).

### 2. Pairwise Inter-Agent Consensus ($S_{\text{team}}$)

$$S_{\text{team}} = 1 - \frac{2}{n(n-1)} \sum_{1 \le i < j \le n} |B_i - B_j|$$

### 3. Quality-Adjusted Coherence ($S_{\text{adjusted}}$) & Phantom-Coherence Gate

$$S_{\text{adjusted}} = S_{\text{team}} \cdot \bar{B}, \quad \text{where } \bar{B} = \frac{1}{n}\sum_{i=1}^{n} B_i$$

A multi-agent round table triggers a **Phantom Coherence Alert** (and escalates to deterministic red-team or human review) whenever:

$$S_{\text{team}} > 0.70 \quad \text{and} \quad S_{\text{adjusted}} < 0.50$$

---

## Quick Start

```bash
# 1. Run the ETU "LETI" NNB-2026 empirical benchmark reproduction
PYTHONPATH=src python3 benchmarks/run_leti_nnb2026_benchmarks.py

# 2. Run the unit test suite
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

### Python API Example

```python
from eradev_coherence import AgentScore, evaluate_round_table

# Detect Phantom Coherence: 5 agents agree closely (S_team = 0.985) around a weak solution (B_bar = 0.346)
verdict = evaluate_round_table([
    AgentScore("visionary", F=0.72, E=0.70, sigma=0.22, lam=0.88),
    AgentScore("analyst",   F=0.75, E=0.68, sigma=0.24, lam=0.89),
    AgentScore("builder",   F=0.70, E=0.72, sigma=0.25, lam=0.90),
    AgentScore("validator", F=0.74, E=0.69, sigma=0.23, lam=0.89),
    AgentScore("coherent",  F=0.71, E=0.71, sigma=0.22, lam=0.88),
])

print(f"S_team={verdict.s_team:.3f}, S_adjusted={verdict.s_adjusted:.3f}, phantom={verdict.phantom_coherence}")
# -> S_team=0.985, S_adjusted=0.343, phantom=True (escalate_to_human=True)
```

---

## Empirical Benchmark Summary (ETU "LETI" NNB-2026 Study, 25 Agents)

| Cohort / Configuration | Agents ($n$) | Mean Quality ($\bar{B}$) | Raw Consensus ($S_{\text{team}}$) | Adjusted Coherence ($S_{\text{adjusted}}$) | Phantom Coherence Detected |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Baseline Role Prompts** | 5 | `0.346` | `0.970` | `0.336` | **Yes (`True` — Escalate)** |
| **English Role-Scoped Prompts** | 5 | `0.514` (**`+48.6%`**) | `0.922` | `0.474` | **No (`False`)** |
| **Production Verified Cohort** | 5 | `0.835` | `0.986` | `0.823` | **No (`False` — Auto-Pass)** |

---

## Citation

> Pankratov, A. S. (2026). *Multi-Agent Coherence in Artificial Intelligence Systems: An Empirical Study of the EraDev Framework Across 25 Agents*. Proceedings of the XIX All-Russian Scientific Conference "Science of the Present and Future" (ETU "LETI", NNB-2026), St. Petersburg, UDC 004.89.

## License

Released under the [MIT License](./LICENSE).
