<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL21401 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: `CHEMBL21401` (`nlrp3_CHEMBL21401`)

## 1. Compound Identity & Development Status
- **Candidate ID:** `nlrp3_CHEMBL21401` (`CHEMBL21401`, PubChem CID `10385788`, InChIKey `ZDOHTEDHUXUXQF-UHFFFAOYSA-N`)
- **Chemical Name:** 4-acetyl-4-[3-(1-methyl-2-oxo-1,2-dihydroquinolin-6-ylmethoxy)phenyl]tetrahydropyran (`C24H25NO4`, MW `391.47` g/mol, PubChem XLogP `2.8`, ChEMBL ALogP `3.75`, TPSA `57.53` Å², HBD `0`, HBA `5`, rotatable bonds `5`, Ro5 violations `0`)
- **SMILES:** `CC(=O)C1(c2cccc(OCc3ccc4c(ccc(=O)n4C)c3)c2)CCOCC1`
- **Development Phase:** **Preclinical SAR / Catalog compound only** (`max_phase: null`, `dosed_ingredient: false`, `oral: false`, `first_approval: null` in ChEMBL). In the primary literature, `CHEMBL21401` corresponds to **ketone analog 29b** in Lambert-van der Brempt et al., *J Med Chem* 1994, 37(1):113–124 (`PMID 8289184`, ChEMBL document `CHEMBL1127840`), synthesized to probe the tetrahydropyran C4 substituent SAR of 5-lipoxygenase (5-LO) inhibitors.
- **Scaffold Distinction:** Although structurally related to Zeneca's discontinued clinical 5-LO inhibitor **ZD2138** (PubChem CID `132306`, `C23H24FNO4`, MW `397.4` g/mol), `CHEMBL21401` is **not** ZD2138 (it carries a 4-acetyl ketone rather than ZD2138's 4-methoxy group and lacks the *meta*-fluorine).

## 2. Human Dosing, Bioavailability (`%F`), `Cmax`, and BBB Penetration
- **FDA/EMA Labels & Human PK Literature:** **None.** Neither `CHEMBL21401` nor CID `10385788` has an FDA/EMA label, human clinical dosing regimen, or published human/animal pharmacokinetic profile (`pubmed_pk_safety: []`, `pubmed_novelty: []`).
- **Verified PK Parameters for `CHEMBL21401`:**
  - **Human oral/OTC/clinical dose:** None (never tested in humans).
  - **Oral bioavailability (`%F`):** Unknown / not measured.
  - **Plasma protein binding (`fu`) & half-life (`t1/2`):** Unknown / not measured.
  - **Peak plasma concentration (`Cmax`, total & unbound):** Unknown / not measured (0 nM verified).
  - **BBB penetration (`Kp,uu`):** Unknown / not measured. While physicochemical descriptors (`MW 391.5`, `TPSA 57.53` Å², `HBD 0`, `XLogP 2.8`) fall within nominal passive-permeability ranges, actual CNS `Kp,uu`, P-gp/BCRP efflux, and metabolic stability of the 4-acetyl ketone moiety are uncharacterized.
- **Closest Clinical Scaffold Benchmark (`ZD2138`, CID `132306`):** As contextual background for the quinolone-phenoxy-tetrahydropyran series, ZD2138 was evaluated up to Phase II asthma challenge studies at a `350 mg` single oral dose (achieving ~82% ex vivo whole-blood LTB4 inhibition and ~52% urinary LTE4 reduction for up to 24 h) before discontinuation due to lack of clinical efficacy in allergen-induced asthma (`PMID 11527015`, `PMID 9269512`, `PMID 8821778`). However, quantitative human `Cmax`, `%F`, `fu`, and BBB penetration for ZD2138 remain undisclosed in public regulatory labels and indexed PubMed PK abstracts, and cannot be extrapolated directly to the uncharacterized ketone analog `CHEMBL21401`.

## 3. Target Potency vs. Unbound `Cmax` & ClinicalTrials.gov Audit
- **NLRP3 Potency:** No experimental NLRP3 binding or functional `IC50`/`Kd` is reported in ChEMBL or PubMed; candidacy rests solely on *in silico* docking/MD (`consensus_kcal: -9.258`, `md_verdict: STABLE_BINDER`).
- **Known Experimental Pharmacology:** ChEMBL contains a single bioactivity record (`activity_id: 239932`, assay `CHEMBL618007`, `PMID 8289184`) showing potent inhibition of human whole-blood **5-lipoxygenase (`CHEMBL215`)** with `IC50 = 100.0 nM` (`pChEMBL = 7.00`).
- **Exposure vs. Potency Gap:** With no verified human dosing or unbound `Cmax`, achieving therapeutically relevant unbound brain or systemic concentrations against NLRP3 is unproven. Furthermore, any systemic exposure approaching `~100 nM` unbound would engage human 5-lipoxygenase (`IC50 = 100 nM`), creating an active leukotriene-pathway off-target liability.
- **ClinicalTrials.gov:** `0` trials found for `CHEMBL21401` (`clinical_trials_count: 0`), and `0` trials registered for `ZD2138` or `ZM230487` (including `0` aging or age-related trials).

## 4. Verdict
**`PK_LOW_EXPOSURE`** — `CHEMBL21401` is an unapproved, non-clinical SAR compound (`PMID 8289184`) with **zero** human PK, `%F`, `fu`, `Cmax`, or BBB data, zero ClinicalTrials.gov entries, no experimental NLRP3 potency validation, and a `100 nM` human whole-blood 5-LO inhibition liability. It cannot be supported for human chronic or pulse exposure without full preclinical ADME/PK, toxicity, and target-engagement profiling.