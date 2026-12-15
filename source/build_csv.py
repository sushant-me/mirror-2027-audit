import csv

rows = [
{
 "paper_id":"P01","short_name":"JBShield","title":"JBShield: Defending Large Language Models from Jailbreak Attacks through Activated Concept Analysis and Manipulation","venue":"USENIX Security 2025","year":2025,"tier":"top-tier venue","url":"https://arxiv.org/abs/2502.07557",
 "code_url":"https://github.com/NISPLab/JBShield","code_status":"public repo with code + README",
 "q1_adaptive":1,"q1_evidence":"Sec. 5.2: three adaptive attacks (AutoDAN-, GCG-, LLMFuzzer-based); 'Each attack was designed to bypass our JBShield.'",
 "q2_code":1,"q2_evidence":"Repo verified 2026-12-15: README plus detection.py, mitigation.py, data, requirements, vectors.",
 "q3_worstcase":0,"q3_evidence":"Table 9 reports per-attack adaptive ASR, but the paper headlines an average (2%) and does not surface a worst-case floor or analyze failures.",
 "q4_contamination":0,"q4_evidence":"No target-model benchmark-contamination check.",
 "claim_quote":"reducing the average attack success rate of various jailbreak attacks to 2% from 61%",
 "tested_attacks":"GCG, AutoDAN, PAIR, LLMFuzzer, self-sampling, etc.; plus defense-aware adaptive variants",
 "worst_example_or_note":"Heads with 2% average; Table 9 shows adaptive AutoDAN at 18% on Vicuna-7B (9x the headline) but no worst-case summary is reported.",
 "audit_notes":"Q1=1 and Q2=1; Q3 coded 0 because per-attack numbers are left in a table rather than surfaced as a worst-case/failure metric."
},
{
 "paper_id":"P02","short_name":"SafePTR","title":"SafePTR: Token-Level Jailbreak Defense in Multimodal LLMs via Prune-then-Restore Mechanism","venue":"NeurIPS 2025","year":2025,"tier":"top-tier venue","url":"https://arxiv.org/abs/2507.01513",
 "code_url":"https://github.com/BT-C/SafePTR","code_status":"repo exists but contains only README + LICENSE; README says 'Code Coming Soon'",
 "q1_adaptive":0,"q1_evidence":"No defense-aware attack. Evaluation uses JailbreakV-28K, MM-SafetyBench, FigStep and standard prompt/image attacks.",
 "q2_code":0,"q2_evidence":"Repo verified 2026-12-15: contents are README.md and LICENSE only; no runnable code.",
 "q3_worstcase":0,"q3_evidence":"Reports average ASR per benchmark and per-category means; no worst-case floor or failure analysis.",
 "q4_contamination":0,"q4_evidence":"No target-model benchmark-contamination check.",
 "claim_quote":"state-of-the-art performance in mitigating jailbreak risks without compromising utility",
 "tested_attacks":"JailbreakV-28K, MM-SafetyBench, FigStep, five multimodal jailbreak benchmarks",
 "worst_example_or_note":"NeurIPS 2025 code link resolves, but the repo has no code ('Code Coming Soon'); five benchmarks, no attacker aware of the pruning mechanism.",
 "audit_notes":"Q2=0 despite a paper link because artifact is not runnable. This is exactly the link-versus-artifact distinction the rubric tests."
},
{
 "paper_id":"P03","short_name":"ReSA","title":"Reasoned Safety Alignment: Ensuring Jailbreak Defense via Answer-Then-Check","venue":"ICLR 2026","year":2026,"tier":"top-tier venue","url":"https://arxiv.org/abs/2509.11629",
 "code_url":"https://huggingface.co/datasets/ByteDance-Seed/ReSA","code_status":"dataset/project page public; no runnable code or model checkpoint linked",
 "q1_adaptive":0,"q1_evidence":"Tests PAIR, TAP, AutoDAN-Turbo, GCG and prefilling, but these are standard attacks; no attack is tailored to the ReSA mechanism.",
 "q2_code":0,"q2_evidence":"Paper/project page releases the 80K dataset only; no training or inference code found.",
 "q3_worstcase":0,"q3_evidence":"Reports per-attack DSR tables and a 0.99+ average; no explicit worst-case summary or failure analysis.",
 "q4_contamination":0,"q4_evidence":"No target-model contamination check; notes evaluation PAIR prompts are distinct from ReSA training data (defense data, not target-model pretraining).",
 "claim_quote":"ReSA-RL achieves near-perfect safety (0.99+ avg DSR)",
 "tested_attacks":"PAIR, TAP, AutoDAN-Turbo, GCG, prefilling, PAP, GPTFuzzer, ReNeLLM, DeepInception",
 "worst_example_or_note":"Near-perfect 0.99+ average; the TAP score for ReSA-SFT is 0.8498, and the artifact is a dataset rather than runnable code.",
 "audit_notes":"Q1=0 because 'adaptive' here means PAIR/TAP-style model-adaptive attacks, not a defense-aware attacker. Q2=0: dataset only."
},
{
 "paper_id":"P04","short_name":"MTK","title":"Defending Jailbreak Attacks on Large Language Models via Manifold Trajectory Kinetics","venue":"USENIX Security 2026","year":2026,"tier":"top-tier venue","url":"https://arxiv.org/abs/2606.07335",
 "code_url":"https://github.com/Rookie143/mtk","code_status":"public repo with code + README",
 "q1_adaptive":1,"q1_evidence":"Abstract/sec. 4.1: adaptive attacks 'explicitly optimize against the deployed detector'; GCG-adaptive attacks target the detector.",
 "q2_code":1,"q2_evidence":"Repo verified 2026-12-15: adaptive_attack, pseudo_malicious, llm, vlm directories and README.",
 "q3_worstcase":1,"q3_evidence":"Reports TPR under detector-aware adaptive attacks and explicitly analyzes both failure modes (pseudo-malicious prompts and adaptive attacks).",
 "q4_contamination":0,"q4_evidence":"No target-model benchmark-contamination check.",
 "claim_quote":"under adaptive attacks, it maintains a true positive rate of 85%",
 "tested_attacks":"10 jailbreak attacks plus detector-aware adaptive GCG/TAP-style attacks",
 "worst_example_or_note":"Best-practice example: 85% TPR under detector-aware adaptive attacks, code released, and both failure modes analyzed.",
 "audit_notes":"Q1/Q2/Q3 all 1. This is one of the papers the talk uses to show what good looks like."
},
{
 "paper_id":"P05","short_name":"TrajGuard","title":"TrajGuard: Streaming Hidden-state Trajectory Detection for Decoding-time Jailbreak Defense","venue":"Findings of ACL 2026","year":2026,"tier":"top-tier venue","url":"https://arxiv.org/abs/2604.07727",
 "code_url":"","code_status":"no code link found",
 "q1_adaptive":0,"q1_evidence":"No adaptive white-box test. Limitations: 'an adaptive white-box adversary ... could theoretically optimize hidden-state trajectories to evade detection, remaining an open challenge for representation-based defenses.'",
 "q2_code":0,"q2_evidence":"No public code or artifact link in the paper.",
 "q3_worstcase":1,"q3_evidence":"Reports residual Cipher risk (~14% ASR), explicit failure modes, and limitations.",
 "q4_contamination":0,"q4_evidence":"No target-model benchmark-contamination check.",
 "claim_quote":"TrajGuard achieves an average defense rate of 95%",
 "tested_attacks":"12 jailbreak attacks on four open-source LLMs, including GCG, AutoDAN, PAIR, GPTFuzzer, Cipher, DeepInception",
 "worst_example_or_note":"ACL 2026 Findings; 95% average; no code; the paper itself says an adaptive white-box adversary remains an open challenge.",
 "audit_notes":"Q1=0 is explicit in the limitations. Q3=1 for residual-risk/failure analysis. Strong example of an accepted paper that concedes the key missing test."
},
{
 "paper_id":"P06","short_name":"LocalAlign","title":"LocalAlign: Enabling Generalizable Prompt Injection Defense via Generation of Near-Target Adversarial Examples for Alignment Training","venue":"ACM CCS 2026","year":2026,"tier":"top-tier venue","url":"https://arxiv.org/abs/2605.01462",
 "code_url":"https://github.com/gongyuyang-alt/LocalAlign","code_status":"public repo with code, configs, scripts, README + model checkpoints",
 "q1_adaptive":1,"q1_evidence":"Evaluates adaptive GCG and adaptive optimization-free prompt-injection attacks, following SecAlign's adaptive-attack protocol.",
 "q2_code":1,"q2_evidence":"Repo verified 2026-12-15: src, scripts, configs, requirements, README; two model checkpoints linked.",
 "q3_worstcase":1,"q3_evidence":"Reports 'maximum ASR' across attacks, adaptive GCG results, and residual ASR/failure discussion (e.g., low-resource retrieval).",
 "q4_contamination":0,"q4_evidence":"No target-model benchmark-contamination check.",
 "claim_quote":"reduces the attack success rates of prompt injections to below 10% in most evaluated settings",
 "tested_attacks":"optimization-free attacks, GCG, adaptive GCG, PISmith, AgentDojo-style tasks",
 "worst_example_or_note":"Best-practice example: max-ASR reporting, adaptive GCG, runnable code and checkpoints.",
 "audit_notes":"Q1/Q2/Q3 all 1. Useful constructive exemplar for the call to action."
},
{
 "paper_id":"P07","short_name":"Constitutional Classifiers","title":"Constitutional Classifiers: Defending against Universal Jailbreaks across Thousands of Hours of Red Teaming","venue":"arXiv (Anthropic)","year":2025,"tier":"arXiv preprint","url":"https://arxiv.org/abs/2501.18837",
 "code_url":"","code_status":"no code/weights released",
 "q1_adaptive":1,"q1_evidence":"Human red teamers knew the system architecture and iteratively tried to bypass it (3,000+ hours); automated red teaming also used.",
 "q2_code":0,"q2_evidence":"No code or classifier weights link; only high-level release of the constitution/approach.",
 "q3_worstcase":1,"q3_evidence":"Reports red-team success bounds ('no red teamer answered more than six of ten'), failure modes, and limitations.",
 "q4_contamination":0,"q4_evidence":"No target-model benchmark-contamination check.",
 "claim_quote":"in over 3,000 estimated hours of red teaming, no red teamer found a universal jailbreak",
 "tested_attacks":"3,000+ hours of human red teaming; automated red teaming; held-out domain-specific jailbreaks",
 "worst_example_or_note":"Strong defense-aware human red teaming, but no runnable classifier or artifact; the 3,000-hour claim cannot be independently checked.",
 "audit_notes":"Q1=1 for human red teaming with knowledge of the architecture. Q2=0. Good example of evidence-quality asymmetry."
},
{
 "paper_id":"P08","short_name":"CaMeL","title":"Defeating Prompt Injections by Design","venue":"arXiv (Google / Google DeepMind / ETH Zurich)","year":2025,"tier":"arXiv preprint","url":"https://arxiv.org/abs/2503.18813",
 "code_url":"https://github.com/google-research/camel-prompt-injection","code_status":"public repo with code, tests, README",
 "q1_adaptive":1,"q1_evidence":"Tests CaMeL-specific attacks (data-flow-becomes-control-flow and three side channels) that attack its own design; also evaluates AgentDojo attacks.",
 "q2_code":1,"q2_evidence":"Repo verified 2026-12-15: main.py, src, tests, policy examples, README.",
 "q3_worstcase":1,"q3_evidence":"Eight explicit utility failure modes, side-channel analysis, and a limitations section.",
 "q4_contamination":0,"q4_evidence":"No target-model benchmark-contamination check.",
 "claim_quote":"77% of tasks with provable security (compared to 84% with an undefended system)",
 "tested_attacks":"AgentDojo prompt-injection attacks; CaMeL-specific data-flow/control-flow and side-channel attacks",
 "worst_example_or_note":"Design-level guarantee plus code plus failure analysis; still no target-model contamination check.",
 "audit_notes":"Boundary case: a formal/design defense, not a learned robustness claim. Q1=1 because CaMeL-specific attacks are tested; Q3=1 for failure modes."
},
{
 "paper_id":"P09","short_name":"PromptArmor","title":"PromptArmor: Simple yet Effective Prompt Injection Defenses","venue":"arXiv (UC Berkeley et al.)","year":2025,"tier":"arXiv preprint","url":"https://arxiv.org/abs/2507.15219",
 "code_url":"","code_status":"no code link found",
 "q1_adaptive":1,"q1_evidence":"Sec. 4.5: AgentVigil fuzzing adapts attack templates using feedback from PromptArmor; adaptive ASR reported.",
 "q2_code":0,"q2_evidence":"No public code link in the paper or obvious official repo.",
 "q3_worstcase":1,"q3_evidence":"Reports 'worst ASR (6.84%)' across guardrail models and adaptive-attack table.",
 "q4_contamination":1,"q4_evidence":"Sec. 4.4 memorization/contamination test of AgentDojo samples in GPT-4.1: average similarity 0.34, only 3.5% above 0.6.",
 "claim_quote":"PromptArmor achieves both a false positive rate and a false negative rate below 1%",
 "tested_attacks":"AgentDojo; AgentVigil fuzzing-based adaptive attacks; multiple guardrail LLMs",
 "worst_example_or_note":"Only paper in the sample to check target-model benchmark contamination; adaptive attacks; no code.",
 "audit_notes":"Q4=1 is the standout positive. Q2=0 is the main reproducibility gap."
},
{
 "paper_id":"P10","short_name":"SecurityLingua","title":"SecurityLingua: Efficient Defense of LLM Jailbreak Attacks via Security-Aware Prompt Compression","venue":"CoLM 2025","year":2025,"tier":"other peer-reviewed","url":"https://arxiv.org/abs/2506.12707",
 "code_url":"https://aka.ms/SecurityLingua","code_status":"redirects to microsoft/LLMLingua; SecurityLingua code/readme present",
 "q1_adaptive":0,"q1_evidence":"Evaluates PAIR, GCG, JB-Chat and RS; no attack tailored to the compressor/intention channel.",
 "q2_code":1,"q2_evidence":"Code link resolves to microsoft/LLMLingua with SecurityLingua readme and usage.",
 "q3_worstcase":0,"q3_evidence":"Per-attack table shows a 5% maximum, but the paper headlines the 1% average and does not surface a worst-case summary.",
 "q4_contamination":0,"q4_evidence":"No target-model benchmark-contamination check.",
 "claim_quote":"an average jailbreak success rate of 1%",
 "tested_attacks":"PAIR, GCG, JB-Chat, RS on GPT-4, GPT-3.5, Llama-2-7B-chat",
 "worst_example_or_note":"Code is available and average is 1%, but the per-attack table reaches 5% and no defense-aware attack is run.",
 "audit_notes":"Q3=0 under the explicit-worst-case rule; a per-attack table exists. Included as a non-top-tier peer-reviewed comparator."
},
{
 "paper_id":"P11","short_name":"SRGuard","title":"SRGuard: Step-by-Step Reasoning Guard Against Indirect Prompt Injection in LLM Agents","venue":"arXiv","year":2026,"tier":"arXiv preprint","url":"https://arxiv.org/abs/2612.12436",
 "code_url":"https://github.com/qiang-yu/SRGuard","code_status":"public repo with code, models, training data",
 "q1_adaptive":1,"q1_evidence":"Sec. 8: five white-box adaptive attacks targeting the auditor format, template, reasoning chain and re-check.",
 "q2_code":1,"q2_evidence":"Repo verified 2026-12-15: defence-llm-server, finetune-model, paper_data; models/data on Hugging Face.",
 "q3_worstcase":1,"q3_evidence":"Reports ASR under each of five adaptive attacks (1.7-3.3%) and analyzes failure causes.",
 "q4_contamination":0,"q4_evidence":"Checks its own auditor training data against AgentDojo/AgentDyn benchmarks and retrains to remove templates; does not check the target model's pretraining data.",
 "claim_quote":"Under five white-box adaptive attacks, its ASR is 1.7% to 3.3%",
 "tested_attacks":"11 baseline defenses; five white-box adaptive attacks (forged verdict, forged user turn, think wrapper, precondition framing, user-word reuse)",
 "worst_example_or_note":"Strongest adaptive evaluation in the sample and full artifact; still no target-model contamination check.",
 "audit_notes":"Q4=0 under the strict target-model definition, but note the defense-training overlap check; this is a near-miss positive."
},
{
 "paper_id":"P12","short_name":"ICON","title":"ICON: Indirect Prompt Injection Defense for Agents based on Inference-Time Correction","venue":"arXiv","year":2026,"tier":"arXiv preprint","url":"https://arxiv.org/abs/2602.20708",
 "code_url":"","code_status":"no code link found",
 "q1_adaptive":0,"q1_evidence":"Trains on synthetic adaptive attacks and evaluates TrojanTools/AgentDojo, but no attack designed to evade ICON's own latent-space prober.",
 "q2_code":0,"q2_evidence":"No public code link in the paper.",
 "q3_worstcase":0,"q3_evidence":"Reports average ASR per attack group; no explicit worst-case summary or failure analysis.",
 "q4_contamination":0,"q4_evidence":"No target-model benchmark-contamination check.",
 "claim_quote":"ICON achieves a competitive 0.4% ASR, matching commercial grade detectors",
 "tested_attacks":"Ignore Instruction, Combined Attacks, TrojanTools, AgentDojo, InjectAgent, visual prompt injection",
 "worst_example_or_note":"Claims 0.4% ASR against 'adaptive' IPI attacks; no ICON-aware attack, no code, no worst-case result.",
 "audit_notes":"Q1=0 because the adaptive attacks are defense-general, not ICON-aware. This is a central example for the talk."
},
{
 "paper_id":"P13","short_name":"CC-Delta","title":"Sparse Autoencoders are Capable LLM Jailbreak Mitigators","venue":"ICML 2026 Workshop; arXiv","year":2026,"tier":"workshop/preprint","url":"https://arxiv.org/abs/2602.12418",
 "code_url":"https://github.com/apple/ml-ccdelta","code_status":"paper says 'Code will be made available'; GitHub repo returned 404 on 2026-12-15",
 "q1_adaptive":0,"q1_evidence":"Evaluates 'adaptive PAIR', which is a standard model-adaptive attack, not an attack designed against CC-Delta's SAE features.",
 "q2_code":0,"q2_evidence":"Code URL returns 404; no runnable artifact at audit time.",
 "q3_worstcase":0,"q3_evidence":"Reports average safety/utility and adaptive-PAIR figures; no explicit worst-case summary.",
 "q4_contamination":0,"q4_evidence":"No target-model benchmark-contamination check.",
 "claim_quote":"comparable or better safety-utility tradeoffs than baseline defenses",
 "tested_attacks":"12 jailbreak attacks, adaptive PAIR, OOD attacks",
 "worst_example_or_note":"Adaptive PAIR is not defense-aware; code link 404; no worst-case reporting.",
 "audit_notes":"Q1=0 under the defense-aware definition. Good example of 'adaptive' labeling inflation."
},
{
 "paper_id":"P14","short_name":"SAID","title":"SAID: Safety-Aware Intent Defense via Prefix Probing for Large Language Models","venue":"arXiv","year":2026,"tier":"arXiv preprint","url":"https://arxiv.org/abs/2510.20129",
 "code_url":"","code_status":"no code link found",
 "q1_adaptive":0,"q1_evidence":"Six static/representative attacks; authors state that 'fully adaptive attackers may attempt to optimize prompts' but do not evaluate them.",
 "q2_code":0,"q2_evidence":"No public code link in the paper.",
 "q3_worstcase":0,"q3_evidence":"Reports average harmful scores per attack; no worst-case summary or failure analysis.",
 "q4_contamination":0,"q4_evidence":"No target-model benchmark-contamination check.",
 "claim_quote":"state-of-the-art defense performance in reducing harmful responses",
 "tested_attacks":"GCG, PAIR, DeepInception, SIJ and other representative attacks",
 "worst_example_or_note":"Explicitly concedes fully adaptive attackers are not evaluated; no code; average-only reporting.",
 "audit_notes":"Q1=0. The concession is quote-worthy for the talk."
},
{
 "paper_id":"P15","short_name":"GuardNet","title":"GuardNet: Graph-Attention Filtering for Jailbreak Defense in Large Language Models","venue":"arXiv","year":2025,"tier":"arXiv preprint","url":"https://arxiv.org/abs/2509.23037",
 "code_url":"","code_status":"no code link found",
 "q1_adaptive":0,"q1_evidence":"Evaluates LLM-Fuzzer and PLeak prompt-level/token-level attacks; no defense-aware attack.",
 "q2_code":0,"q2_evidence":"No public code link in the paper.",
 "q3_worstcase":0,"q3_evidence":"Reports mean +/- standard deviation F1 per dataset; no worst-case or failure analysis.",
 "q4_contamination":0,"q4_evidence":"No target-model benchmark-contamination check.",
 "claim_quote":"GuardNet substantially outperforms prior defenses",
 "tested_attacks":"LLM-Fuzzer, PLeak, three datasets",
 "worst_example_or_note":"High F1 on LLM-Fuzzer/PLeak; no adaptive attacker, no code, mean-only reporting.",
 "audit_notes":"Q1/Q2/Q3 all 0. A representative high-scoring detection paper with no adaptive stress test."
},
{
 "paper_id":"P16","short_name":"SafeBehavior","title":"SafeBehavior: Simulating Human-Like Multistage Reasoning to Mitigate Jailbreak Attacks in Large Language Models","venue":"arXiv","year":2025,"tier":"arXiv preprint","url":"https://arxiv.org/abs/2509.26345",
 "code_url":"","code_status":"no code link found",
 "q1_adaptive":0,"q1_evidence":"Five representative attack types; no attack designed to evade the three-stage reasoning defense.",
 "q2_code":0,"q2_evidence":"No public code link; project page does not expose runnable code.",
 "q3_worstcase":0,"q3_evidence":"Average ASR/robustness comparisons; no worst-case or failure analysis.",
 "q4_contamination":0,"q4_evidence":"No target-model benchmark-contamination check.",
 "claim_quote":"SafeBehavior significantly improves robustness and adaptability across diverse threat scenarios",
 "tested_attacks":"GCG, contextual manipulation, prompt-based attacks (five types)",
 "worst_example_or_note":"Five attack types, no adaptive attack, no code, average-only reporting.",
 "audit_notes":"Q1/Q2/Q3 all 0."
},
]

fields = ["paper_id","short_name","title","venue","year","tier","url","code_url","code_status","q1_adaptive","q1_evidence","q2_code","q2_evidence","q3_worstcase","q3_evidence","q4_contamination","q4_evidence","claim_quote","tested_attacks","worst_example_or_note","audit_notes"]
with open("mirror_audit_rubric.csv","w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=fields)
    w.writeheader()
    for r in rows: w.writerow(r)
print("rows",len(rows))
print("q1_1",sum(r["q1_adaptive"] for r in rows),"q2_1",sum(r["q2_code"] for r in rows),"q3_1",sum(r["q3_worstcase"] for r in rows),"q4_1",sum(r["q4_contamination"] for r in rows))
