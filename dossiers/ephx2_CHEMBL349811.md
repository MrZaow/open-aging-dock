# Tier 1 Primary Audit: Tulopafant (`CHEMBL349811`) on Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit:** **`INTERMITTENT_PULSE_ONLY`** *(provisional; requires experimental EPHX2 `IC50`/`Ki`, MD stability confirmation, and human PK/chronic toxicology before any chronic daily use; cannot currently qualify as `CHRONIC_DAILY_CANDIDATE` due to missing chronic safety/PK data and potent `11.0 nM` PAFR antagonism, nor `REJECTED_CLINICAL_SAFETY` as no overt toxicity or withdrawal flag is documented).*

---

## 2. Structural & Target Novelty (EPHX2 / sEH)
- **Target:** Human Bifunctional epoxide hydrolase 2 (sEH / EPHX2; `CHEMBL2409`, UniProt `P34913`).
- **Docking & Binding Mode:** Strong consensus score of **`-11.128 kcal/mol`** (`conf1`: `-10.971 kcal/mol`, `conf2`: `-11.286 kcal/mol`) with **`15` contacts** (`3` polar) directly engaging EPHX2 catalytic and active-site residues (`ASP335_A`, `ASP496_A`, `GLN384_A`, `LEU408_A`, `LEU499_A`, `MET339_A`, `MET419_A`, `PHE267_A`, `PHE381_A`, `THR360_A`).
- **Chemical & Literature Novelty:** High structural novelty relative to known EPHX2 ligands (**`max_tanimoto = 0.274`**; QED `0.4487`). PubMed searches across all 16 indexed tulopafant/`RP 59227` papers (`PMID:9833148`, `PMID:7812682`, `PMID:8395256`, `PMID:1601051`, `PMID:1650834`, `PMID:2205718`, etc.) returned **zero studies** linking tulopafant to `EPHX2`, sEH, or aging/longevity pathways.
- **Missing Validation:** No molecular dynamics (`md_verdict: null`) and no biochemical EPHX2 enzymatic `IC50`/`Ki` assay data exist to confirm target engagement over the docking prediction.

---

## 3. ChEMBL Pharmacology & Off-Target Profile
- **Known Mechanism:** Investigated by Rhône-Poulenc Rorer as a stereospecific pyrrolo[1,2-c]thiazole **platelet-activating factor (PAF) receptor antagonist** (`PMID:2205718`, `PMID:1601051`).
- **ChEMBL Bioactivity (`3` records):**
  - Human **Platelet-activating factor receptor (`CHEMBL250`)**: **`IC50 = 11.0 nM`** (`pChEMBL = 7.96`).
  - *Oryctolagus cuniculus* (`CHEMBL374`): **`IC50 = 36.0 nM`** (`pChEMBL = 7.44`).
  - *Cavia porcellus* (`CHEMBL369`): qualitative `IC50` record.
- **Off-Target Implications:** At any clinically relevant systemic exposure, tulopafant will strongly inhibit PAFR (`11.0 nM`), suppressing PAF-mediated neutrophil chemotaxis/priming (`PMID:7812682`, `PMID:9833148`, `PMID:1650834`) and platelet aggregation (`PMID:2372657`). Unintended antiplatelet or innate-immune dampening effects would need monitoring if repurposed chronically for EPHX2.

---

## 4. Human Pharmacokinetics, Oral Bioavailability (%F) & Unbound Cmax
- **Physicochemical Profile:** MW `425.51` g/mol (`C25H19N3O2S`), PubChem `CID 44370579`, `XLogP = 3.8` (`ALogP = 5.16` in ChEMBL; 1 Lipinski Ro5 violation), `PSA = 63.99 A^2`, `HBD = 1`, `HBA = 5`, `RTB = 5`. High lipophilicity implies likely substantial plasma protein binding (`PMID:2372657` notes plasma protein content reduces RP 59227 apparent potency in rabbit platelet assays) and potential hepatic first-pass metabolism.
- **Human Oral Exposure:** Although ChEMBL flags `oral: False` (and `clinical_trials_count: 0` on ClinicalTrials.gov due to its 1990s era), a 1994 double-blind, placebo-controlled crossover trial in `n = 8` asthmatics (`PMID:7812682`) demonstrated **oral pharmacodynamic activity** following a single **`240 mg` oral dose**, significantly reducing *ex vivo* PAF-induced eosinophil chemotaxis and post-challenge serum neutrophil/eosinophil chemotactic activity (`p < 0.05` at 4 h), though it failed to prevent antigen-induced early/late FEV1 decline.
- **PK Data Gap:** Absolute human oral bioavailability (**`%F`**), **total/unbound plasma `Cmax`**, **half-life (`t1/2`)**, and **gut-liver first-pass extraction** are **not published** in open literature. Consequently, unbound plasma `Cmax` at the `240 mg` clinical dose cannot be quantitatively compared against predicted EPHX2 affinity or measured `IC50`/`Ki`.

---

## 5. Clinical Safety & Regulatory / Commercial Status
- **Clinical Development & Safety:** Reached **Phase 2** (`max_phase = 2.0`, `withdrawn_flag = False`, `first_approval = None`). Tolerated as a single `240 mg` oral dose in humans (`PMID:7812682`) and `2.5 mg/kg i.v.` in canine ischemia-reperfusion models (`PMID:9833148`, where it reduced ventricular fibrillation and infarct size). No FDA black-box warnings, DILIrank flags, or published hERG/carcinogenicity/endocrine toxicity signals appear in public records; however, **chronic human toxicology, hERG `IC50`, and DILI liability remain uncharacterized** because development was discontinued after early Phase 2.
- **CAS & Commercial Availability:** Verified **CAS `116289-53-3`** and **`117101-67-4`** (PubChem `CID 44370579`). **Not an approved drug and not commercially available OTC**; sold strictly as a **research-only chemical reagent** (e.g., MedChemExpress `HY-101594`, Biorbyt/Biozol `orb1706505`).

---

## 6. Recommended Next Steps
1. Run molecular dynamics (`>100 ns`) on the `EPHX2` (`UniProt:P34913`) complex to verify pose stability around catalytic `ASP335_A`/`ASP496_A`.
2. Measure cell-free human recombinant sEH/EPHX2 hydrolase **`IC50`/`Ki`** and compare potency vs PAFR (`IC50 = 11.0 nM`, `CHEMBL250`).
3. If sub-micromolar EPHX2 potency is confirmed, obtain `hERG`, hepatocyte cytotoxicity/DILI, plasma protein binding (`fu`), and microsomal first-pass clearance before considering `INTERMITTENT_PULSE_ONLY` translational work.