# Scientific Audit Dossier: 15pgdh_BROAD_03472 (`pirenperone`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH` / `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `pirenperone` (`R-47465`, `BROAD_03472` -> `CHEMBL18331`) | Phase: `Preclinical` (`BroadHub`; `max_phase = 2.0` in ChEMBL)  
**SMILES:** `Cc1nc2ccccn2c(=O)c1CCN1CCC(C(=O)c2ccc(F)cc2)CC1` | **InChIKey:** `HXCNRYXBZNHDNE-UHFFFAOYSA-N` | **PubChem CID:** `4847`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`pirenperone` (`CHEMBL18331`, `CID 4847`) passes the `15-PGDH` AutoDock Vina cutoff (`-9.74 kcal/mol`) with a consensus score of **`-10.427 kcal/mol`** (`9PFL`: **`-10.811`**, `9PFM`: **`-10.042`**, `16` contacts / `3` polar; `MD = null`). Crucially, live ChEMBL and PubChem (`AID 894`) data reveal that **pirenperone has already been directly screened against human `15-PGDH` (`CHEMBL1293255`) and is only weakly active at `17.8–20.0 µM`** (`Potency = 17,782.8–19,952.6 nM`). By contrast, pirenperone is a **CNS-penetrant (`PSA = 54.68 Å²`) sub-nanomolar `5-HT2` serotonin receptor antagonist (`Ki = 0.3–1.0 nM`)** that exhibits **direct `KCNH2`/hERG channel activity (`4,466.8 nM` = `4.47 µM`)**, **guinea-pig cardiac action-potential duration shortening (`Emax = -116.0 ms`, `PMID 18262683`)**, **potent `OATP1B1`/`OATP1B3` inhibition (`93.9–102.6%`, `PMID 23571415`)**, and nanomolar off-target hits (`PKM 6.3 nM`, `SMN 17.8 nM`, `EHMT2 22.4 nM`). **REJECTED_CLINICAL_SAFETY** is assigned due to an inverted selectivity window (`>17,000x` stronger `5-HT2` CNS neuropharmacology and `4x` stronger hERG/cardiac liability than its weak `18–20 µM` `15-PGDH` potency).

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL18331`) and PubChem (`CID 4847`):
- **Formula / MW:** `C23H24FN3O2` / `393.46 Da` (`29` heavy atoms; `max_tanimoto = 0.2135` vs. known `15-PGDH` actives).
- **Drug-Likeness & Polarity:** `QED = 0.6245` (`0.62` ChEMBL weighted), `ALogP = 3.28` (`XLogP = 2.6`), `PSA = 54.68 Å²` (high BBB penetration), `HBD = 0`, `HBA = 5`, `RTB = 5`, `3` aromatic rings, `0` Ro5 violations.
- **Structural Alerts (`1`):** `MLSMR:Ketone` (`alert_id = 1029`, priority 3 — 4-fluorobenzoylpiperidine motif shared with butyrophenone neuroleptics).

---

## 3. ChEMBL, PubChem, Cousins & Literature Evidence
- **Direct Human `15-PGDH` Screening (`CHEMBL1293255` / PubChem `AID 894`):**
  - Tested in NCGC `15-PGDH` qHTS (`CHEMBL1201862`): **`Potency = 17,782.8 nM` and `19,952.6 nM`** (`17.8–20.0 µM`, `pChEMBL = 4.70–4.75`) — **~20 µM** weak potency, far too weak for therapeutic `15-PGDH` inhibition.
- **Primary CNS & Cardiac/ADME Liabilities (`98` ChEMBL rows; `0/2,275` active PubChem flags):**
  - **Serotonin `5-HT2` / `5-HT2C`:** Rat `5-HT2 Ki = 0.3 nM` and `1.0 nM` (`PMID 3543362`, *J Med Chem* 1987); rat `IC50 = 1.82–7.08 nM`, `Ki = 0.47–3.54 nM` (`PMID 3746815`, *J Med Chem* 1986); human `5-HT2C Ki = 60.0 nM` (`PMID 3543362`); human `5-HT1A Kd = 2,511.89 nM` (`PMID 19754201`); human `D1A` `580.4–4,466.8 nM`.
  - **Cardiac Electrophysiology & hERG:** Human **`KCNH2`/hERG (`CHEMBL240`) `Potency = 4,466.8 nM` (`4.47 µM`, `CHEMBL1201862`)** and guinea-pig cardiac action-potential **`Emax = -116.0 ms` (`PMID 18262683`, *Eur J Med Chem* 2008)**.
  - **Transporters & CYPs:** Human `OATP1B3` (`CHEMBL1743121`) **`102.57%` inhibition** and `OATP1B1` (`CHEMBL1697668`) **`93.87%` inhibition** (`PMID 23571415`), plus `CYP2D6` (`7,943.3 nM`) and `CYP3A4` (`19,952.6 nM`), creating major drug-drug interaction risks in elderly polypharmacy.
  - **Other qHTS Off-Targets (`CHEMBL1201862`):** `Pyruvate kinase PKM` (`6.3 nM`), `SMN` (`17.8 nM`), `EHMT2` (`22.4 nM`), `Muscarinic M1` (`8.9–14.1 µM`).
- **Cousins & Clinical Status:** `CHEMBL2104852` (`metrenperone`, `sim = 77.0%`, `max_phase = 2.0`, `0` ChEMBL rows) and `CHEMBL1742436` (`seganserin`, `sim = 71.0%`, `max_phase = 2.0`, `Vero CC50 = 10.2 µM`). `146` PubMed papers (classic CNS serotonin antagonist; `0` `15-PGDH` papers); `0` ClinicalTrials.gov entries.

---

## 4. 15-PGDH Pocket Engagement & Geriatric Safety Verdict
- **Docking:** Consensus **`-10.427 kcal/mol`** (`16` contacts / `3` polar) contacting `ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `NAD302_A`, and `PHE185_A` (`MD = null`).
- **Safety Verdict:** **REJECTED_CLINICAL_SAFETY.** Pirenperone is already verified as a weak `17.8–20.0 µM` `15-PGDH` hit while exerting sub-nanomolar `5-HT2` CNS blockade (`0.3–1.0 nM`), `4.47 µM` hERG (`KCNH2`) binding, `-116 ms` cardiac APD perturbation (`PMID 18262683`), and near-complete `OATP1B1/1B3` DDI inhibition (`94–103%`). Completely unsuitable for chronic geriatric `15-PGDH` therapy.