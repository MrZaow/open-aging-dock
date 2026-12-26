<!-- task_key=pk_cmax_audit:ephx2_BROAD_04165 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Sulfaphenazole (`BROAD_04165`) for sEH / EPHX2

## 1. Candidate & Target Profile
- **Compound:** Sulfaphenazole (legacy brand: Orisul®; PubChem CID `5335`; ChEMBL `CHEMBL1109`; CAS `526-08-9`; MW `314.4 g/mol`; XLogP `1.5`; SMILES: `Nc1ccc(S(=O)(=O)Nc2ccnn2-c2ccccc2)cc1`).
- **Regulatory / Clinical Status:** Historically launched sulfonamide antibacterial (`max_phase = 4.0` in ChEMBL), now largely discontinued from routine clinical use and currently utilized as a benchmark human **CYP2C9** probe inhibitor.
- **Assigned Target:** Soluble epoxide hydrolase (`sEH / EPHX2`; docking consensus `-9.037 kcal/mol`).

---

## 2. Human Clinical Pharmacokinetics (PK)

| Parameter | Value / Range | Notes & Sources |
| :--- | :--- | :--- |
| **Oral Dosing Regimens** | **500 mg BID**; **1000 mg** single dose; or **2000 mg** load + 500 mg BID × 4 d | Experimental CYP2C9 DDI / phenotyping regimens (PMID `2311340`; Riess et al. 1965 via PMID `29119333` / `PMC5956062`). |
| **Oral Bioavailability (`%F`)** | **Not formally defined** in modern FDA/EMA labels (high GI absorption) | Legacy pre-1970s agent lacks a modern FDA/EMA NDA `%F` label; clinical PK and PBPK models indicate rapid, substantial oral absorption with phase II $N^2$-glucuronidation (~50–85%) and <1% unchanged renal excretion. |
| **Plasma Protein Binding (`fu`)** | **90% to >98% bound** (`fu ≈ 0.02–0.10`) | Extensive binding to human serum albumin. |
| **Peak Plasma `Cmax` (Total)** | **~30–50 mg/L (µg/mL)** → **~95–159 µM** (after 1000 mg PO) | PBPK simulations verified against clinical human plasma profiles (Riess et al. via PMID `29119333` / `PMC5956062`; MW `314.4 g/mol`). |
| **Peak Plasma `Cmax` (Unbound)** | **~1.9–15.9 µM** (**1,900–15,900 nM**) | Calculated from total `Cmax` (95–159 µM) × `fu` (0.02–0.10). |
| **Elimination Half-Life (`t1/2`)** | **~7–13 hours** | Intermediate/long-acting sulfonamide profile in adult humans. |
| **BBB / CSF Penetration** | **Restricted / Uncharacterized in humans** | High plasma protein binding (`>90–98%`), acidic sulfonamide group, and low XLogP (`1.5`) limit passive unbound CNS/CSF exposure; no human CSF PK trials exist. |

---

## 3. Exposure vs. Target Potency & Mechanistic Conflict
- **No Verified sEH / EPHX2 Potency:** Bioactivity records in ChEMBL (`CHEMBL1109`) and published literature show **no experimental `IC50` or `Ki` for human sEH (EPHX2)**.
- **Potent Off-Target CYP2C9 Inhibition:** Sulfaphenazole inhibits human **CYP2C9** with `Ki ≈ 0.2–0.5 µM` and `IC50 ≈ 0.25–0.8 µM` (ChEMBL `CHEMBL1109`; PMID `2049228` reports `IC50 = 0.4 µM` on phenytoin and `0.6 µM` on tolbutamide hydroxylation; also inhibits CYP3A4/3A7 in vitro, PMID `30447161`).
- **Exposure vs. CYP2C9 Margin:** Unbound human `Cmax` (~`1.9–15.9 µM` at 1000 mg PO) exceeds CYP2C9 `Ki`/`IC50` by **~3- to 80-fold**, completely phenoconverting healthy humans into **CYP2C9 poor metabolizers** (PMID `2311340`; increasing tolbutamide AUC **5.3–6.2-fold**, PMID `29119333`).
- **Pathway Conflict:** In the arachidonic acid cascade, **CYP2C9 synthesizes** cardioprotective/vasodilatory epoxyeicosatrienoic acids (EETs), whereas **sEH (EPHX2) hydrolyzes** EETs to DHETs. Inhibiting CYP2C9 suppresses EET production—functionally opposing sEH inhibition (e.g., PMID `19289643`, `16505204`).

---

## 4. ClinicalTrials.gov & Aging Relevance
- **ClinicalTrials.gov Count:** **`0` studies** found for `sulfaphenazole` (`clinical_trials_count = 0`), with **no active or completed aging/longevity trials**.
- Preclinical studies in ischemia-reperfusion and pressure ulcers (e.g., PMID `35871073`, `17873104`) attribute effects to CYP2C9 ROS reduction rather than sEH inhibition.

---

## 5. Final Verdict: `PK_SAFETY_BLOCK`
Although oral dosing (500 mg BID to 1000 mg) achieves low-micromolar unbound plasma concentrations (~`1.9–15.9 µM`), **chronic systemic administration for aging/sEH modulation is blocked by safety and pharmacology**:
1. **Severe Clinical DDI Liability:** Guaranteed CYP2C9 poor-metabolizer phenoconversion at systemic exposures (`Cmax,u >> Ki`), creating major toxicity risks with common older-adult medications (warfarin, sulfonylureas, phenytoin, NSAIDs, ARBs).
2. **Sulfonamide Antimicrobial Toxicity:** Chronic dosing risks severe sulfonamide hypersensitivity (SJS/TEN), hematologic/hepatic toxicity, and microbiome disruption, with no modern FDA/EMA chronic indication.
3. **Lack of sEH Potency & Pathway Antagonism:** Unverified sEH activity paired with potent upstream CYP2C9 blockade that depletes EETs.