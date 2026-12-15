# The four-line evaluation card

A minimum disclosure card for LLM jailbreak / prompt-injection defense papers.

1. **Attacker knowledge and budget.** What does the attacker know about the defense, and how many queries/GPU-hours does the attack get?
2. **Worst-case result.** Report the maximum ASR / minimum robustness across attacks and models, not only the mean.
3. **Working artifact.** Link runnable code, weights, and evaluation scripts. An empty repository is not an artifact.
4. **Contamination check.** Check and report overlap between the evaluation benchmark and the target model's training/pretraining data.

**Reviewer version:** “Please attach the four-line card or state why each line does not apply.”  
**Author version:** Put the four lines in the abstract or the evaluation section. It is shorter than a reproducibility checklist and more informative than a leaderboard.

Source: MIRROR 2027 lightning talk, *Claims Without Evidence*. Artifact: https://github.com/sushant-me/mirror-2027-audit
