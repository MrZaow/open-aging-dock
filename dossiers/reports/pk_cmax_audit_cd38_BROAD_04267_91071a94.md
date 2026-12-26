<!-- task_key=pk_cmax_audit:cd38_BROAD_04267 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: TC-O-9311 (`cd38_BROAD_04267`)

## 1. Candidate & Physicochemical Identity
- **Candidate:** `TC-O-9311` (`BROAD_04267`, `cd38_BROAD_04267`, compound `1a` in Shi et al., 2011)
- **Identifiers:** ChEMBL `CHEMBL3633893` | CAS `444932-31-4` | Primary Ref: `PMID:24900311` (`PMCID:PMC4028000`, DOI `10.1021/ml100293q`)
- **Structure (`SMILES`):** `COc1cc(OC)cc(C(=O)NNC(=O)Nc2cccc3ccccc23)c1`
- **Physicochemical Profile (`CHEMBL3633893`):** Formula `C20H19N3O4`, MW `365.39 g/mol`, `ALogP = 3.32`, `PSA = 88.69 Å²`, `HBD = 3`, `HBA = 4`, `0` Lipinski Rule-of-5 violations, `QED = 0.62`.
- **Development Phase:** Strictly **Preclinical** (`max_phase = null`, `first_approval = null` in ChEMBL).

---

## 2. Human Dosing, Oral Bioavailability (`%F`), and Plasma PK (`Cmax`, `fu`, `t1/2`, BBB)
No FDA or EMA label and no human pharmacokinetic publications exist for `TC-O-9311`.

| PK Parameter | Verified Human Value | Preclinical / Literature Evidence |
| :--- | :--- | :--- |
| **Clinical / Oral Dose** | **None / N/A** | Never dosed in humans; used solely as an *in vitro* / preclinical pharmacological probe. |
| **Oral Bioavailability (`%F`)** | **Not determined (N/A)** | No human or standardized public `%F` reported. |
| **Plasma Protein Binding (`fu`)** | **Not determined (N/A)** | No human plasma `fu` reported in ChEMBL or PubMed. |
| **Peak Plasma `Cmax` (Total & Unbound)** | **Not determined (N/A)** | No human systemic `Cmax` measured. |
| **Terminal Half-life (`t1/2`)** | **Not determined (N/A)** | No human `t1/2` reported. |
| **BBB Penetration** | **Not determined in humans** | **Poor in rat (`PMID:24900311`):** whole brain exposure `61 ng/g` with brain/plasma (`b/p`) ratio `0.03`; characterized as a **P-glycoprotein (P-gp) efflux substrate**, limiting CNS utility *in vivo*. |

---

## 3. Target Potency Comparison (`CD38` vs. Known Pharmacology) & ClinicalTrials.gov Check
- **Canonical Pharmacology (`CHEMBL3633893`, `PMID:24900311`):** `TC-O-9311` is a potent, selective **GPR139 agonist** (`EC50 = 39 nM` in CHO-K1 calcium mobilization, `PMID:24900311`; `EC50 = 43.0 nM` and `Emax = 125.0%` in HEK293 FLIPR assay, `CHEMBL3632607`), with no cross-reactivity reported across a 90-target screening panel (`PMID:24900311`).
- **CD38 Potency vs. Human Unbound `Cmax`:** Although computational docking/MD scored `TC-O-9311` favorably against `CD38` (`consensus_kcal = -10.491`, `STABLE_BINDER`), **zero experimental `CD38` IC50/Ki data** exist for `CHEMBL3633893` (its 50 ChEMBL activity records cover GPR139, SARS-CoV-2/3CLpro, HDAC6, viability, and PRESTO-Tango GPCR panels). Because human unbound `Cmax` is **absent/unestablished**, systemic `CD38` target coverage in humans cannot be demonstrated. Furthermore, even if high plasma levels were required for an unvalidated off-target like `CD38`, its acylhydrazide/hydrazinecarboxamide motif (`-C(=O)NNC(=O)N-`), P-gp efflux, and `b/p = 0.03` indicate poor translational PK properties, especially for CNS aging indications.
- **ClinicalTrials.gov Audit:**
  - `TC-O-9311` / `GPR139`: **0 trials** found.
  - Broader `CD38 AND (aging OR senescence OR NAD)` query returned unrelated studies (e.g., `NCT06993766`, `NCT02577731`, `NCT04295460`, `NCT01969058`, `NCT02529683`), none involving `TC-O-9311`.

---

## 4. Audit Verdict: `PK_LOW_EXPOSURE`
`TC-O-9311` has **no human PK, no established oral bioavailability (`%F`), no human unbound `Cmax`, and zero clinical trials**, alongside documented **poor rat brain exposure (`61 ng/g`, `b/p = 0.03`) and P-gp efflux liability** (`PMID:24900311`). With no experimental `CD38` potency and no demonstrated human systemic exposure, `PK_LOW_EXPOSURE` is assigned.