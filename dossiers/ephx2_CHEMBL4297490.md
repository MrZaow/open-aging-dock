# Primary Audit: CM-4307 (Donafenib, `CHEMBL4297490`) vs. Soluble Epoxide Hydrolase (`EPHX2`, `CHEMBL2409`)

## 1. Executive Summary & Verdict
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective repurposing).
- **Rationale:** **CM-4307 (donafenib; CAS `1130115-44-4`; PubChem `CID:25191001`)** is the trideuterated (`-N(CD3)`) analog of the oncology multikinase inhibitor **sorafenib (`CHEMBL1336`)**. While sorafenib is a known potent human sEH (`UniProt:P34913`) inhibitor (`IC50 = 12 nM`, `Ki = 17 ± 4 nM`, `PMID:19671760`) and CM-4307 docks strongly into the catalytic diarylurea pocket (`-11.602 kcal/mol`), donafenib is a prescription cytotoxic/anti-angiogenic cancer drug targeting **Raf-1, B-Raf, VEGFR1/2/3, PDGFR-β, KIT, and RET**. Chronic or intermittent systemic use in non-oncology aging populations is precluded by high-frequency VEGFR/RAF class toxicities (hand-foot skin reaction, hypertension, proteinuria, diarrhea, cytopenias, and transaminase/bilirubin elevations).

---

## 2. Target Engagement, Docking & Novelty
- **Structural & Docking Profile:**
  - Consensus docking score on `CHEMBL2409` (`EPHX2`): **`-11.602 kcal/mol`** (`conf1_kcal = -11.249`, `conf2_kcal = -11.955`), with `12` contacts (`4` polar) involving catalytic/pocket residues `ASP335_A`, `TYR383_A`, `GLN384_A`, `TRP336_A`, `MET339_A`, `THR360_A`, `MET419_A`, `PHE497_A`, `LEU499_A`, and `TRP525_A`.
  - The central diarylurea scaffold directly engages the canonical EPHX2 catalytic triad/oxyanion motif (`ASP335`, `TYR383`, `GLN384`).
- **Novelty vs. Prior Literature:**
  - Pre-fetched ChEMBL (`CHEMBL4297490`) and PubMed queries show `0` direct `EPHX2` bioactivity records specifically indexed under CM-4307/donafenib.
  - However, non-deuterated **sorafenib (`CHEMBL1336`)** is already a well-characterized nanomolar inhibitor of human sEH (`IC50 = 12.0 nM` in ChEMBL `CHEMBL2409`; `Ki = 17 ± 4 nM`, murine sEH `IC50 ~ 30 nM`, `PMID:19671760`). Because `-CD3` substitution on the terminal picolinamide does not alter the diarylurea pharmacophore, sEH inhibition by CM-4307 is pharmacologically expected rather than novel (`max_tanimoto = 0.2778` reflects distance from the specific reference library only).

---

## 3. Pharmacology, Off-Targets & Clinical PK/Exposure
- **Primary Pharmacology & Off-Targets:** Potent oral multikinase inhibitor against **Raf-1, B-Raf, VEGFR1/2/3, PDGFR-β, KIT, and RET**, evaluated across 5 registered oncology trials (`NCT02645981`, `NCT02870582`, `NCT02489916`, and terminated trials `NCT02489201`, `NCT02698111`), and approved regionally (China NMPA) for unresectable/metastatic hepatocellular carcinoma (ZGDH3 Phase II/III trial, `NCT02645981`, `PMID:34185551`).
- **Human PK & Unbound `Cmax` vs. Predicted Affinity:**
  - **Clinical Dose & Exposure:** At the standard HCC dose of **`200 mg` orally b.i.d.** (Phase I/Ib MTD `300 mg` b.i.d., `PMID:31696660`, `PMID:32008115`), steady-state mean total plasma **`Cmax` ≈ `5.64 µg/mL` (`5,640 ng/mL`, `~12.06 µM`)** (`MW = 467.8`, `Tmax = 2–3 h`, terminal `T1/2 = 26.9–30.2 h`, no clinically significant food effect).
  - **Oral Bioavailability (`%F`):** Exact absolute human `%F` is not reported in indexed clinical PK summaries; deuteration reduces hepatic metabolic clearance relative to sorafenib, increasing systemic exposure (`PMID:32008115`).
  - **Protein Binding & Unbound Margin:** Like sorafenib, donafenib exhibits **>99% plasma protein binding** (`fu < 0.01`), yielding an estimated unbound `Cmax,u` of **`≤ 60–120 nM`** at `200 mg` b.i.d. While this overlaps human sEH `IC50` (`12 nM`, `PMID:19671760`), achieving EPHX2 engagement simultaneously triggers full systemic VEGFR/RAF kinase blockade.

---

## 4. Clinical Safety, CAS & Commercial Availability
- **Safety Profile & Toxicities:**
  - In ZGDH3 (`NCT02645981`, `PMID:34185551`) and Phase I/Ib studies (`PMID:31696660`, `PMID:32008115`), although Grade ≥3 adverse events were lower than with sorafenib, treatment-related toxicities remain substantial: **hand-foot skin reaction (HFSR, ~50% incidence; Grade 3 DLT)**, **diarrhea (Grade 3 DLT at `300 mg` b.i.d.)**, **hypertension**, **proteinuria**, **fatigue**, **anorexia/weight loss**, **alopecia**, **rash**, **thrombocytopenia**, **leukopenia**, **hypocalcemia/hypophosphatemia**, and **hepatic toxicity (elevated AST, ALT, and blood bilirubin)**.
  - ChEMBL lists `black_box_warning = 0` only because donafenib is regionally approved outside the US FDA labeling system; it carries class-wide VEGFR/RAF TKI risks (hepatotoxicity, vascular/hemorrhagic events, hypertension, embryo-fetal toxicity).
- **CAS & Availability:**
  - Verified CAS: **`1130115-44-4`** (`PubChem CID:25191001`, `XLogP = 4.1`, `QED = 0.4585`).
  - **Commercial/OTC Status:** **Not OTC / not a supplement.** Prescription-only targeted oncology therapeutic (China) and research chemical; inappropriate for non-oncology preventive aging trials.