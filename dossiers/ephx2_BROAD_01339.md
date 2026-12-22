## Executive Audit Summary

**Candidate:** Danusertib (`PHA-739358`, `CHEMBL402548`, PubChem `CID 11442891`, CAS `827318-97-8`)
**Target:** Soluble epoxide hydrolase (`sEH / EPHX2`, `CHEMBL2409`, UniProt `P34913`)
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or non-oncology `INTERMITTENT_PULSE_ONLY` use)

Although danusertib achieved favorable in silico docking (`consensus_kcal` = -11.3 kcal/mol; 16 contacts, 6 polar) and MD stability (`STABLE_BINDER`, mean RMSD 1.805 Å, interaction energy -41.62 kcal/mol) against `EPHX2` (`P34913`), it is an investigational intravenous oncology cytotoxin whose nanomolar pan-Aurora and multi-tyrosine-kinase activity causes severe dose-limiting myelosuppression and febrile neutropenia (`PMID:19825950`).

---

## 1. PubMed & Target Novelty (`EPHX2` / Aging)
- **Experimental sEH Evidence:** Zero PubMed co-mentions or ChEMBL bioactivity records (`0` assays on `CHEMBL2409`) link danusertib to direct `EPHX2` (`P34913`) enzymatic inhibition.
- **Structural Novelty:** Low similarity to known `EPHX2` ligands (`max_tanimoto` = 0.2326), consistent with its ATP-competitive pyrrolopyrazole kinase-hinge scaffold rather than a canonical sEH urea/amide transition-state mimic.

---

## 2. ChEMBL Pharmacology & Off-Target Potency (`CHEMBL402548`)
Danusertib is a potent ATP-competitive pan-Aurora and multi-kinase inhibitor (Max Phase 2). Verified ChEMBL biochemical and cellular potencies include:
- **Aurora kinase A (`CHEMBL4722`):** `Ki` = 2.5 nM, `IC50` = 13.0 nM
- **ABL1 (`CHEMBL1862`):** `IC50` = 25.0 nM
- **TrkA / NTRK1 (`CHEMBL2815`):** `IC50` = 30.0 nM
- **RET (`CHEMBL2041`):** `IC50` = 31.0 nM
- **FGFR1 (`CHEMBL3650`):** `IC50` = 47.0 nM
- **Aurora kinase C (`CHEMBL3935`):** `IC50` = 61.0 nM
- **Aurora kinase B (`CHEMBL2185`):** `IC50` = 79.0 nM
- **LCK (`CHEMBL258`):** `IC50` = 155.0 nM; **VEGFR3 (`CHEMBL1955`):** `IC50` = 161.0 nM; **KIT (`CHEMBL1936`):** `IC50` = 407.0 nM
- **Cellular Cytotoxicity:** Sub-150 nM growth inhibition/cytotoxicity across human tumor lines (`A2780` `CHEMBL614004` `IC50` = 28.0 nM; `HCT-116` `CHEMBL394` `IC50` = 31.0 nM; `MCF7` `CHEMBL387` `IC50` = 80.0 nM; `HeLa` `CHEMBL399` `IC50` = 140.0 nM).

Any hypothetical micromolar or high-nanomolar `EPHX2` binding would occur well above the `2.5–79 nM` threshold that causes mitotic spindle failure, polyploidy, and marrow ablation via Aurora A/B inhibition.

---

## 3. Human Pharmacokinetics, Oral Bioavailability & Clinical Dosing
- **Oral Bioavailability (`%F`):** Limited and variable in preliminary human evaluation (median ~27%, range 17%–45%), with high plasma protein binding, high volume of distribution (~13 L/kg), plasma clearance ~0.33–0.46 L/h/kg, and a terminal half-life (`t1/2`) of 18–30 hours.
- **Clinical Administration & Dose:** Because of poor/variable oral exposure, clinical trials exclusively used intravenous (IV) infusion schedules (e.g., 24-hour IV infusion every 14 days, or 3-hour daily IV infusions). In the Phase I dose-escalation trial (`PMID:19825950`), the IV MTD without G-CSF support was `500 mg/m^2` q14d, and the Recommended Phase II Dose (RP2D) with prophylactic filgrastim (G-CSF) was `750 mg/m^2` q14d (with skin histone H3 phosphorylation inhibition observed at `>= 500 mg/m^2` and dose-proportional linear PK).
- **Exposure vs. Safety Window:** Realistic non-oncology or OTC oral dosing does not exist. Achieving systemic exposures comparable to predicted docking affinity would engage `Aurora A/B` (`Ki` = 2.5 nM / `IC50` = 79 nM) and `ABL1/RET/FGFR1` (`IC50` = 25–47 nM) first.

---

## 4. Clinical Safety, Trials & Commercial Status
- **Dose-Limiting Toxicity (DLT):** **Febrile neutropenia** and severe Grade 3–4 myelosuppression (`PMID:19825950`, median neutropenic nadir ~8 days post-infusion), alongside gastrointestinal/mucosal toxicity (stomatitis/mucositis, diarrhea, nausea/vomiting), fatigue, and transient LFT elevations.
- **Clinical Trial Status:** Evaluated only in oncology Phase 2 trials (`NCT00872300` Multiple Myeloma — `TERMINATED`; `NCT00335868` Relapsed CML — `UNKNOWN`; `NCT00766324` Hormone-Refractory Prostate Cancer — `COMPLETED`). Never FDA/EMA approved.
- **CAS & Commercial/OTC Availability:** CAS `827318-97-8` is verified (`PubChem CID 11442891`, MW 474.6 Da, XLogP 1.8). It is **not** an approved medication or OTC supplement; it is supplied strictly as a research-grade biochemical reagent for oncology/kinase assays.

**Conclusion:** Rejected for clinical safety (`REJECTED_CLINICAL_SAFETY`). Potent cytotoxic mitotic kinase inhibitor requiring IV oncology dosing and G-CSF support, incompatible with geroprotective `EPHX2` repurposing.