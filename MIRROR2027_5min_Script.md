# MIRROR 2027 — 5-minute script (bullet notes, not a read-out)

**Total: 300 s. S1 20 s · S2 50 s · S3 60 s · S4 60 s · S5 60 s · S6 50 s.**

## S1 — Title (0:00–0:20)
- Ask: “Raise your hand if you have reviewed a defense paper that reports 99% robustness.”
- “Most of those defenses have never met an attacker who knows how they work.”
- “I audited 16 recent jailbreak and prompt-injection defenses. Nine never test a defense-aware attacker.”
- “I’m Sushant Poudel. The whole audit is public.”

## S2 — The rubric (0:20–1:10)
- “Four yes/no questions.”
- Q1: “Does the attacker know the defense and optimize against it? Not just PAIR or TAP.”
- Q2: “Is there runnable code behind a working link? An empty repo scores 0.”
- Q3: “Does the paper surface a worst-case result or failure analysis? A table left for the reader is not enough.”
- Q4: “Does the paper check benchmark overlap with the target model’s training data? Almost nobody does.”
- “Six top-tier venue papers, ten other recent papers. Not a systematic review — a stress test of the claims.”

## S3 — The numbers (1:10–2:10)
- “56.25 percent never test a defense-aware attacker.”
- “56.25 percent do not surface a worst-case result.”
- “62.5 percent provide no runnable code.”
- “Only one of sixteen checks target-model contamination.”
- “Half of the six top-tier papers fail each of the first three bars. This is not an arXiv problem.”
- Pause. “If you remember one number, make it 56 percent.”

## S4 — Example 1: ICON (2:10–3:10)
- “ICON, a 2026 preprint, claims 0.4% attack success against adaptive indirect prompt injection.”
- “What was tested: TrojanTools, AgentDojo, InjectAgent.”
- “No attack tailored to ICON’s own latent-space prober. No runnable code.”
- “‘Adaptive’ describes the benchmark, not the evaluation of this defense.”
- “The claim is not false. It is underspecified.”

## S5 — Example 2: TrajGuard (3:10–4:10)
- “TrajGuard, ACL 2026 Findings, claims a 95% average defense rate.”
- “Twelve standard attacks. No white-box adaptive attack. No code.”
- “The limitations section says an adaptive white-box adversary ‘remains an open challenge.’”
- “The paper says the missing test out loud — and it was accepted.”
- “The 95% is an average; about 14% residual risk on Cipher attacks.”

## S6 — Call to action (4:10–5:00)
- “Adopt a four-line evaluation card: attacker knowledge and budget; worst-case result; working artifact; contamination check.”
- “It is not a leaderboard. It is a minimum disclosure standard.”
- “Reviewers can ask for it. Authors can attach it to the abstract.”
- “Everything is at this QR code: the 16-paper sheet, the definitions, the slides, the script.”
- “The sample is small and single-coded. Recode it, disagree with me, extend it. Thank you.”

## If you only have 3 minutes
- Cut S2 to Q1 + Q3; cut S5 to the two quotes; keep S3 and S6.

## Likely Q&A (short answers)
- **Why only 16 papers?** A rapid, full-text audit, not a systematic review; the point is to expose a measurement problem. The artifact makes it easy to extend.
- **Isn’t “defense-aware” subjective?** We use a specific test: does the attack know the defense mechanism and optimize against it? PAIR/TAP do not qualify. Every score has a quote.
- **Q3 seems harsh if a paper reports per-attack tables.** We required the paper to surface the worst case or analyze failure. Per-attack tables often exist, but the abstract still headlines the average. This is a presentation gap as much as a data gap.
- **What about formal defenses like CaMeL?** CaMeL has a design-level guarantee and tests CaMeL-specific side channels; we score Q1/Q3 as passes. Formal guarantees are a different axis, not a substitute for contamination checks.
- **Why code?** A security claim that cannot be run cannot be attacked, reproduced, or compared.
- **What is the single standard?** The four-line evaluation card: attacker knowledge/budget, worst-case result, working artifact, contamination check.
- **What would change your mind?** A larger, independently recoded sample. That is exactly why the sheet is public.
