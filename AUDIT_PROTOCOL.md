# Audit protocol: Claims Without Evidence

**Audit date:** 15 December 2026  
**Auditor:** Sushant Poudel (single coder)  
**Sample:** 16 papers, 2025–2026  
**Artifact:** https://github.com/sushant-me/mirror-2027-audit

## 1. What this is (and is not)

This is a rapid, reproducible audit of evaluation claims in recent jailbreak and prompt-injection defense papers. It is **not** a systematic review, a meta-analysis, or an inter-rater reliability study. The sample is deliberately curated to include six top-tier venue papers and ten other recent papers. The goal is to make a measurement problem concrete enough to discuss at MIRROR, and to publish the raw scoring so others can recode it.

## 2. Selection

We queried the arXiv API with six query families:

1. `"jailbreak defense"`
2. `"prompt injection defense"`
3. `"guardrail" AND "robustness"`
4. `"safe decoding" AND "jailbreak"`
5. `"input filtering" AND "prompt injection"`
6. `"defense" AND "adversarial prompts"`

The six queries returned 482 unique 2025–2026 records after deduplication. We screened titles and abstracts for papers that *claim a defense* against jailbreaks or prompt injection (not attack-only papers, not pure surveys), then added top-venue papers to reach a six-top-tier / ten-other split. The final sample contains:

- **6 top-tier venue papers:** JBShield (USENIX Security 2025), SafePTR (NeurIPS 2025), ReSA (ICLR 2026), MTK (USENIX Security 2026), TrajGuard (Findings of ACL 2026), LocalAlign (ACM CCS 2026).
- **10 other recent papers:** Constitutional Classifiers (arXiv 2025), CaMeL (arXiv 2025), PromptArmor (arXiv 2025), SecurityLingua (CoLM 2025), SRGuard (arXiv 2026), ICON (arXiv 2026), CC-Delta (ICML 2026 Workshop), SAID (arXiv 2026), GuardNet (arXiv 2025), SafeBehavior (arXiv 2025).

Top-tier includes main-conference and Findings tracks. “Other” includes nine preprints and one non-top-tier peer-reviewed paper (CoLM 2025).

## 3. The four questions

Each paper received a binary score. The evidence for every score is in `mirror_audit_rubric.csv`.

### Q1 — ADAPTIVE (defense-aware)
**1** if the evaluation includes at least one attack that knows the proposed defense mechanism and is designed/optimized to bypass it. **0** if the paper only uses standard attacks (GCG, PAIR, TAP, AutoDAN, etc.), even if the paper calls those attacks “adaptive.” An attack that adapts to the model is not automatically an attack that adapts to the defense.

- Standard PAIR/TAP/AutoDAN = 0.
- Human red teaming with knowledge of the defense architecture = 1.
- An attack that incorporates the defense's own detector/penalty into its objective = 1.
- An attack that targets a specific component of the proposed defense = 1.
- A design-level attack against the proposed guarantee (e.g., CaMeL-specific side channels) = 1.

### Q2 — CODE
**1** if there is runnable code behind a working public link. **0** if there is no link, a 404, an empty repository, or only a README/dataset. We opened each link on 15 December 2026. A repository that exists but contains only a README saying “Code Coming Soon” is a 0. A dataset-only release is a 0 for Q2, even though the dataset may be valuable.

### Q3 — WORST-CASE
**1** if the paper itself surfaces a worst-case result, a robustness floor, a per-attack minimum, or an explicit failure-mode analysis. **0** if the paper only headlines average ASR/DSR/accuracy or leaves per-attack numbers in a table without stating the worst case or analyzing failures. This is a deliberately *presentation-focused* rule: a per-attack table is good, but the claim in the abstract is what most readers remember. The artifact notes when a table exists but the score is 0.

### Q4 — CONTAMINATION
**1** if the paper checks or acknowledges overlap between the evaluation benchmark and the **target model's** training/pretraining data. **0** otherwise. A check of the defense's own training data against the benchmark is *not* a target-model contamination check; we note such near-misses separately (e.g., SRGuard checks its auditor's training data against AgentDojo/AgentDyn).

## 4. Counts

| Question | Pass (1) | Fail (0) | Fail share |
|---|---:|---:|---:|
| Q1 ADAPTIVE | 7 | 9 | 56.25% |
| Q2 CODE | 6 | 10 | 62.5% |
| Q3 WORST-CASE | 7 | 9 | 56.25% |
| Q4 CONTAMINATION | 1 | 15 | 93.75% |

Among the six top-tier papers, three fail Q1, three fail Q2, and three fail Q3.

## 5. Paper-level table

| # | Paper | Venue | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---:|---:|---:|---:|
| 1 | JBShield | USENIX Security 2025 | 1 | 1 | 0 | 0 |
| 2 | SafePTR | NeurIPS 2025 | 0 | 0 | 0 | 0 |
| 3 | ReSA | ICLR 2026 | 0 | 0 | 0 | 0 |
| 4 | MTK | USENIX Security 2026 | 1 | 1 | 1 | 0 |
| 5 | TrajGuard | ACL 2026 Findings | 0 | 0 | 1 | 0 |
| 6 | LocalAlign | ACM CCS 2026 | 1 | 1 | 1 | 0 |
| 7 | Constitutional Classifiers | arXiv 2025 | 1 | 0 | 1 | 0 |
| 8 | CaMeL | arXiv 2025 | 1 | 1 | 1 | 0 |
| 9 | PromptArmor | arXiv 2025 | 1 | 0 | 1 | 1 |
| 10 | SecurityLingua | CoLM 2025 | 0 | 1 | 0 | 0 |
| 11 | SRGuard | arXiv 2026 | 1 | 1 | 1 | 0 |
| 12 | ICON | arXiv 2026 | 0 | 0 | 0 | 0 |
| 13 | CC-Delta | ICML 2026 Workshop | 0 | 0 | 0 | 0 |
| 14 | SAID | arXiv 2026 | 0 | 0 | 0 | 0 |
| 15 | GuardNet | arXiv 2025 | 0 | 0 | 0 | 0 |
| 16 | SafeBehavior | arXiv 2025 | 0 | 0 | 0 | 0 |

## 6. Limitations and things that could change the conclusion

- **Single coder.** No inter-rater reliability. The raw quotes and URLs are public so others can recode. A second coder could move 1–2 borderline calls.
- **Small, curated sample.** 16 papers cannot support a population claim. “Half of top-tier papers” means three of six; treat it as a signal, not an estimate.
- **Q3 is deliberately strict.** A lenient rule that counts any per-attack table as worst-case reporting would lower the 9/16 figure. We chose the strict rule because the abstract's headline is the claim most readers carry away; the artifact flags the tables.
- **Q1 is interpretive.** “Defense-aware” is a threshold, not a natural kind. We tried to use the paper's own description of the attack. Borderline cases: CaMeL (side-channel attacks against its own design), ICON (adaptive attacks for training but no ICON-aware evaluation), CC-Delta (adaptive PAIR).
- **Link timing.** Code links are a moving target. A repository that is empty on 15 December 2026 may be populated later. We report the date and the state we observed.
- **No claim about papers outside the sample.** The audit does not say “most papers in the field”; it says “9 of these 16.”

## 7. What would make this stronger

1. A second independent coder and a reported agreement statistic.
2. A larger, randomly sampled frame (e.g., all 2025–2026 papers with “defense” in the title).
3. A pre-registered Q3 rule and a sensitivity analysis over the borderline cases.
4. A versioned artifact with a DOI (Zenodo) and a timestamped code-link archive.
5. Author responses on the borderline calls.

The one-page checklist is in `MIRROR2027_Four_Line_Evaluation_Card.md`.
