## Executive Summary
**Picotamide** (`CHEMBL1257015`, PubChem CID `4814`, CAS `32828-81-2`, MW `376.4`, XLogP `1.3`, QED `0.6602`) is a launched oral antiplatelet drug (dual thromboxane A2 synthase inhibitor / TP receptor antagonist) identified as a structurally novel (`max_tanimoto = 0.2361`) in silico candidate against **15-hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH / HPGD)** (`CHEMBL1293255`, UniProt `P15428`). Docking predicts strong pocket engagement (`-9.861 kcal/mol` consensus; `conf1 = -9.918`, `conf2 = -9.805 kcal/mol`) with `14` contacts (`2` polar) spanning catalytic/cofactor residues `SER138_A`, `NAD302_A`, `LEU139_A`, `GLN148_A`, `PRO183_A`, `GLY184_A`, `PHE185_A`, `ILE190_A`, `LEU191_A`, and `MET213_A`. MD verification (`md_verdict`) has not yet been run.

---

## 1. PubMed Novelty & Target Pharmacology
* **15-PGDH Novelty:** Zero prior PubMed articles (`pubmed_novelty = []`) and **0 ChEMBL bioactivities** link `picotamide` (`CHEMBL1257015`) to `15-PGDH` (`CHEMBL1293255`, UniProt `P15428`). While eicosanoid pathways intersect downstream via arachidonic acid/prostanoid signaling, direct 15-PGDH enzymatic inhibition by picotamide is unreported.
* **Primary Known Targets:** Inhibits thromboxane-A synthase (`TBXAS1`, UniProt `P24557`) and antagonizes the thromboxane A2 receptor (`TBXA2R`, UniProt `P21731`) without suppressing endothelial prostacyclin (`PGI2`) (`PMID:17583179`). In human platelets, `[3H]-picotamide` exhibits time-dependent tight/non-displaceable binding with an equilibrium **`KD = 325 nM`** (`PMID:8032666`).
* **ChEMBL Off-Target Profile (`CHEMBL1257015`):**
  * `CYP3A4` (`CHEMBL340`): `AC50 = 3162.28 nM` (`3.16 uM`) — moderate CYP3A4 DDI flag at high local gut/hepatic concentrations.
  * `KCNH2` / hERG (`CHEMBL240`): `AC50 = 30000.0 nM` (`30 uM`) — low hERG liability.
  * `PTGS1` (`CHEMBL4042`) & `PTGS2` (`CHEMBL230`): `AC50 = 30000.0 nM` (`30 uM`).
  * `BLM` helicase (`CHEMBL1293237`): `2.8 nM` entry in `CHEMBL1614522` / `CHEMBL1614067` is flagged **`Inconclusive`** in PubChem spectral qHTS (unconfirmed artifact).

---

## 2. Oral Bioavailability, PK & Clinical Dose Realism
* **Human Dosing:** Administered orally at **300 mg t.i.d. (900 mg/day)** (`PMID:18653106`) or **600 mg b.i.d. (1,200 mg/day)** (`PMID:15474700`, `PMID:9217714`).
* **Oral Absorption & Protein Binding:** DrugCentral/ADMET profiling estimates moderate oral bioavailability (`%F ≈ 50%`) and `~50–52%` unbound plasma fraction (`~48–50%` bound).
* **PK Data Gap vs. Affinity:** Exact quantitative human `Cmax` (total and unbound) and terminal `t1/2` are not reported in indexed PubMed abstracts (`clinical_trials_count = 0` on ClinicalTrials.gov). Nevertheless, chronic oral `300–600 mg` dosing achieves sufficient systemic exposure to engage platelet TP receptors (`KD = 325 nM`, `PMID:8032666`) and inhibit platelet aggregation and fibrinogen over 30 days (`PMID:18653106`). Quantitative biochemical `IC50`/`Ki` on human 15-PGDH (`P15428`) and human unbound `Cmax` verification are required before dose translation.

---

## 3. Clinical Safety & Regimen Fit
* **Long-Term Human Safety:** In the 24-month randomized **DAVID** trial (`n = 1,209` type 2 diabetic PAD patients, `600 mg b.i.d.` vs aspirin `320 mg o.d.`), picotamide significantly reduced 2-year overall mortality (`3.0%` vs `5.5%`; RR `0.55`, 95% CI `0.31–0.98`) with fewer reported adverse events (`7.1%` vs `8.7%`) (`PMID:15474700`). Multi-year tolerability is supported by **ADEP** (`PMID:8971437`) and a 6-year follow-up study (`PMID:9818786`), with no DILI, black-box warning, or cytotoxic signals identified.
* **Key Contraindications / Caveats:** Antiplatelet bleeding risk (especially if combined with anticoagulants, `PMID:10367219`) and potential `CYP3A4` inhibition (`AC50 = 3.16 uM`).
* **Regimen Classification:** **`CHRONIC_DAILY_CANDIDATE`** (conditionally: validated for chronic daily human dosing in 2–6 year cardiovascular trials, contingent on confirming sub-micromolar 15-PGDH `IC50` and excluding bleeding/anticoagulant comorbidities).

---

## 4. Commercial & Lab Access
* **CAS Numbers:** `32828-81-2` (parent), `1085306-93-9` (alternate/salt registry entry).
* **Availability:** **Not OTC** (prescription antiplatelet drug ATC `B01AC03`, marketed historically in Italy as Plamedil). Readily available as a pure research reagent from major chemical vendors (e.g., Sigma-Aldrich, Cayman Chemical) for immediate enzymatic 15-PGDH testing.

---

## Recommended Next Steps
1. Run molecular dynamics (`md_verdict`) on the `15-PGDH` (`P15428`) + `NAD+` complex to confirm stability of `SER138_A` / `NAD302_A` pocket contacts.
2. Measure direct `IC50`/`Ki` against recombinant human 15-PGDH (`CHEMBL1293255`).
3. Measure or obtain human unbound `Cmax` at `300–600 mg` oral dosing to benchmark exposure margin over 15-PGDH `IC50`.