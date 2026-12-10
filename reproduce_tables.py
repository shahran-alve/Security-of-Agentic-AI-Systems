"""Recompute the corpus counts in Tables 3, 5 and 9 from corpus.csv.

Usage: python reproduce_tables.py [corpus.csv]
"""
import csv, sys
from collections import Counter

path = sys.argv[1] if len(sys.argv) > 1 else "corpus.csv"
rows = list(csv.DictReader(open(path, encoding="utf-8")))
L = lambda s: [x for x in s.split(";") if x]

def show(title, c):
    print(f"\n{title}")
    for k, v in c.items():
        print(f"  {k:45s} {v}")

print(f"Studies: {len(rows)}")
show("Primary contribution", Counter(r["contribution"] for r in rows))
show("Primary setting", Counter(r["setting"] for r in rows))
print("Studies with a secondary setting:", sum(1 for r in rows if L(r["other_settings"])))
show("Threat origin (multi-label)", Counter(o for r in rows for o in L(r["threat_origins"])))
acc = Counter(r["attacker_access"] for r in rows)
acc["white_box incl. mixed"] = acc["white_box"] + acc["mixed"]
show("Attacker access", acc)

ex = Counter(r["execution"] for r in rows if r["setting"] != "model_level")
show("Execution (excluding standalone-model studies)", ex)
no_agent = [r for r in rows if r["setting"] != "model_level" and r["execution"] == "not_applicable"]
print("  of the not_applicable rows, survey/position or no experiments:",
      sum(1 for r in no_agent if r["no_experiments"] == "yes"),
      "| pipeline without agent loop:", sum(1 for r in no_agent if r["no_experiments"] != "yes"))

D = [r for r in rows if r["contribution"] == "defense"]
show("Defense studies", Counter({
    "n": len(D),
    "defense-aware attacker": sum(r["defense_aware_attack"] == "yes" for r in D),
    "report utility": sum(r["reports_utility"] == "yes" for r in D),
    "report overhead": sum(r["reports_overhead"] == "yes" for r in D),
    "false positives applicable": sum(r["reports_false_positives"] != "not_applicable" for r in D),
    "report false positives": sum(r["reports_false_positives"] == "yes" for r in D),
    "formal or certified": sum(r["protection_type"] in ("formal_guarantee", "certified") for r in D),
}))
show("Protection type (defense studies)", Counter(r["protection_type"] for r in D))
A = [r for r in rows if r["contribution"] == "attack"]
show("Attack studies", Counter({
    "n": len(A),
    "tested against any defense": sum(r["defenses_evaluated"] == "yes" for r in A),
    "shaped around a defense": sum(r["defense_aware_attack"] == "yes" for r in A),
}))
emb = [r for r in rows if r["setting"] == "embodied" or "embodied" in L(r["other_settings"])]
print("\nEmbodied: primary", sum(r["setting"] == "embodied" for r in rows),
      "| primary or secondary", len(emb),
      "| physical hardware", sum(r["physical_hardware"] == "yes" for r in emb))
print("Real incidents, CVEs or deployed products:", sum(r["real_incident_data"] == "yes" for r in rows))
show("Publication type", Counter(r["publication_type"] for r in rows))
show("Year", Counter(r["year"] for r in rows))
NOT_REVIEWED = ("Preprint", "Practitioner guide")
print("\nPeer-reviewed venue (Conference, Journal, Workshop):",
      sum(r["publication_type"] not in NOT_REVIEWED for r in rows))
print("Preprint or practitioner guide:", sum(r["publication_type"] in NOT_REVIEWED for r in rows))


def venue_group(r):
    """Venue groups quoted in Section II-C. Workshop papers are not counted under their host conference."""
    v = r["venue"]
    if r["publication_type"] in NOT_REVIEWED:
        return "preprint or practitioner guide"
    if "Workshop" in v:
        return "other venues"
    if any(s in v for s in ("Association for Computational Linguistics", "Empirical Methods in Natural Language",
                            "Annual Meeting of the", "NAACL")):
        return "ACL, EMNLP, NAACL (with Findings)"
    if any(s in v for s in ("International Conference on Learning Representations",
                            "Neural Information Processing Systems",
                            "International Conference on Machine Learning")):
        return "ICLR, NeurIPS, ICML"
    if any(s in v for s in ("Symposium on Security and Privacy", "USENIX Security",
                            "Network and Distributed System Security", "Computer and Communications Security")):
        return "IEEE S&P, USENIX Security, NDSS, ACM CCS"
    return "other venues"


show("Venue group (Section II-C)", Counter(venue_group(r) for r in rows))

# Table 9: setting x principle
P = [r for r in rows if L(r["principle"])]
print(f"\nTable 9: {len(P)} unique studies, "
      f"{sum(r['defense_aware_attack']=='yes' for r in P)} with a defense-aware attacker")
print("  by primary contribution:", dict(Counter(r["contribution"] for r in P)))
cell, aware = Counter(), Counter()
for r in P:
    for p in L(r["principle"]):
        cell[(r["setting"], p)] += 1
        aware[(r["setting"], p)] += r["defense_aware_attack"] == "yes"
print(f"  study-principle entries: {sum(cell.values())}, defense-aware: {sum(aware.values())}")
settings = ["tool_assistant", "rag_memory", "web", "computer_use_mobile", "coding",
            "multi_agent", "embodied", "model_level"]
ps = [f"P{i}" for i in range(1, 8)]
print("  " + "setting".ljust(22) + "".join(p.rjust(9) for p in ps))
for s in settings:
    print("  " + s.ljust(22) + "".join(
        (f"{cell[(s,p)]}({aware[(s,p)]})" if cell[(s,p)] else "-").rjust(9) for p in ps))
print("  " + "All".ljust(22) + "".join(
    f"{sum(cell[(s,p)] for s in settings)}({sum(aware[(s,p)] for s in settings)})".rjust(9) for p in ps))
