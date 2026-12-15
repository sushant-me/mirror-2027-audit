# MIRROR 2027 — Abstract and speaker bio

## Title
Claims Without Evidence: How Recent Jailbreak-Defense Papers Actually Evaluate Robustness

## Abstract (178 words)
Recent years have brought dozens of proposed defenses against jailbreaks and prompt injection, many reporting near-complete robustness. We audited 16 papers from 2025–2026—six from top-tier venues and ten other recent papers—against a four-point rubric: defense-aware adaptive testing, runnable artifacts, worst-case reporting, and benchmark-contamination checks. We find that nine of 16 (56.25%) never test an attacker designed to bypass the proposed defense, nine (56.25%) do not surface a worst-case or failure-focused result, and ten (62.5%) provide no runnable code. Half of the six top-tier papers fail each of the first three bars. Only one paper checks target-model benchmark contamination. Two representative cases illustrate the gap: ICON (2026) claims 0.4% ASR under “adaptive” prompt injection without an attack tailored to its own defense; TrajGuard (ACL 2026 Findings) reports 95% average defense while leaving a white-box adaptive adversary as an open challenge. We present the rubric and audit, release the scoring sheet, and argue that a community-wide minimum evaluation standard for LLM-security claims—analogous to TPR@0.1%FPR in membership inference—is overdue. All data, the scoring rubric, and a one-page checklist will be released.

## Speaker bio (3 lines)
Sushant Poudel is a security engineer and independent AI-security researcher based in Bhaktapur, Nepal. He studies evaluation rigor for LLM and agent security and publishes audits, code, and CTF results openly. His work focuses on making security claims independently checkable.

## Contact
- Email: sushant.poudel2028@gmail.com
- Web: https://sushantpoudel2028.com.np
- Artifact: https://github.com/sushant-me/mirror-2027-audit

## Keywords
LLM security; jailbreak defense; prompt injection; adaptive attacks; evaluation rigor; reproducibility; meta-science.
