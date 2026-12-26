# Primary Scientific Audit: Indopine (`CHEMBL2104887`) vs. 15-PGDH (`CHEMBL1293255`)

## 1. Executive Summary & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(provisional; ineligible for `CHRONIC_DAILY_CANDIDATE` due to legacy CNS analgesic/sedative pharmacology, high predicted BBB penetration, and total absence of human PK/safety data; would transition to `REJECTED_CLINICAL_SAFETY` if hERG blockade, opioid/sedative liability, or DILI is confirmed).*
- **Compound Identity:** **Indopine** (INN: *Indopine* / *Indopinum*; CAS `3569-26-4`; PubChem CID `161848`; ChEMBL `CHEMBL2104887`; DrugBank `DB20828`; UNII `J57707EKBI`), systematic name *3-[2-[1-(2-phenylethyl)piperidin-4-yl]ethyl]-1H-indole* (`C23H28N2`, MW `332.49 g/mol`).

---

## 2. Target Validation & Computational Binding (`15-PGDH`)
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`), encoded by *HPGD* (UniProt `P15428`; ChEMBL `CHEMBL1293255`).
- **Aging Relevance:** 15-PGDH is a validated aging target ("gerozyme") that catabolizes $\text{PGE}_2$; small-molecule inhibition restores tissue regeneration in sarcopenia and osteoarthritis (`PMID:43176735`, `PMID:43017731`, `PMID:42881169`) and modulates pro-resolving lipid mediators (`PMID:42841961`, `PMID:43097690`). Established tool inhibitors include SW033291 (`CHEMBL4061483`) and SW209415 (`CHEMBL4070789`).
- **In Silico Docking & MD Metrics:**
  - **Consensus Score:** `-10.494 kcal/mol` (`conf1`: `-10.76 kcal/mol`; `conf2`: `-10.227 kcal/mol`).
  - **Scaffold Novelty:** `max_tanimoto = 0.1781` against known 15-PGDH ligands.
  - **Binding Pocket & Contacts:** `17` total contacts (`1` polar contact) engaging `ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `PHE185_A`, and cofactor `NAD302_A`.
  - **Molecular Dynamics:** `STABLE_BINDER` with `md_rmsd_mean_A = 1.765 Å` and `md_interaction_kcal = -44.63 kcal/mol`.

---

## 3. PubMed Novelty & ChEMBL Pharmacology / Off-Targets
- **PubMed Novelty:** `0` PubMed articles exist for `"indopine"` or CAS `3569-26-4` across any indication, confirming **100% literature novelty** for `15-PGDH` (`P15428`) and aging, with **no experimental enzymatic `IC50` or `Ki` reported** (neither in `nM` nor `µM`).
- **ChEMBL Pharmacology & Off-Targets:** Although annotated as `max_phase = 2.0` (Phase 2) in ChEMBL (`CHEMBL2104887`), ChEMBL contains **0 quantitative bioactivity records (`nM` records = 0)**, **0 curated mechanisms of action**, **0 drug indications**, and **0 ClinicalTrials.gov records**.
- **Legacy Functional Annotation:** FDA GSRS / NCI Thesaurus / WHO INN metadata index indopine historically as an **Analgesic Agent** and **Sedative/Hypnotic**, consistent with its phenethylpiperidine–indole scaffold (an exploratory CNS pharmacophore). Off-target selectivity (e.g., opioid, monoamine GPCRs, and hERG) is entirely unmapped in public bioactivity databases (PubChem BioAssay summary returns no entries).

---

## 4. Human Pharmacokinetics (%F, Cmax) & Exposure Margin
- **Physicochemistry:** `XLogP = 5.8` (PubChem), `ALogP = 5.06` (ChEMBL, 1 Lipinski Ro5 violation), `PSA = 19.03 Å²`, `HBD = 1`, `HBA = 1`, `RotatableBonds = 6`, `QED = 0.6687`.
- **Oral Bioavailability (%F) & First-Pass Metabolism:** Unknown (`oral: False`, `parenteral: False`, `topical: False` in ChEMBL; no human or preclinical PK studies published). High lipophilicity (`XLogP 5.8`) and low `PSA` (`19.03 Å²`) favor high passive permeability and CNS/BBB penetration, but indicate poor freebase aqueous solubility and susceptibility to extensive hepatic CYP-mediated first-pass clearance.
- **Unbound Plasma Cmax vs. Affinity:** Cannot be computed. No clinical dose, human total/unbound plasma `Cmax`, or experimental `15-PGDH` `IC50`/`Ki` exists to establish a clinical exposure-to-potency ratio.

---

## 5. Clinical Safety, Regulatory Status & Commercial Availability
- **Clinical Safety Flags:** ChEMBL records `withdrawn_flag = False` and `black_box_warning = 0`, and no Tox21/DILI/hERG/carcinogenicity assays exist in PubChem. However, **absence of modern safety data is not evidence of safety**: the combination of a tertiary phenethylpiperidine amine, high lipophilicity (`XLogP 5.8`), very low `PSA` (`19.03 Å²`), and historical CNS analgesic/sedative classification raises plausible risks for CNS depression, off-target receptor activity, and hERG channel blockade.
- **CAS & Commercial/OTC Availability:** CAS `3569-26-4` is verified. Indopine is **not an approved or OTC medicine**; it is available solely as a research chemical / analytical reference standard from specialty chemical vendors (and appears in the `NCIOpen2_009409` screening collection). *(Note: an unrelated Indonesian pine-resin trade name "Indopine" exists commercially and must not be confused with CAS `3569-26-4`.)*

---

## 6. Recommended Next Experimental Gate
1. Biochemical human `15-PGDH` (`P15428`) inhibition assay (`IC50` / `Ki` in `nM`–`µM`, benchmarked vs. SW033291 `CHEMBL4061483`).
2. Early safety panel: hERG patch-clamp (`IC50`), CNS receptor off-target screen (opioid/5-HT/D2), and HepG2 cytotoxicity / microsomal stability.
3. Only if sub-micromolar `15-PGDH` potency and clean hERG/CNS selectivity are confirmed should intermittent pulsed dosing (`INTERMITTENT_PULSE_ONLY`) be explored.