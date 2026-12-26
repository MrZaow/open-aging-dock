# Tier 1 Primary Audit: Chidamide (`BROAD_01049`) vs. 15-PGDH (`CHEMBL1293255`)

## Verdict & Regimen Classification
- **Overall Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen & Safety Classification:** **`REJECTED_CLINICAL_SAFETY`** (not suitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging repurposing)

---

## 1. Compound & Target Identity
- **Candidate:** Chidamide (Tucidinostat, HBI-8000; `BROAD_01049`; ChEMBL: `CHEMBL3621988`; PubChem CID: `9800555`; CAS: `743420-02-2`, alt. `1883690-47-8`)
- **Physicochemical Properties:** MW `390.4 Da`, XLogP `2.3`, Rotatable Bonds `6`, QED `0.444`, SMILES `Nc1ccc(F)cc1NC(=O)c1ccc(CNC(=O)/C=C/c2cccnc2)cc1`
- **Aging Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`; ChEMBL: `CHEMBL1293255`; UniProt: `P15428`)
- **Docking Summary (Unvalidated by MD):** Consensus score `-9.948 kcal/mol` (`conf1: -10.36 kcal/mol`, `conf2: -9.537 kcal/mol`), `14` contacts (`3` polar) involving active-site/NAD-adjacent residues (`ALA140_A`, `GLN148_A`, `ILE190_A`, `ILE194_A`, `ILE210_A`, `LEU139_A`, `MET143_A`, `NAD302_A`, `PHE185_A`, `SER138_A`), `max_tanimoto = 0.1494`. Molecular dynamics (`md_verdict`) has not been run (`null`).

---

## 2. PubMed Novelty & Pharmacology (Off-Target Liability)
- **15-PGDH Novelty:** Pre-fetched PubMed novelty query returned `0` hits linking chidamide/tucidinostat to direct enzymatic inhibition of `15-PGDH` (`P15428`). Thus, any putative activity against `CHEMBL1293255` is purely in silico.
- **Primary Potent Oncology Pharmacology:** Chidamide (`CHEMBL3621988`, ChEMBL `max_phase = 3.0`, launched in China/Japan for T-cell lymphomas and HR+ breast cancer) is a potent, subtype-selective oral benzamide **histone deacetylase (HDAC) inhibitor** with nanomolar enzymatic `IC50` values against Class I and IIb HDACs:
  - **HDAC3:** `IC50 ~67 nM`
  - **HDAC10:** `IC50 ~78 nM`
  - **HDAC1:** `IC50 ~95 nM`
  - **HDAC2:** `IC50 ~160 nM`
  - **HDAC11 / HDAC8:** `IC50 ~432 nM` and `~733 nM` (minimal activity on HDAC4/5/6/7/9)
  - ChEMBL also records pan-HDAC `IC50 = 7160.0 nM` (`CHEMBL2093865`) and antiproliferative `GI50` values of `1.86–50.0 uM` (`1860.0–50000.0 nM`, `CHEMBL3879801`).
- **Implication:** Even if chidamide inhibited 15-PGDH, potent systemic Class I HDAC inhibition (`67–160 nM`) is an unavoidable primary mechanism causing widespread chromatin/transcriptional remodeling and hematologic cytotoxicity.

---

## 3. Oral Bioavailability, PK & Unbound Plasma Cmax Realism
- **Oral Delivery & Absorption:** Orally bioavailable in humans without needing specialized phytosome/liposomal delivery. Food-effect data show high-fat meals mildly lower `Cmax` (~24%) without significantly altering overall `AUC`. Standard oncology dosing is `30–40 mg` orally twice weekly (BIW) (`PMID:35649345`, `PMID:34815635`).
- **Human PK Parameters:** ChEMBL human PK (`CHEMBL372`) records `Cmax = 312.0 nM`, `AUC = 873.76 ng.hr.mL-1`, and `T1/2 = 24.0 hr` (clinical literature reports `t1/2 ~16–19 h` and total `Cmax ~70–600 ng/mL` across `20–40 mg` doses).
- **Unbound Plasma Cmax vs. Affinity:** Human plasma protein binding is high (`89.1%–99.3%`, typically `~91%–95%`, `fu ~0.05–0.09`). Applying `fu = 0.05–0.09` to the ChEMBL `Cmax = 312.0 nM` yields an **unbound human plasma `Cmax` of only `~15–28 nM`** (reaching `~77–154 nM` only at upper-range `600 ng/mL` total `Cmax`). At these exposures, clinical oncology doses already engage HDAC1/2/3/10 (`IC50` 67–160 nM) and cause dose-limiting toxicities, leaving zero therapeutic window for safe 15-PGDH engagement in non-oncology aging populations.

---

## 4. Clinical Safety & Toxicity Assessment
Chidamide carries severe oncology-grade hematologic and systemic toxicities documented across Phase I–III trials (`PMID:35649345`, `PMID:34815635`, `PMID:42901914`, `PMID:43015894`, `PMID:42971611`; trials `NCT05572983`, `NCT05586841`, `NCT05438706`, `NCT02733380`, `NCT06739395`):
- **Myelosuppression (Dose-Limiting):** High incidence of **thrombocytopenia** (~35%–48% overall; ~10%–15% Grade 3/4), **neutropenia/leukopenia** (~35%–46% overall; ~20% Grade 3/4 in maintenance settings with risk of febrile neutropenia and secondary infections), and **anemia** (~12%–19%).
- **Other Toxicities:** Frequent GI/constitutional adverse events (fatigue, nausea, diarrhea, anorexia). While benzamide HDAC inhibitors exhibit lower overt QTc prolongation liability than hydroxamate HDAC inhibitors, ECG/QTc monitoring remains standard in clinical protocols, and systemic epigenetic modulation carries teratogenic and immunosuppressive risks incompatible with chronic or intermittent preventive geroscience use.

---

## 5. Commercial & Lab Access
- **CAS:** `743420-02-2` (alt. `1883690-47-8`).
- **Availability:** Approved **prescription-only antineoplastic drug** in China/Japan (Epidaza / Hiyasta); **not** available OTC or as a low-cost global generic. Available via research chemical suppliers (e.g., MedChemExpress, Selleckchem) solely for preclinical/in vitro validation.

---

## Conclusion
Although chidamide (`BROAD_01049`) is structurally distinct from known 15-PGDH inhibitors (`max_tanimoto = 0.1494`) and shows a strong unvalidated docking score (`-9.948 kcal/mol`), it is a potent Class I/IIb HDAC inhibitor (`IC50` 67–160 nM) and approved oncology agent causing Grade 3/4 myelosuppression (thrombocytopenia/neutropenia) at clinical exposures (`Cmax = 312.0 nM` total; `~15–28 nM` unbound). **Rejected for clinical safety.**