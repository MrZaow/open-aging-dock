# Tier 1 Primary Audit: Altiratinib (`BROAD_00289`) vs. NLRP3 (`CHEMBL1741208`)

## 1. Executive Verdict & Regimen Fit Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` aging regimens).
- **Rationale:** Although altiratinib shows strong *in silico* binding and trajectory stability against human NLRP3 (`UniProt:Q96P20`, `CHEMBL1741208`), it is a **terminated Phase 1 oncology multi-kinase inhibitor** (`NCT02228811`) with **sub-nanomolar to single-digit nanomolar potency (`IC50 = 0.24–9.2 nM`)** against essential homeostatic kinases (**TRKA/B/C, TIE2, MET, VEGFR2**), significant BBB penetration, no approved human clinical status, and no published human PK/MTD safety matrix.

---

## 2. Compound Identity, Physicochemistry & Commercial Status
| Parameter | Verified Value |
| :--- | :--- |
| **Primary Name / Synonyms** | Altiratinib (`DCC-2701`, `DP-5164`, `BROAD_00289`) |
| **CAS Registry Number** | `1345847-93-9` (verified via PubChem) |
| **PubChem CID** | `54576299` |
| **Molecular Weight / XLogP / RotB** | `510.5 g/mol` / `4.3` / `8` |
| **QED / Max Tanimoto (vs. known NLRP3)** | `0.3699` / `0.1778` |
| **Commercial / OTC Availability** | **Not approved and not OTC.** Available strictly as a research-grade reagent from specialty chemical vendors; clinical development was discontinued by Deciphera Pharmaceuticals. |

---

## 3. Target Engagement & PubMed Novelty vs. NLRP3
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3_HUMAN`, `UniProt:Q96P20`, `CHEMBL1741208`).
- **In Silico Docking & MD Summary:**
  - Consensus docking score: `-9.623 kcal/mol` (`conf1: -9.926 kcal/mol`, `conf2: -9.319 kcal/mol`), `11` contacts (`3` polar) engaging `ALA227_A`, `ALA228_A`, `ARG578_A`, `GLN624_A`, `GLU629_A`, `ILE411_A`, `LEU628_A`, `MET661_A`, `PHE410_A`, `PHE575_A`.
  - MD simulation: `STABLE_BINDER` (`RMSD mean = 1.665 Å`, interaction energy `-45.33 kcal/mol`).
- **PubMed Novelty:** **High mechanistic novelty (`0` prior studies).** Literature searches across PubMed and web indices show zero publications linking altiratinib (`DCC-2701`) to NLRP3, inflammasomes, pyroptosis, cellular senescence, or longevity. Published studies focus on oncology (`PMID:26285778`, `PMID:26965451`, `PMID:29844123`, `PMID:33328556`), apicomplexan spliceosome kinase inhibition (`PMID:35921477`), and CRTC3-mediated melanogenesis (`PMID:38481372`).
- **Experimental Gap:** No biochemical or cellular `IC50`/`Ki` exists for altiratinib on NLRP3.

---

## 4. Known Pharmacology & Off-Target Selectivity Risk
Altiratinib was engineered as a type II "switch-control" ATP-competitive kinase inhibitor (`PMID:26285778`) with extreme potency across multiple essential receptor tyrosine kinases:
- **TRK family:** TRKB `IC50 = 0.24 nM`, TRKC `IC50 = 0.5 nM`, TRKA `IC50 = 0.7–1.4 nM` (`PMID:29844123`, `PMID:33328556`).
- **TIE2 (TEK):** `IC50 = 1.0–2.6 nM` (`PMID:26285778`).
- **MET:** `IC50 = 2.3–2.7 nM` (`PMID:26285778`, `PMID:24362531`).
- **VEGFR2 (KDR):** `IC50 = 4.7–9.2 nM` (`PMID:26285778`).
- **Additional off-targets:** Spliceosome kinases (`PMID:35921477`) and CRTC3 signaling (`PMID:38481372`).

---

## 5. Human Pharmacokinetics, Oral Bioavailability & Unbound Cmax vs. Affinity
- **Clinical Trial History:** Evaluated in one Phase 1 oral tablet dose-escalation trial in advanced solid tumors (`NCT02228811`, started `2014-06`, actual enrollment `44`, status `TERMINATED` as of `2018-01`, `hasResults: False`).
- **Human %F and Unbound Cmax:** **Not publicly disclosed.** Quantitative human oral bioavailability (`%F`), plasma protein binding (`fu`), human MTD, and unbound `Cmax` were never published following sponsor termination.
- **Preclinical PK & Exposure-Selectivity Mismatch:** Orally active in rodents with substantial CNS penetration (`C_brain / C_plasma = 0.23` in mice). Because altiratinib inhibits **TRKB/C/A, TIE2, MET, and VEGFR2 at `0.24–9.2 nM`**, achieving systemic or brain unbound concentrations sufficient to engage an unvalidated off-target like NLRP3 (docking `-9.623 kcal/mol` typically implies mid-nM to low-µM affinity) would guarantee near-complete systemic and CNS kinase blockade.

---

## 6. Clinical Safety Assessment for Aging Indications
1. **Anti-Angiogenic & Vascular/Hepatic Liabilities (VEGFR2 + TIE2 + MET):** Systemic multi-kinase inhibition of VEGFR2/TIE2/MET causes class-typical hypertension, impaired wound healing and microvascular rarefaction, proteinuria, gastrointestinal toxicity, and transaminase elevation (DILI risk).
2. **Neurotrophic & CNS Liabilities (TRKA/B/C + BBB Penetration):** Sub-nanomolar pan-TRK inhibition (`0.24–1.4 nM`) paired with `0.23` brain-to-plasma partitioning poses severe risks of sensory neuropathy, ataxia, dizziness, and cognitive/neurotrophic impairment—directly counter-indicated in brain aging.
3. **Unresolved Phase 1 Termination:** `NCT02228811` terminated without posted efficacy, DLT, or PK data, eliminating any established human safety margin for either chronic daily dosing (`CHRONIC_DAILY_CANDIDATE`) or intermittent pulsing (`INTERMITTENT_PULSE_ONLY`).