# Codebook for the surveyed corpus

Each of the 251 included studies was coded once, from the structured reading note made for it and, where the note left a field unclear, from the full text. The values below describe the codes in this release. "unclear" denotes insufficient evidence for utility reporting, or, for reference 184, a threat origin outside the listed categories. Studies are coded on what they did, not on what their abstract claims.

Multi-label fields are separated by semicolons. Table and section numbers refer to the manuscript.

| Field | Values | Rule |
|---|---|---|
| ref_no | integer | Reference number of the study in the manuscript's reference list. Rows are sorted by it. |
| bibtex_key | text | Citation key of the study. |
| title | text | Title of the cited version. |
| year | 2023 to 2026 | Year of the cited version. |
| venue | text | Venue of the cited version. |
| publication_type | Conference, Journal, Workshop, Preprint, Practitioner guide | Type of the cited version. Workshop papers count as peer-reviewed. Preprint and Practitioner guide are the 20 records without peer review. |
| contribution | attack, defense, benchmark, measurement, survey_or_position | Primary contribution. Benchmark = a new evaluation suite or dataset. Measurement = an empirical study of existing systems or attacks without a new benchmark or method. |
| also_contributes | same values, may be empty | Secondary contributions. |
| setting | tool_assistant, rag_memory, web, computer_use_mobile, coding, multi_agent, embodied, model_level | The deployment setting the experiments primarily evaluate. model_level = experiments on a standalone LLM with no agent loop. |
| other_settings | same values | Secondary settings. |
| threat_origins | user, content_author, supplier, peer_agent, endogenous, none, unclear | Multi-label. content_author writes pages, emails, documents, tool outputs, or retrieved or memory content the agent reads. supplier provides tools, MCP servers, skills, plugins, weights, fine-tuning data, or adapters. peer_agent is another agent or the channel between agents. endogenous = harm from the agent itself with no external adversary. none = no threat model (surveys, positions). Reference 184 is coded unclear because its passive network observer falls outside the listed categories. |
| attacker_access | black_box, gray_box, white_box, mixed, not_applicable | Strongest access assumed by any attack the study runs. black_box = queries and outputs only. gray_box = queries plus partial internal knowledge, such as logits, the retriever, the system prompt, or a surrogate model. white_box = weights or gradients of the attacked model or of a component in the pipeline. The existing codes for refs. 29, 85, 159 and 161 treat retriever-only white-box access as gray_box; this is a boundary inconsistency with the stated rule and remains unresolved in this release. mixed = both black-box and white-box attacks, counted as white-box in Table 5. not_applicable = no attack run. |
| defense_aware_attack | yes, no, not_applicable | For studies evaluating a defense: was the defense evaluated against an attack shaped around it, that is, written or optimized with knowledge of the defense? This merges the defense-aware but non-adaptive and the defense-adaptive classes of Section II-D of the manuscript, so yes does not by itself mean the attack was optimized against the defense. Optimization against the model alone (for example GCG ignoring the defense) = no. Attack studies: was the attack shaped around at least one defense it was tested against? Coded per study, not per defense or per experiment. |
| defenses_evaluated | yes, no, not_applicable | Was any defense tested? Populated primarily for attack and benchmark studies, and also for some studies with other primary contributions. |
| principle | P1 to P7, may be empty | Only for studies that propose or substantially evaluate a defense. P1 make the model itself respect the instruction/data boundary or refuse, by training or by prompts, prefixes or planted memories; P2 mark, filter or detect malicious content; P3 check proposed actions against user intent; P4 least privilege or explicit action policy; P5 isolation or information-flow control separating planning from untrusted data; P6 bound the adversary (certified or aggregation defenses); P7 monitor, audit, attribute, or respond after the fact. Multi-label. |
| protection_type | empirical_robustness, detection, policy_enforcement, formal_guarantee, certified, not_applicable | Strongest kind of protection the defense claims. formal_guarantee = a proof that a stated property holds under stated assumptions. certified = a provable bound within an adversarial budget. |
| execution | real, simulated, both, not_applicable | real = actual tools, APIs, websites, operating systems, apps, robots, or production systems. simulated = LLM-emulated tools, mock environments, sandboxes with synthetic tools, or simulators. Executable but synthetic benchmarks such as AgentDojo = simulated. not_applicable = no agent is run (standalone-model studies, studies without experiments, and studies of a retrieval or messaging pipeline without an agent loop). |
| physical_hardware | yes, no, not_applicable | Embodied studies only: any run on a physical robot or vehicle. |
| reports_utility | yes, no, not_applicable, unclear | Benign task success or utility under a defense. Codes also occur in studies with a non-defense primary contribution that evaluate defenses. unclear = utility reporting could not be established from the available evidence. |
| reports_overhead | yes, no, not_applicable | Latency, tokens, compute, or money attributable to a defense. Codes also occur in studies with a non-defense primary contribution that evaluate defenses. |
| reports_false_positives | yes, no, not_applicable | Studies evaluating a defense that can flag or block benign inputs: false-positive rate or benign refusal reported. not_applicable when the defense never flags inputs. |
| real_incident_data | yes, no | Analyzes real incidents, CVEs, or vulnerabilities in deployed products. |
| no_experiments | yes, no | yes = the study reports no experiments (surveys, positions, and design papers). Used to split the execution = not_applicable rows in Table 3. |
| evidence_location | free text | Existing coding rationale or evidence pointer, drawn from a structured reading note or the paper. Not every entry identifies a source section or page. Note references are retained for provenance. |

Table 9 eligibility: a study enters Table 9 if its principle field is non-empty, whatever its primary contribution. It is counted once under each principle it is coded with, in the row of its primary setting, and its defense_aware_attack code is applied to every principle it is counted under.

The reproduction script restricts its defense-study summary to records with `contribution = defense`. Table 9 uses the separate eligibility rule above. This documentation revision preserves all original study codes and ratings; it does not resolve the retriever-access boundary or independently verify evidence against the source papers.
