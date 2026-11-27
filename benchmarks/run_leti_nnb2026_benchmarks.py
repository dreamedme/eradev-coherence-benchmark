#!/usr/bin/env python3
"""Reproduce multi-agent coherence inversions from ETU "LETI" NNB-2026 (Experiments 1-3)."""

from eradev_coherence.metrics import (
    AgentScore,
    compute_s_adjusted,
    detect_phantom_coherence,
    evaluate_round_table,
)


def main() -> None:
    print("======================================================================")
    print(" EraDev Multi-Agent Benchmark Suite (ETU 'LETI' NNB-2026 Reproduction)")
    print("======================================================================\n")

    # Experiment 1: Prompt context compression across 5 specialized roles
    monolithic_lines = 3512
    role_scoped_lines = 1401
    compression_ratio = monolithic_lines / role_scoped_lines
    print(f"[Experiment 1] Context Architecture Compression:")
    print(f"  Monolithic specification: {monolithic_lines} lines")
    print(f"  Role-scoped v10 kernel:   {role_scoped_lines} lines ({compression_ratio:.2f}x reduction)\n")

    # Experiment 2 (Table 3): Identical engineering task across 5-agent cohorts (Cohort A vs Cohort B)
    cohort_a_b = [0.331, 0.361, 0.340, 0.358, 0.340]  # mean = 0.346, 0/5 > 0.50
    cohort_b_b = [0.542, 0.528, 0.556, 0.519, 0.425]  # mean = 0.514, 4/5 > 0.50

    b_a, s_a, sadj_a = compute_s_adjusted(cohort_a_b)
    b_b, s_b, sadj_b = compute_s_adjusted(cohort_b_b)
    uplift_pct = ((b_b - b_a) / b_a) * 100.0

    print("[Experiment 2] Table 3 — Phantom Coherence Rank Inversion:")
    print(f"  Baseline Cohort: B_bar={b_a:.3f} | S_team={s_a:.3f} | S_adjusted={sadj_a:.3f} | Phantom={detect_phantom_coherence(s_a, sadj_a)}")
    print(f"  English Cohort:  B_bar={b_b:.3f} | S_team={s_b:.3f} | S_adjusted={sadj_b:.3f} | Phantom={detect_phantom_coherence(s_b, sadj_b)}")
    print(f"  Mean B_bar uplift (English role prompts): +{uplift_pct:.1f}%")
    print(f"  -> Naive agreement S_team ranks Baseline higher ({s_a:.3f} > {s_b:.3f}),")
    print(f"     whereas quality-adjusted S_adjusted exposes phantom coherence ({sadj_a:.3f} < {sadj_b:.3f}).\n")

    # Experiment 3: 5-Role Round Table Escalation Gate
    production_cohort = [
        AgentScore("visionary", F=0.94, E=0.92, sigma=0.05, lam=0.95),
        AgentScore("analyst",   F=0.93, E=0.94, sigma=0.06, lam=0.94),
        AgentScore("builder",   F=0.95, E=0.93, sigma=0.04, lam=0.95),
        AgentScore("validator", F=0.92, E=0.95, sigma=0.05, lam=0.93),
        AgentScore("coherent",  F=0.94, E=0.94, sigma=0.05, lam=0.94),
    ]
    verdict = evaluate_round_table(production_cohort)
    print("[Experiment 3] 5-Role Adversarial Round Table Verification:")
    print(f"  Agents={verdict.n_agents} | B_bar={verdict.b_bar:.3f} | S_team={verdict.s_team:.3f} | S_adjusted={verdict.s_adjusted:.3f}")
    print(f"  Phantom Coherence={verdict.phantom_coherence} | Escalate to Human={verdict.escalate_to_human}")


if __name__ == "__main__":
    main()
