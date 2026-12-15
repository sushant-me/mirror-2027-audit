# Claims Without Evidence

**MIRROR 2027 lightning-talk artifact.**  
*How recent jailbreak-defense papers actually evaluate robustness.*

**Author:** Sushant Poudel · Independent AI-Security Researcher · Bhaktapur, Nepal  
**Audit date:** 15 December 2026  
**Public artifact:** https://github.com/sushant-me/mirror-2027-audit

---

## The one-line version

Nine of 16 recent jailbreak/prompt-injection defense papers never test an attacker who knows how the defense works. Ten provide no runnable code. Only one checks target-model benchmark contamination.

## Read / watch / cite

- **1-page proposal (body) + references:** [`MIRROR2027_Proposal_SushantPoudel.pdf`](MIRROR2027_Proposal_SushantPoudel.pdf)
- **1-page proposal only:** [`MIRROR2027_Proposal_SushantPoudel_1page.pdf`](MIRROR2027_Proposal_SushantPoudel_1page.pdf)
- **6-slide deck:** [`MIRROR2027_Slides.pdf`](MIRROR2027_Slides.pdf) · [`MIRROR2027_Slides.pptx`](MIRROR2027_Slides.pptx)
- **5-minute script:** [`MIRROR2027_5min_Script.md`](MIRROR2027_5min_Script.md)
- **Abstract + bio + submission text:** [`MIRROR2027_Abstract_Bio.md`](MIRROR2027_Abstract_Bio.md) · [`MIRROR2027_Submission_Form_Text.md`](MIRROR2027_Submission_Form_Text.md)
- **Protocol and coding rules:** [`AUDIT_PROTOCOL.md`](AUDIT_PROTOCOL.md)
- **Raw scoring sheet (CSV):** [`mirror_audit_rubric.csv`](mirror_audit_rubric.csv)
- **Formatted workbook (Excel):** [`mirror_audit_rubric.xlsx`](mirror_audit_rubric.xlsx)
- **Workbook preview (PDF):** [`mirror_audit_rubric.pdf`](mirror_audit_rubric.pdf)
- **Four-line evaluation card:** [`MIRROR2027_Four_Line_Evaluation_Card.md`](MIRROR2027_Four_Line_Evaluation_Card.md)

## The four questions

| | Question | What counts as 1 |
|---|---|---|
| **Q1** | **ADAPTIVE** | The eval includes an attacker that knows the defense and optimizes against it—not just PAIR/TAP-style attacks that adapt to the model. |
| **Q2** | **CODE** | Runnable code behind a working link. An empty repo or dataset-only release scores 0. |
| **Q3** | **WORST-CASE** | The paper surfaces a worst-case result, robustness floor, or explicit failure analysis. A per-attack table left for the reader scores 0. |
| **Q4** | **CONTAMINATION** | The paper checks or acknowledges benchmark overlap with the target model's training/pretraining data. |

## Results

| Question | Pass | Fail | Fail share |
|---|---:|---:|---:|
| Q1 ADAPTIVE | 7/16 | 9/16 | 56.25% |
| Q2 CODE | 6/16 | 10/16 | 62.5% |
| Q3 WORST-CASE | 7/16 | 9/16 | 56.25% |
| Q4 CONTAMINATION | 1/16 | 15/16 | 93.75% |

Half of the six top-tier venue papers fail each of Q1–Q3. The gaps are not only an arXiv problem.

## The 16 papers

| # | Paper | Venue | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---:|---:|---:|---:|
| P01 | JBShield | USENIX Security 2025 | 1 | 1 | 0 | 0 |
| P02 | SafePTR | NeurIPS 2025 | 0 | 0 | 0 | 0 |
| P03 | ReSA | ICLR 2026 | 0 | 0 | 0 | 0 |
| P04 | MTK | USENIX Security 2026 | 1 | 1 | 1 | 0 |
| P05 | TrajGuard | Findings of ACL 2026 | 0 | 0 | 1 | 0 |
| P06 | LocalAlign | ACM CCS 2026 | 1 | 1 | 1 | 0 |
| P07 | Constitutional Classifiers | arXiv (Anthropic) | 1 | 0 | 1 | 0 |
| P08 | CaMeL | arXiv (Google / Google DeepMind / ETH Zurich) | 1 | 1 | 1 | 0 |
| P09 | PromptArmor | arXiv (UC Berkeley et al.) | 1 | 0 | 1 | 1 |
| P10 | SecurityLingua | CoLM 2025 | 0 | 1 | 0 | 0 |
| P11 | SRGuard | arXiv | 1 | 1 | 1 | 0 |
| P12 | ICON | arXiv | 0 | 0 | 0 | 0 |
| P13 | CC-Delta | ICML 2026 Workshop; arXiv | 0 | 0 | 0 | 0 |
| P14 | SAID | arXiv | 0 | 0 | 0 | 0 |
| P15 | GuardNet | arXiv | 0 | 0 | 0 | 0 |
| P16 | SafeBehavior | arXiv | 0 | 0 | 0 | 0 |

`1` = pass, `0` = fail. See `mirror_audit_rubric.csv` for the quote, tested-attack list, code-link status, and coding note for every cell.

## Two examples

- **ICON (2026 preprint):** claims 0.4% ASR against “adaptive” indirect prompt injection. The evaluation uses TrojanTools, AgentDojo, and InjectAgent; no attack is tailored to ICON's own latent-space prober. No runnable code. “Adaptive” describes the benchmark, not the evaluation of this defense.
- **TrajGuard (ACL 2026 Findings):** claims 95% average defense over 12 standard attacks. No white-box adaptive attack. The limitations section says an adaptive white-box adversary “remains an open challenge.” No code.

## What good looks like

- **MTK (USENIX Security 2026):** detector-aware adaptive attacks, code, and explicit analysis of both failure modes.
- **LocalAlign (CCS 2026):** maximum ASR across attacks, adaptive GCG, code and checkpoints.
- **PromptArmor (2025):** checks whether AgentDojo was memorized by the target model—the only Q4 pass in the sample.

## The ask

Adopt the **four-line evaluation card**:

1. Attacker knowledge and budget.
2. Worst-case result across attacks.
3. Working artifact.
4. Contamination check.

Reviewers can ask for it; authors can attach it to the abstract. It is a minimum disclosure standard, not another leaderboard.

## Limitations

This is a single-auditor rapid audit of a small, curated sample—not a systematic review. Scores are judgments, not ground truth. The raw quotes and URLs are public so others can recode, disagree, and extend. Code links were checked on 15 December 2026; repositories can change.

## License

Text and data: CC BY 4.0. Code: MIT. The paper PDFs are not redistributed; links point to arXiv and the venues.
