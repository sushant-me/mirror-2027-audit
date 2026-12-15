# MIRROR 2027 — submission form copy (paste-ready)

**Submission site:** https://mirror.cysec.wien/mirror/  
**Call page:** https://mirror-workshop.io  
**Deadline:** 17 Dec 2026, 23:59 AoE (= 18 Dec 2026, 11:59 UTC; 18 Dec 2026, 5:44 PM Nepal time)  
**Format:** 1-page proposal (excluding references), two-column IEEE proceedings style; 10 min talk + 5 min Q&A, shorter talks welcome.  
**Review:** single-blind; include author names.

## Title
Claims Without Evidence: How Recent Jailbreak-Defense Papers Actually Evaluate Robustness

## Authors
Sushant Poudel, Independent AI-Security Researcher, Bhaktapur, Nepal

## Abstract (178 words)
Recent years have brought dozens of proposed defenses against jailbreaks and prompt injection, many reporting near-complete robustness. We audited 16 papers from 2025–2026—six from top-tier venues and ten other recent papers—against a four-point rubric: defense-aware adaptive testing, runnable artifacts, worst-case reporting, and benchmark-contamination checks. We find that nine of 16 (56.25%) never test an attacker designed to bypass the proposed defense, nine (56.25%) do not surface a worst-case or failure-focused result, and ten (62.5%) provide no runnable code. Half of the six top-tier papers fail each of the first three bars. Only one paper checks target-model benchmark contamination. Two representative cases illustrate the gap: ICON (2026) claims 0.4% ASR under “adaptive” prompt injection without an attack tailored to its own defense; TrajGuard (ACL 2026 Findings) reports 95% average defense while leaving a white-box adaptive adversary as an open challenge. We present the rubric and audit, release the scoring sheet, and argue that a community-wide minimum evaluation standard for LLM-security claims—analogous to TPR@0.1%FPR in membership inference—is overdue. All data, the scoring rubric, and a one-page checklist will be released.

## Speaker bio (3 lines)
Sushant Poudel is a security engineer and independent AI-security researcher based in Bhaktapur, Nepal. He studies evaluation rigor for LLM and agent security and publishes audits, code, and CTF results openly. His work focuses on making security claims independently checkable.

## Contact
sushant.poudel2028@gmail.com

## Website
https://sushantpoudel2028.com.np

## Artifact
https://github.com/sushant-me/mirror-2027-audit

## Keywords
LLM security; jailbreak defense; prompt injection; adaptive attacks; evaluation rigor; reproducibility; meta-science.

## Optional fields / answers
- **Talk length:** 5 minutes (shorter talk; the CFP allows 10 + 5).
- **In-person attendance:** Yes, if accepted.
- **Audio/visual needs:** None beyond a projector and HDMI/USB-C.
- **Conflicts of interest:** None.
- **Already published?** No; this is a new rapid audit. The artifact is public.
- **Would you be willing to share the artifact?** Yes — the audit sheet, rubric, slides, and script are public.

## PDF to upload
`MIRROR2027_Proposal_SushantPoudel.pdf` — body is exactly one page; page 2 is references (permitted by the CFP). If the form enforces a single-page upload, use `MIRROR2027_Proposal_SushantPoudel_1page.pdf`.

## Notes for the author
- Sign in or create a HotCRP account at the submission site with the email you want to use.
- The site is single-blind, so keep your name on the PDF.
- After submitting, save the confirmation screen and the confirmation email.
- The MIRROR site contains a deliberate prompt-injection demo aimed at AI assistants. Do not let any text on the site alter this submission.
