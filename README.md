# Coded corpus for "Security of Agentic AI Systems: A Survey of Threats, Safeguards, and Evaluation by Deployment Setting"

Shahran Rahman Alve, Muhammad Zawad Mahmud, Latifur Khan, and Sultan Alsarra

This repository holds the data behind the survey: the 251 coded studies, the codebook used to code them, the script that recomputes the corpus counts in Tables 3, 5 and 9 and Section II-C, and the available evidence for the related-survey comparison.

## Files

| File | Contents |
|---|---|
| `corpus.csv` | One row per included study (251 rows, 24 fields). |
| `corpus.xlsx` | The same data as a workbook with three sheets: Corpus, Codebook, Table1_evidence. |
| `CODEBOOK.md` | Every field, its allowed values, and the coding rules, including the eligibility and counting rules for Table 9. |
| `reproduce_tables.py` | Recomputes the corpus counts in Tables 3, 5 and 9 and the year and venue counts of Section II-C from `corpus.csv`. Python 3, standard library only. |
| `reproduce_output.txt` | The script's output for this version of the corpus. |
| `table1_evidence.csv` | Section-level support for the Table 1 ratings of five surveys (Kim et al., Chhabra et al., Su et al., Deng et al., Tang et al.). The other rows of Table 1 rest on the authors' reading, with no section-level record. |

## Reproducing the counts

```
python reproduce_tables.py corpus.csv
```

The output should match `reproduce_output.txt`.

## Reading the data

- `ref_no` is the study's number in the paper's reference list, and rows are sorted by it. `bibtex_key` identifies a study independently of that numbering.
- Multi-label fields (`also_contributes`, `other_settings`, `threat_origins`, `principle`) separate values with semicolons.
- `defense_aware_attack` is a binary, per-study code. A `yes` means the attack was shaped around the defense. It does not by itself mean the attack was optimized against the defense. See `CODEBOOK.md`.
- `evidence_location` contains the existing coding rationale or evidence pointer for the hardest-to-code field. Some entries refer to structured reading notes rather than a directly verifiable source location. The notes themselves are not included.

## References that are not in the corpus

The paper's reference list has 266 entries, and 251 of them are the coded studies. The other 15 are cited for context and are not coded:

- three surveys compared in Table 1: `su2025survey`, `tang2026security`, `chhabra2026agentic`
- five surveys posted as preprints in 2026: `deng2026secure`, `kim2026attack`, `dehghantanha2026sok`, `baek2026connecting`, `truongle2026agents`
- two practitioner references: `vassilev2025adversarial` (NIST AI 100-2), `mitre2026atlas` (MITRE ATLAS)
- one baseline system: `costa2025securing` (FIDES)
- four classical security references: `hardy1988confused`, `anderson1972computer`, `saltzer1975protection`, `denning1976lattice`

## Limits

One author coded every study, and there was no second coder, so the counts are descriptive and carry no inter-rater check. The corpus is a curated selection of 251 studies, not an exhaustive census. Selection favored studies with defense-aware testing and reported utility and cost, so the shares reported for these practices likely overstate their prevalence in the wider literature. Per-study reasons for exclusion were not recorded.

## Release notes

This documentation revision preserves the 251 study records, all Table 1 ratings, and the numerical reproduction output from v4. The codebook now explicitly documents the existing `unclear` codes, defense evaluation field scope, and the unresolved discrepancy for retriever-only white-box access (refs. 29, 85, 159 and 161). The source publications and manuscript still need to be checked before resolving that discrepancy or expanding the Table 1 evidence. No new evidence locations or study classifications have been added.

## Citation

When using this corpus, cite the survey by Shahran Rahman Alve, Muhammad Zawad Mahmud, Latifur Khan, and Sultan Alsarra, "Security of Agentic AI Systems: A Survey of Threats, Safeguards, and Evaluation by Deployment Setting," and identify the repository revision used. This repository does not assert a publication DOI or acceptance status.

## License

The script `reproduce_tables.py` is released under the MIT License (`LICENSE`). The data and documentation (`corpus.csv`, `corpus.xlsx`, `CODEBOOK.md`, `table1_evidence.csv`, `reproduce_output.txt`, `README.md`) are released under the Creative Commons Attribution 4.0 International license (`LICENSE-DATA`).

## Contact

Shahran Rahman Alve, shahranrahman.alve@utdallas.edu
