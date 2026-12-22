# Tier 1 Primary Audit: Friluglanstat (`CHEMBL3934885`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Identity, Physicochemical Profile & Commercial Status
- **Molecule:** Friluglanstat (development code **NS-580**; `CHEMBL3934885`; PubChem `CID:71267445`; CAS `1422203-86-8`).
- **Structure & Properties:** `C25H20ClF3N4O3`, MW `516.91` g/mol (`516.9` in PubChem), ChEMBL `ALogP = 6.19` (PubChem `XLogP = 4.7`), TPSA `96.11` Å², HBD `3`, HBA `4`, rotatable bonds `6`, `2` Lipinski Ro5 violations, `QED = 0.2844`.
- **Originator & Patents:** Developed by Nippon Shinyaku Co., Ltd.; disclosed in patents `US-9216968-B2` (`CHEMBL3886430`, 2015) and `US-9732066-B2` (`CHEMBL5726328`, 2017).
- **Commercial / OTC Availability:** CAS `1422203-86-8` is verified as an investigational clinical-stage asset (Phase 2 for endometriosis-associated pelvic pain and chronic prostatitis/CP/CPPS) and is **not** FDA/EMA/PMDA-approved or available OTC; supply is restricted to research chemical vendors and clinical trials.

## 2. Target Novelty & In Silico Binding Assessment
- **Audited Target:** Soluble epoxide hydrolase (`sEH` / `EPHX2`, `CHEMBL2409`, UniProt `P34913`), a key lipid-metabolizing enzyme in aging-relevant cardiovascular and neuroinflammatory pathways (`PMID:43101376`, `PMID:42850312`).
- **PubMed / Literature Novelty:** EuropePMC/PubMed searches return `0` publications linking `friluglanstat` (`hitCount: 0`) or `NS-580` to `EPHX2`, and `0` ChEMBL bioactivity records against `CHEMBL2409`. Thus, EPHX2 repurposing is **computationally novel** (`max_tanimoto = 0.1932`).
- **Docking & MD Stability:** Friluglanstat achieves a strong consensus docking score of `-11.921 kcal/mol` (`-12.207` / `-11.634 kcal/mol`) with `17` contacts (`7` polar), engaging catalytic/pocket residues including `ASP335_A`, `ASP496_A`, `GLN384_A`, `PHE267_A`, `PHE381_A`, `LEU408_A`, `LEU417_A`, `LEU499_A`, `MET339_A`, and `MET419_A`. MD simulation confirms `STABLE_BINDER` behavior (`md_rmsd_mean_A = 0.92 Å`, `md_interaction_kcal = -46.68 kcal/mol`).
- **Dual-Target Pharmacophore Context:** Medicinal chemistry precedent supports dual mPGES-1 / sEH modulation within shared eicosanoid-pathway scaffolds (`PMID:40010271`, `PMID:39692230`), providing biological plausibility for cross-reactivity, although experimental `EPHX2` `IC50`/`Ki` remains unmeasured.

## 3. ChEMBL Pharmacology & Off-Target Liability
- **Primary Verified Target:** ChEMBL records `2` quantitative potency entries for `CHEMBL3934885`, both against **Prostaglandin E synthase** (`mPGES-1` / `PTGES`, `CHEMBL5658`, UniProt `O14684`) with `IC50 = 6.6 nM` (`pchembl_value = 8.18`).
- **Potency & Selectivity Gap:** Because Friluglanstat inhibits mPGES-1 at single-digit nanomolar potency (`IC50 = 6.6 nM`), any systemic exposure high enough to engage `EPHX2` will concurrently drive potent suppression of downstream `PGE2` synthesis.

## 4. Human Oral PK (%F), Unbound Cmax & Exposure Margin
- **Oral Administration Confirmed:** ClinicalTrials.gov documents completed Phase 1 trial `NCT06670898` (*Absorption, Metabolism, Excretion of [14C]-NS-580 in Healthy Male Subjects*, oral suspension, Nippon Shinyaku), alongside Phase 1/2 oral development in Japan and the UK.
- **Quantitative PK Data Missing:** Despite Phase 1/2 progression, peer-reviewed PK publications are absent (`hitCount: 0` for `friluglanstat`) and `NCT06670898` reports no posted results. Exact human oral bioavailability (`%F`), clinical dose (mg), plasma protein binding (`fu`), and unbound `Cmax` (`nM`/`uM`) remain undisclosed. Given high lipophilicity (`ALogP = 6.19`, MW `516.91`, `2` Ro5 violations), high plasma protein binding and CYP-mediated first-pass clearance are plausible risks that prevent validating an unbound `Cmax` window against a predicted (unmeasured) `EPHX2` `Ki`/`IC50`.

## 5. Clinical Safety & Regimen Fit Classification
- **Safety Profile:** No clinical safety termination, black-box warning, hERG liability, DILI signal, carcinogenicity, or endocrine toxicity has been reported publicly; mPGES-1 inhibition is specifically designed to avoid COX-1/COX-2 GI/CV liabilities. However, proprietary Phase 1/2 AE, ECG, and hepatic lab datasets remain unpublished, and chronic `PGE2` suppression carries theoretical renal/mucosal/vascular considerations.
- **Regimen Fit Classification (`CHRONIC_DAILY_CANDIDATE` vs `INTERMITTENT_PULSE_ONLY` vs `REJECTED_CLINICAL_SAFETY`):** **Not `REJECTED_CLINICAL_SAFETY`** (no toxicophore or clinical failure identified), but **cannot yet be cleared as `CHRONIC_DAILY_CANDIDATE`** due to undisclosed human `%F`, unbound `Cmax`, chronic Phase 2 safety tables, and absent wet-lab `EPHX2` `IC50`/`Ki` relative to its `6.6 nM` mPGES-1 potency. If `EPHX2` engagement requires high exposures overlapping primary `PGE2` blockade, regimen suitability would likely be constrained to `INTERMITTENT_PULSE_ONLY` pending quantitative PK/PD data.

## 6. Next Experimental Gates
1. Measure recombinant human `EPHX2` (`P34913`) enzymatic `IC50`/`Ki` for Friluglanstat (`1422203-86-8`) alongside `PTGES` (`O14684`, `IC50 = 6.6 nM`) to establish the selectivity ratio.
2. Obtain human oral `%F`, `fu`, clinical dose, and unbound `Cmax` (from `NCT06670898` / Phase 2 disclosures) plus hERG/CYP/DILI counter-screens before advancing.